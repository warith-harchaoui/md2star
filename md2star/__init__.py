"""md2star: Markdown → DOCX/PPTX/PDF bridge built on Pandoc.

Module summary
--------------
Public package surface for md2star: :func:`convert` (Markdown to DOCX, PPTX
or PDF, returning a :class:`ConvertResult` and raising
:class:`ConversionFailed` with Pandoc's or LibreOffice's own error text),
its :class:`ConvertOptions`, plus the preprocessor entry points, importable
from here or from ``md2star.preprocessing``.

Usage
-----
>>> import md2star
>>> callable(md2star.convert)  # md2star.convert("note.md", "docx").path
True
>>> from md2star import preprocess_markdown
>>> out = preprocess_markdown("# Hello\\n", base_dir=".")
>>> print(out.splitlines()[0])  # '# Hello'
# Hello

Author
------
[Warith HARCHAOUI](https://linkedin.com/in/warith-harchaoui)
"""

from __future__ import annotations

# Single source of truth for the package version. Hatchling reads this
# string at build time (see ``[tool.hatch.version]`` in pyproject.toml),
# so the wheel metadata, ``md2star --version``, the HTTP/MCP surfaces and
# the GUI banner can never drift apart again — bump it here and nowhere
# else. (v2.5.1/v2.5.2 drifted precisely because two copies existed.)
__version__: str = "3.15.0"

from .errors import ConversionFailed
from .pipeline import ConvertOptions, ConvertResult
from .pipeline import convert_document as convert
from .preprocessing import (
    fill_empty_alt_text,
    lint_with_llm,
    preprocess_markdown,
    render_mermaid_local,
)

__all__ = [
    "__version__",
    "convert",
    "ConvertOptions",
    "ConvertResult",
    "ConversionFailed",
    "preprocess_markdown",
    "render_mermaid_local",
    "fill_empty_alt_text",
    "lint_with_llm",
]
