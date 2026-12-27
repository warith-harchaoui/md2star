"""md2star: typed exceptions for the CLI / pipeline.

Two purposes:

1. **Carry an actionable hint.** Every subclass takes a ``hint=``
   keyword whose string is printed below the headline error so the
   user knows what to *do*, not just what went wrong. The CLI's
   top-level handler renders this as a multi-line block (see
   :func:`md2star.cli._render_error`) instead of a Python
   stacktrace.
2. **Mark which failures are "expected".** Anything that subclasses
   :class:`Md2starError` is something we predicted and want to
   render cleanly. Anything else genuinely is a bug and the CLI
   re-raises with the original traceback so the user can file an
   issue.


Author
------
[Warith HARCHAOUI](https://linkedin.com/in/warith-harchaoui/)
"""

from __future__ import annotations


class Md2starError(Exception):
    """Base class for every md2star-defined, user-actionable error.

    The CLI top-level handler renders these with the ``hint`` string
    on a second line and exits non-zero. Subclasses set a sensible
    ``hint`` default so callers don't have to repeat the boilerplate.
    """

    # Class-level default carried by every subclass; a subclass overrides it by
    # simply redeclaring ``default_hint``. This is why the concrete errors below
    # are one-liners — they inherit all behaviour and only swap this string.
    default_hint: str = ""

    def __init__(self, message: str, *, hint: str | None = None) -> None:
        """Build the error with a headline *message* and an actionable *hint*.

        Parameters
        ----------
        message : str
            The headline error text passed to ``Exception.__init__`` and
            shown to the user on the first line.
        hint : str or None, optional
            Actionable follow-up text. ``None`` (the default) falls back to
            the subclass's ``default_hint``; an explicit ``""`` is respected
            and deliberately suppresses the hint.
        """
        # Translated here rather than at the raise site, which is what lets a
        # call site stay plain English and still reach a French reader: the
        # lookup happens when the error is *raised*, so the ambient language
        # (:mod:`md2star.i18n`) is the one in force at that moment rather than
        # whatever it was at import. A message already interpolated with a path
        # matches no catalogue entry and passes through untouched — which is
        # why the few raise sites that interpolate translate their own format
        # string first.
        from .i18n import gettext as _  # noqa: PLC0415 — i18n must not import errors

        super().__init__(_(message))
        # ``hint`` is keyword-only (the ``*``) so call sites read self-
        # documenting: ``raise InvalidInputError(msg, hint=...)``. An explicit
        # ``hint=""`` is respected; only ``None`` (the default) falls back to
        # the class default, so a caller can deliberately suppress the hint.
        self.hint = _(hint if hint is not None else self.default_hint)


# ── Concrete errors ──────────────────────────────────────────────────────
# Each subclass below is intentionally minimal: its *type* is the signal the
# CLI switches on (e.g. MissingDependencyError → exit 127), and its
# ``default_hint`` is the actionable text shown under the headline. The
# docstrings explain *when* each fires; there is no behaviour to add.


class MissingDependencyError(Md2starError):
    """Required external program (pandoc, soffice, node, …) not found on PATH.

    Raised when md2star is about to invoke a system binary that is not
    installed. Carries the binary name and the suggested install
    command.
    """

    default_hint = (
        "Run `md2star doctor` for a full environment report and install instructions per platform."
    )


class TemplateNotFoundError(Md2starError):
    """Requested reference template (template.docx / template.pptx) not located.

    Distinct from a missing *bundled* template (which is a
    :class:`MissingDependencyError` because it means the wheel is
    corrupted). This one fires when the user asks for a template that
    isn't where they said it'd be.
    """

    default_hint = (
        "Run `md2star templates list` to see which templates are "
        "discoverable, or pass --reference-doc /path/to/template.docx "
        "explicitly."
    )


