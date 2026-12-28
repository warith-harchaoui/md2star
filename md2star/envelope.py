"""The JSON envelope md2star prints for a program to read.

Every JSON output is ``{"ok": true, "data": <result>, "error": null}``. A
refusal while JSON was asked for prints ``{"ok": false, "data": null,
"error": {"type": ..., "message": ...}}`` on stdout and keeps its line on
stderr, so a program never reads an empty stdout as an empty result. The same
contract holds across the AI Helpers suite (lot 7.4, 2026-12-28); md2star keeps
its own exit codes (1, 2, 127, 130).
"""

from __future__ import annotations

import json
import sys


def emit(data: object) -> None:
    """Print *data* on stdout inside a successful envelope."""
    # ok says the command did its job: an audit that finds defects is still ok.
    _write({"ok": True, "data": data, "error": None})


def fail(kind: str, message: str) -> None:
    """Print a failed envelope on stdout: *kind* names the exception type."""
    # data stays null on a failure: no partial result reads as a whole one.
    _write({"ok": False, "data": None, "error": {"type": kind, "message": message}})


def _write(envelope: dict[str, object]) -> None:
    # stdout, never stderr: the envelope is the result, the journal goes elsewhere.
    # ensure_ascii=False keeps the French findings readable in a terminal.
    print(json.dumps(envelope, indent=2, ensure_ascii=False), file=sys.stdout)
