"""md2star.office: the one place md2star starts LibreOffice.

Module summary
--------------
Three paths turn a file into a PDF through headless LibreOffice: the forward
``md2pdf`` (DOCX to PDF), the twin of a non-native format (``.odt``, ``.rtf``
and the like, read back through a PDF) and the template thumbnails of
``--smart-layout``. Each used to build its own ``soffice`` command, and only
the first carried the profile-lock fix described in :func:`profile_dir`. The
other two failed, or lost their thumbnails without a word, whenever the
user's own LibreOffice was open.

:func:`to_pdf` owns the whole call: finding the binary, the private profile,
the retry in a throwaway profile, the "exit 0 and no file" check, the timeout.
It returns the PDF or raises. Whether a failure is fatal stays the caller's
decision.

Usage
-----
>>> from md2star import office
>>> office.find_soffice() is None or office.find_soffice().endswith(("soffice", "libreoffice"))
True

Author
------
[Warith HARCHAOUI](https://linkedin.com/in/warith-harchaoui/)
"""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import os_helper as osh

from .cache import cache_dir
from .errors import ConversionFailed, MissingDependencyError
from .i18n import gettext as _
from .logging import get_logger

logger = get_logger(__name__)

_MAC_APP = "/Applications/LibreOffice.app/Contents/MacOS/soffice"

# Shown under every "LibreOffice not found" headline, whatever the caller.
INSTALL_HINT = (
    "Install it:\n"
    "  macOS:   brew install --cask libreoffice\n"
    "  Ubuntu:  sudo apt install libreoffice\n"
    "  Windows: winget install --id TheDocumentFoundation.LibreOffice\n"
    "  other:   https://www.libreoffice.org/download/"
)


def find_soffice() -> str | None:
    """Return the absolute path to ``soffice``, or ``None`` if not found.

    Looks on ``PATH`` first (Homebrew, Linux packages, a test's fake), then in
    the standard macOS ``LibreOffice.app`` bundle.
    """
    # Some Linux packages install only a libreoffice launcher.
    path = shutil.which("soffice") or shutil.which("libreoffice")
    if path:
        return path
    # The macOS app bundle never puts soffice on PATH.
    return _MAC_APP if os.path.exists(_MAC_APP) else None


def profile_dir() -> Path:
    """The LibreOffice user profile md2star converts under.

    LibreOffice keeps one profile per ``UserInstallation`` and locks it. A
    second ``soffice`` told to use a profile that is already held does not
    fail loudly: it **exits 0, writes no document and prints nothing**
    (measured), which is the least debuggable outcome available. The default
    profile is the one the user's own LibreOffice holds whenever it is open,
    so converting under it makes every PDF depend on whether the app happens
    to be running.

    So md2star converts under its own, kept in the cache rather than created
    per run: a fresh profile costs about 1.4s to bootstrap (measured, roughly
    doubling a 1.5s conversion), and the GUI's live preview pays that on every
    render. Two concurrent md2star runs can still meet on this one, which is
    what the throwaway-profile retry in :func:`to_pdf` is for.
    """
    return cache_dir("soffice-profile")


def _command(soffice: str, src: Path, out_dir: Path, profile: Path) -> list[str]:
    # LibreOffice reads UserInstallation as a URL, hence as_uri() and not the
    # bare path.
    return [
        soffice,
        f"-env:UserInstallation={profile.as_uri()}",
        "--headless",
        "--convert-to",
        "pdf",
        "--outdir",
        str(out_dir),
        str(src),
    ]


def to_pdf(src: Path, out_dir: Path, *, timeout: float = 180.0) -> Path:
    """Render *src* to ``out_dir/<stem>.pdf`` with headless LibreOffice.

    Parameters
    ----------
    src : pathlib.Path
        Any document LibreOffice opens (DOCX, PPTX, ODT, RTF, …).
    out_dir : pathlib.Path
        Where the PDF lands. LibreOffice names it after *src*'s stem and gives
        no control over that name, so callers pass a folder of their own.
    timeout : float, optional
        Seconds before one attempt is stopped. A timeout is not retried.

    Returns
    -------
    pathlib.Path
        The PDF, which exists.

    Raises
    ------
    MissingDependencyError
        No ``soffice`` on ``PATH`` or in the macOS bundle.
    ConversionFailed
        LibreOffice exited non-zero, timed out, or exited 0 without a PDF in
        both the md2star profile and a throwaway one.
    """
    soffice = find_soffice()
    if soffice is None:
        raise MissingDependencyError(_("LibreOffice (`soffice`) not found"), hint=_(INSTALL_HINT))

    src = Path(src)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    produced = out_dir / f"{src.stem}.pdf"
    if produced.exists() and produced.resolve() != src.resolve():
        # A stale PDF from an earlier call would pass the existence check below.
        produced.unlink()

    last_rc: int | None = 1
    last_stderr = ""
    with osh.temporary_folder(prefix="md2star-soffice-") as scratch:
        # The md2star profile first, then a throwaway one, which cannot be
        # contended by definition. Contention does not announce itself the
        # same way twice (measured: either "exit 0, no document, no message"
        # or a DeploymentException on exit 1), so the retry is keyed on the
        # only thing that matters, whether a PDF exists.
        for attempt, profile in enumerate((profile_dir(), Path(scratch) / "profile")):
            try:
                proc = subprocess.run(
                    _command(soffice, src, out_dir, profile),
                    capture_output=True,
                    timeout=timeout,
                    check=False,
                )
            except subprocess.TimeoutExpired as exc:
                stderr = (exc.stderr or b"").decode("utf-8", errors="replace")
                raise ConversionFailed(
                    "soffice",
                    None,
                    stderr,
                    reason=_("LibreOffice timed out after %(seconds)ds on %(name)s")
                    % {"seconds": int(timeout), "name": src.name},
                ) from exc
            last_rc = proc.returncode
            last_stderr = proc.stderr.decode("utf-8", errors="replace").strip()
            if last_rc == 0 and produced.exists():
                return produced
            if attempt == 0:
                # Debug, not warning: the retry normally wins, and a line about
                # LibreOffice internals on a conversion that then succeeded is
                # noise.
                logger.debug(
                    "LibreOffice produced no %s (exit %s); retrying in a throwaway profile.",
                    produced.name,
                    last_rc,
                )

    # Both attempts failed: report the second, which ran without contention.
    if last_rc != 0:
        raise ConversionFailed("soffice", last_rc, last_stderr)
    # Exit 0 without a PDF: LibreOffice gives no reason, so md2star names one.
    raise ConversionFailed(
        "soffice",
        0,
        last_stderr,
        reason=_("LibreOffice wrote no PDF for %(name)s, even in a private profile")
        % {"name": src.name},
    )