class RemoteResourceDisabledError(Md2starError):
    """An online fetch was needed but blocked by --offline.

    Remote *images* stay opt-in (``--allow-remote-images``). Remote
    *templates* are fetched by default (v2.5.0+); ``--offline`` is the
    hard kill-switch that blocks every network touch, and the CLI
    surfaces that here.
    """

    default_hint = (
        "md2star fetches remote resources it needs, but --offline is on. "
        "Drop --offline (and use --allow-remote-images for remote images) "
        "to allow the fetch, or keep --offline to make the rejection "
        "explicit in scripts."
    )


class ConversionError(Md2starError):
    """Pandoc / soffice / mermaid-cli exited non-zero.

    Wraps the failing subprocess's stderr so the user sees the real
    cause without us re-rendering a Python traceback.
    """

    default_hint = (
        "If the failure mentions a missing engine (xelatex, soffice, "
        "mmdc), install it and re-run. Otherwise the file `--verbose` "
        "above contains the full pandoc / soffice stderr."
    )


class ConversionFailed(ConversionError, RuntimeError):  # noqa: N818 — named for what happened
    """An external tool (Pandoc, LibreOffice) failed, with its own words.

    Raised by :func:`md2star.convert` and by :mod:`md2star.office`. The three
    attributes are the whole diagnosis, so no caller has to re-run anything to
    learn why: the CLI prints them, the HTTP API turns them into a status and a
    ``detail``, the GUI shows them in its warnings panel.

    It also subclasses :class:`RuntimeError`, which the twin path raised for a
    LibreOffice failure before this class existed; a caller that catches that
    keeps working.

    Attributes
    ----------
    tool : str
        ``"pandoc"`` or ``"soffice"``.
    returncode : int or None
        The tool's exit code; ``None`` when md2star stopped it on a timeout.
        ``0`` happens too, for LibreOffice exiting cleanly without a document.
    stderr : str
        What the tool printed on its standard error, stripped.
    """

    _NAMES = {"pandoc": "Pandoc", "soffice": "LibreOffice"}

    def __init__(
        self, tool: str, returncode: int | None, stderr: str, *, reason: str | None = None
    ) -> None:
        from .i18n import gettext as _  # noqa: PLC0415 — i18n must not import errors

        self.tool = tool
        self.returncode = returncode
        self.stderr = stderr.strip()
        headline = reason or _("%(tool)s failed with exit code %(code)s") % {
            "tool": self._NAMES.get(tool, tool),
            "code": returncode,
        }
        # The tool's text is the reason; the generic hint would only send the
        # reader looking for output that is already on the next line.
        super().__init__(f"{headline}\n{self.stderr}" if self.stderr else headline, hint="")


class InvalidInputError(Md2starError):
    """Input file doesn't exist, isn't readable, or has a wrong extension."""

    default_hint = (
        "md2star accepts a single .md / .markdown file. Pass the path "
        "as the first positional argument."
    )


class UnsafePathError(Md2starError):
    """Filesystem path escapes the operation's sandbox (GUI folder browser)."""

    default_hint = (
        "Paths supplied to the GUI's /fs/* endpoints must stay inside "
        "the open folder root. `..` segments, absolute paths, and "
        "symlinks that resolve outside the root are rejected."
    )


def http_status(exc: Md2starError) -> int:
    """The HTTP status that fits *exc*, shared by the API and the GUI server.

    A missing tool is the host's problem (503), bad input the caller's (400),
    a document Pandoc refused to read is unprocessable (422). Anything else,
    LibreOffice failing on a document Pandoc accepted included, is ours (500).
    """
    if isinstance(exc, MissingDependencyError):
        return 503
    if isinstance(exc, InvalidInputError | UnsafePathError):
        return 400
    if isinstance(exc, ConversionFailed) and exc.tool == "pandoc":
        return 422
    return 500


# Explicit public surface: ``from md2star.errors import *`` re-exports only
# these names, and it documents the intended API for downstream importers.
__all__ = [
    "Md2starError",
    "MissingDependencyError",
    "TemplateNotFoundError",
    "RemoteResourceDisabledError",
    "ConversionError",
    "ConversionFailed",
    "InvalidInputError",
    "UnsafePathError",
    "http_status",
]
