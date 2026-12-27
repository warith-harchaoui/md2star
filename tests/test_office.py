"""Every LibreOffice call goes through ``md2star.office``, under a private profile.

LibreOffice locks its user profile. A second ``soffice`` started on a profile
the user's own LibreOffice already holds exits 0, writes nothing and prints
nothing (measured). Only the forward PDF path used to pass
``-env:UserInstallation``; ``md2star twin`` on a ``.odt`` and the template
thumbnails of ``--smart-layout`` ran on the default profile, so they failed or
vanished whenever the user had LibreOffice open.

The fake ``soffice`` below reproduces that lock: without
``-env:UserInstallation`` it exits 0 and writes no PDF. LibreOffice itself is
never started, so these tests run on any machine.
"""

from __future__ import annotations

import logging
import os
import re
import stat
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[1]

_FAKE_SOFFICE = r"""#!/bin/sh
echo "$*" >> "$FAKE_SOFFICE_LOG"
private=no; outdir=""; src=""; prev=""
for a in "$@"; do
  case "$a" in -env:UserInstallation=*) private=yes;; esac
  if [ "$prev" = "--outdir" ]; then outdir="$a"; fi
  prev="$a"; src="$a"
done
if [ "${FAKE_SOFFICE_MODE:-}" = "fail" ]; then
  echo "soffice-test: source file could not be loaded" >&2
  exit 1
fi
# The user's own LibreOffice holds the default profile: exit 0, write nothing.
if [ "$private" = no ]; then exit 0; fi
base=$(basename "$src"); stem="${base%.*}"
printf '%%PDF-1.4 fake\n' > "$outdir/$stem.pdf"
"""

_FAKE_PDFTOPPM = r"""#!/bin/sh
for a in "$@"; do prefix="$a"; done
printf 'png' > "$prefix-1.png"
"""


def _install(bin_dir: Path, name: str, body: str) -> None:
    exe = bin_dir / name
    exe.write_text(body, encoding="utf-8")
    exe.chmod(exe.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


@pytest.fixture
def soffice_log(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Fake ``soffice`` + ``pdftoppm`` first on ``PATH``; returns the argv log."""
    bin_dir = tmp_path / "fakebin"
    bin_dir.mkdir()
    _install(bin_dir, "soffice", _FAKE_SOFFICE)
    _install(bin_dir, "pdftoppm", _FAKE_PDFTOPPM)
    log = tmp_path / "soffice.log"
    log.write_text("", encoding="utf-8")
    monkeypatch.setenv("FAKE_SOFFICE_LOG", str(log))
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    return log


def _a_file(tmp_path: Path, name: str) -> Path:
    path = tmp_path / name
    path.write_bytes(b"not parsed by the fake")
    return path


def test_twin_on_a_non_native_format_survives_an_open_libreoffice(
    soffice_log: Path, tmp_path: Path
) -> None:
    from md2star.reverse import _normalize_to_readable

    work = tmp_path / "work"
    work.mkdir()
    pdf = _normalize_to_readable(_a_file(tmp_path, "letter.odt"), work)
    assert pdf.suffix == ".pdf" and pdf.exists()


def test_template_thumbnails_survive_an_open_libreoffice(soffice_log: Path, tmp_path: Path) -> None:
    from md2star.pptx_layout import _render_all_pages

    pages = _render_all_pages(_a_file(tmp_path, "designer.pptx"))
    assert pages == {1: b"png"}


def test_a_failed_thumbnail_render_is_reported(
    soffice_log: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """The catalog still degrades to no thumbnails, but says why, out loud."""
    from md2star.pptx_layout import _render_all_pages

    monkeypatch.setenv("FAKE_SOFFICE_MODE", "fail")
    with caplog.at_level(logging.WARNING, logger="md2star"):
        assert _render_all_pages(_a_file(tmp_path, "designer.pptx")) == {}
    warned = [r.getMessage() for r in caplog.records if r.levelno >= logging.WARNING]
    assert any("source file could not be loaded" in m for m in warned), warned


def test_every_soffice_invocation_uses_a_private_profile(soffice_log: Path, tmp_path: Path) -> None:
    """Drive the three callers, then read every argv the fake received."""
    from md2star.pipeline import _convert_docx_to_pdf
    from md2star.pptx_layout import _render_all_pages
    from md2star.reverse import _normalize_to_readable

    work = tmp_path / "work"
    work.mkdir()
    _convert_docx_to_pdf(_a_file(tmp_path, "report.docx"), tmp_path / "out" / "report.pdf")
    _normalize_to_readable(_a_file(tmp_path, "letter.rtf"), work)
    _render_all_pages(_a_file(tmp_path, "designer.pptx"))

    calls = [line for line in soffice_log.read_text(encoding="utf-8").splitlines() if line]
    assert len(calls) >= 3, calls
    for call in calls:
        assert "-env:UserInstallation=file:" in call, call


def test_only_the_office_module_starts_libreoffice() -> None:
    """No other module builds a ``--convert-to`` command or looks for soffice."""
    offenders = []
    for path in sorted((_ROOT / "md2star").rglob("*.py")):
        if path.name == "office.py":
            continue
        text = path.read_text(encoding="utf-8")
        if '"--convert-to"' in text or re.search(r"^def _?find_soffice\b", text, re.M):
            offenders.append(path.relative_to(_ROOT).as_posix())
    assert offenders == [], offenders
