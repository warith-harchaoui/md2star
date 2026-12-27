"""Pandoc's own error text reaches every caller of the engine.

Before this file existed, ``_run_pandoc`` spawned Pandoc with
``subprocess.call`` and captured nothing: Pandoc wrote its reason to the file
descriptor the process inherited, ``convert`` returned the exit code, and each
caller was left to guess. The HTTP API answered 500 "conversion produced no
output file", the GUI's JSON carried an empty ``stderr``, and a library user
got an integer.

A fake ``pandoc`` on ``PATH`` stands in for the real one so the failure is
deterministic and every test here runs without Pandoc's own parser deciding
what counts as broken input.
"""

from __future__ import annotations

import json
import logging
import os
import stat
import threading
from pathlib import Path

import pytest

from md2star import cli

_MARKER = "Error parsing YAML metadata at line 2, column 9 (md2star-test)"


@pytest.fixture
def failing_pandoc(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Put a ``pandoc`` on ``PATH`` that explains itself on stderr and exits 64."""
    bin_dir = tmp_path / "fakebin"
    bin_dir.mkdir()
    exe = bin_dir / "pandoc"
    exe.write_text(f'#!/bin/sh\necho "{_MARKER}" >&2\nexit 64\n', encoding="utf-8")
    exe.chmod(exe.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    # No network: the default template would otherwise be fetched first.
    monkeypatch.setattr("md2star.pipeline._TEMPLATE_URLS", {}, raising=True)
    return exe


@pytest.fixture
def source(tmp_path: Path) -> Path:
    src = tmp_path / "note.md"
    src.write_text("# Hello\n\nSome text.\n", encoding="utf-8")
    return src


def test_the_library_raises_with_pandocs_reason(failing_pandoc: Path, source: Path) -> None:
    """``md2star.convert`` raises a typed error carrying the tool, code and text."""
    import md2star
    from md2star.errors import ConversionFailed

    with pytest.raises(ConversionFailed) as caught:
        md2star.convert(source, "docx", output=source.with_suffix(".docx"))
    exc = caught.value
    assert exc.tool == "pandoc"
    assert exc.returncode == 64
    assert _MARKER in exc.stderr
    assert _MARKER in str(exc)


def test_the_old_entry_point_still_returns_pandocs_code(
    failing_pandoc: Path, source: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The CLI keeps its exit code and now prints the reason on stderr."""
    assert cli.main(["docx", str(source)]) == 64
    assert _MARKER in capsys.readouterr().err


def test_the_api_answers_with_the_reason(failing_pandoc: Path) -> None:
    """A document Pandoc refuses is a 422 whose detail quotes Pandoc."""
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.testclient import TestClient

    from md2star.api import app

    r = TestClient(app).post(
        "/convert?fmt=docx",
        files={"file": ("note.md", "# Hello\n", "text/markdown")},
    )
    assert r.status_code == 422, r.text
    assert _MARKER in r.json()["detail"]


@pytest.fixture
def gui_port(tmp_path: Path):
    """A real GUI server on a free loopback port; yields the port."""
    from http.server import ThreadingHTTPServer

    from md2star import gui_server

    folder = tmp_path / "notes"
    folder.mkdir()
    gui_server._set_folder_root(folder.resolve())
    srv = ThreadingHTTPServer(("127.0.0.1", 0), gui_server._Handler)
    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    try:
        yield srv.server_address[1]
    finally:
        srv.shutdown()
        srv.server_close()
        thread.join(timeout=5)
        gui_server._set_folder_root(None)


def _render(port: int, markdown: str, fmt: str) -> tuple[int, str, str]:
    """POST /render; return the status, the body and the warnings header."""
    import http.client

    body = json.dumps({"markdown": markdown, "format": fmt})
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=60)
    try:
        conn.request(
            "POST",
            "/render",
            body=body,
            headers={"Host": f"127.0.0.1:{port}", "Content-Type": "application/json"},
        )
        resp = conn.getresponse()
        data = resp.read().decode("utf-8", errors="replace")
        return resp.status, data, resp.getheader("X-Md2star-Stderr") or ""
    finally:
        conn.close()


def test_the_gui_shows_the_reason(failing_pandoc: Path, gui_port: int) -> None:
    """The GUI's failure JSON carries Pandoc's text, not an empty string."""
    status, body, _warned = _render(gui_port, "# Hello\n", "docx")
    assert status == 422, body
    payload = json.loads(body)
    assert payload["ok"] is False
    assert _MARKER in payload["stderr"]


def test_concurrent_gui_renders_keep_their_warnings_apart(
    gui_port: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Two renders at once each report their own warning, never the other's.

    The GUI used to swap the process-wide ``sys.stderr`` for a capturing
    buffer around each render. Under ``ThreadingHTTPServer`` the second render
    replaced the first one's buffer, so a warning landed in whichever buffer
    was installed last. A barrier forces both renders to warn while the other
    is still running, which is the case the swap got wrong.
    """
    import md2star.pipeline as pipeline

    barrier = threading.Barrier(2, timeout=20)
    log = logging.getLogger("md2star.test")

    def _preprocess(raw: str, **_kw: object) -> str:
        barrier.wait()  # both renders are inside the engine now
        log.warning("render-warning %s", raw.strip())
        barrier.wait()  # neither leaves before both have warned
        return raw

    def _pandoc(_fmt, _md, output, _ref, _extra):  # noqa: ANN001, ANN202
        Path(output).write_bytes(b"not really a docx")
        return 0

    monkeypatch.setattr(pipeline, "preprocess_markdown", _preprocess)
    monkeypatch.setattr(pipeline, "_run_pandoc", _pandoc)
    monkeypatch.setattr(pipeline, "_TEMPLATE_URLS", {}, raising=True)

    results: dict[str, tuple[int, str, str]] = {}

    def _go(tag: str) -> None:
        results[tag] = _render(gui_port, f"{tag}\n", "docx")

    threads = [threading.Thread(target=_go, args=(tag,)) for tag in ("alpha", "omega")]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=60)

    assert set(results) == {"alpha", "omega"}, results
    for tag, other in (("alpha", "omega"), ("omega", "alpha")):
        status, body, warned = results[tag]
        assert status == 200, (tag, body)
        assert f"render-warning {tag}" in warned, (tag, warned)
        assert f"render-warning {other}" not in warned, (tag, warned)
