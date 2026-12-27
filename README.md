# md2star

[🇫🇷](https://github.com/warith-harchaoui/md2star/blob/main/LISEZMOI.md) · [🇬🇧](https://github.com/warith-harchaoui/md2star/blob/main/README.md)

[![PyPI](https://img.shields.io/pypi/v/md2star.svg)](https://pypi.org/project/md2star/)
[![CI](https://github.com/warith-harchaoui/md2star/actions/workflows/ci.yml/badge.svg)](https://github.com/warith-harchaoui/md2star/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![License: BSD-3-Clause](https://img.shields.io/badge/license-BSD--3--Clause-green.svg)
![Status: stable](https://img.shields.io/badge/status-stable-brightgreen.svg)
[![Local-first](https://img.shields.io/badge/privacy-local--first-2f6f5e.svg)](#the-promise)

**Convert Markdown into professional DOCX, PPTX and PDF documents
using Pandoc, branded templates, and practical automation.**

Drop a [⭐️](https://github.com/warith-harchaoui/md2star) on GitHub if my help deserves it.

![logo](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/logo.png)

`md2star` is a cross-platform command-line tool that wraps **Pandoc**
with a curated styling layer. It handles the parts Pandoc alone gets
wrong: list spacing, bibliography injection, LaTeX math, Mermaid
diagrams, image embedding, table widths, PPTX slide isolation. You stay
in Markdown and never open Word to fix layout.

md2star is battle-tested: it ships on PyPI, its CI runs green on every push,
and its tagged releases follow semantic versioning — currently v3.14.1, one of
the longest release histories in the [AI Helpers](https://github.com/warith-harchaoui/ai-helpers)
suite. It builds on two sibling packages from that suite: `os-helper`
(shared filesystem and logging primitives) and `best-engine-ai-helper` (the
local-model transport behind the three opt-in AI passes: the `--lint` syntax
fixer, alt-text drafting, and `--diagrams` reconstruction).

## The Promise

**Local-first by design.** md2star runs entirely on your machine: Markdown is
converted to DOCX/PPTX/PDF locally via Pandoc/LibreOffice; your documents are
never uploaded to a third-party service, no telemetry, no account, no cloud
lock-in. Part of the [AI Helpers](https://github.com/warith-harchaoui/ai-helpers)
suite: sovereignty over your data through local-first Open Source.

*The one honest caveat:* the **content** of your document stays local. Two
optional, clearly-flagged conveniences may touch the network, and only when you
let them: the bundled default template is fetched once from `deraison.ai` if you
have no local `--reference-doc` (pass `--offline` to force the vendored template
and never reach out), and remote `![](https://…)` images are embedded only when
you pass `--allow-remote-images`. Neither ever sends your Markdown anywhere.

*DOCX mode, Musk's five-step engineering algorithm rendered live:*

| Light | Dark |
|---|---|
| ![md2star DOCX, light](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/light.png) | ![md2star DOCX, dark](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/dark.png) |

*PPTX mode, Kawasaki's 10/20/30 pitch deck rendered live:*

| Light | Dark |
|---|---|
| ![md2star PPTX, light](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/pptx-light.png) | ![md2star PPTX, dark](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/pptx-dark.png) |

*GUI mode, the local Overleaf-style editor with live PDF preview
(`md2star gui`):*

| Light | Dark |
|---|---|
| ![md2star GUI, light](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/gui-light.png) | ![md2star GUI, dark](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/gui-dark.png) |


## Documentation

[💻 Documentation](https://deraison.ai/ai-helpers/docs/md2star-doc/)

[🗺️ Landscape](https://github.com/warith-harchaoui/md2star/blob/main/LANDSCAPE.md)

[📋 Examples](https://github.com/warith-harchaoui/md2star/blob/main/EXAMPLES.md)

## Why md2star? (the honest "just use Pandoc" answer)

Pandoc is a **converter**; md2star is a **deliverable**. Pandoc turns
Markdown into a valid `.docx`; md2star turns Markdown into a `.docx` you can
send to a client without opening Word, and reads it back into editable
Markdown when it comes home. md2star does not out-Pandoc Pandoc: it *calls*
Pandoc and adds the curated template, the Mermaid/image/PDF glue, the reverse
`md2star twin` path, and a CI-enforced round-trip that raw Pandoc makes you
build yourself. It sits *on top of* Pandoc; it never asks you to give Pandoc up.

The full case, the styling gaps raw `pandoc report.md -o report.docx` leaves on
your desk, the one place "just use Pandoc" has no answer (the reverse path plus
round-trip guarantee), and where Pandoc really is the right tool, is in
**[WHY_MD2STAR_OVER_PANDOC.md](https://github.com/warith-harchaoui/md2star/blob/main/WHY_MD2STAR_OVER_PANDOC.md)**.

## Why md2star? (the honest "just use an AI deck tool" answer)

Gamma, Copilot, [Presenton](https://presenton.ai/) and the research systems
behind them ([PPTAgent](https://aclanthology.org/2025.emnlp-main.728/),
EMNLP 2025) **write the deck**. md2star writes nothing: your Markdown is the
source of truth, your designer's template is the design, and the job in
between is mapping one onto the other. If you have neither the words nor a
template yet, that category is the right tool and this one is not.

Where it stops being a matter of taste is what you get back.

[SlidesGen-Bench](https://arxiv.org/html/2601.09487) (2026) measured editability as a level read from the file's own structure, and found a **structural barrier**: across the systems it scored, aesthetic strength was *inversely* correlated with editability depth, and nothing was good at both. A deck that looks right and cannot be edited is a picture of a deck.

md2star's bet is that the barrier is an artefact of *generating* design rather than inheriting it. Take the design from a human designer's own template and the output stays native OOXML the whole way down: real placeholders, a real outline, speaker notes where notes go, alt text on the pictures.

And where those systems verify their own work with a model, md2star measures
it. [ACE](https://arxiv.org/abs/2608.24103) (2026) drives its self-correction
loop with a natural-language judge and needs a "strict-peak rollback" to undo
the regressions that loop introduces; md2star's Ralph Eyeball Loop runs the
same shape with **two eyes**, and the arithmetic one wins — a measurement
cannot prefer a worse slide, and it still works with no model installed at all.

The row-by-row comparison, scored honestly including where md2star loses, is
in **[LANDSCAPE.md](https://github.com/warith-harchaoui/md2star/blob/main/LANDSCAPE.md)**.

## How it works

![How md2star works: Markdown in, a branded DOCX, PPTX or PDF out — and the trip back](https://raw.githubusercontent.com/warith-harchaoui/md2star/main/assets/diagrams/how-it-works.png)

## Installation

`md2star` is a Python package distributed on PyPI. Installation via
[pipx](https://pipx.pypa.io/) is recommended: it isolates the
package in its own venv and puts the four CLIs (`md2star`,
`md2docx`, `md2pptx`, `md2pdf`) on your PATH. Pandoc is the only
hard system dependency; LibreOffice is needed for `md2pdf`; Node.js
is needed for Mermaid; Ollama is needed for `--lint`.

- macOS 🍎 : `brew install pandoc pipx`
  (install `brew` thanks to [brew.sh](https://brew.sh/)), or run the
  one-shot idempotent bootstrap `bash scripts/brew.sh --with-pdf`

  ```bash
  pipx ensurepath          # one-time: add ~/.local/bin to PATH
  pipx install md2star

  # (install `brew` itself via https://brew.sh/)
  # Optional: PDF output needs LibreOffice
  brew install --cask libreoffice
  # Optional: Mermaid diagrams need Node.js
  brew install node
  # Optional: --lint and AI alt-text need a local model runtime (Ollama today)
  brew install ollama
  ```

- Ubuntu 🐧 : `sudo apt-get install pandoc pipx`

  ```bash
  pipx ensurepath
  pipx install md2star

  # Optional dependencies
  sudo apt-get install libreoffice nodejs
  curl -fsSL https://ollama.com/install.sh | sh   # ollama
  ```

- Windows 🪟 : `winget install --id JohnMacFarlane.Pandoc`

  ```powershell
  python -m pip install --user pipx
  python -m pipx ensurepath
  pipx install md2star

  # Optional dependencies
  winget install --id TheDocumentFoundation.LibreOffice
  winget install --id OpenJS.NodeJS
  winget install --id Ollama.Ollama
  ```

### Install from source (development path)

```bash
git clone https://github.com/warith-harchaoui/md2star.git
cd md2star
make install            # checks deps, runs `pipx install .`
```

Prefer plain `pip` into a venv? Two requirement files at the repo root
point straight at `pyproject.toml` (which stays the single source of
truth for version pins):

- `requirements.txt`: **runtime** (`-e .`: langdetect + Pillow), enough
  to run `md2docx` / `md2pptx` / `md2pdf`.
- `requirements-dev.txt`: **dev + test** (`-e .[dev]`: pytest, ruff,
  pytest-cov, pypdf, the api/mcp deps, and kreuzberg).

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt        # runtime only
# or
pip install -r requirements-dev.txt    # runtime + test/lint stack
```

### Updating

| Platform | Command |
|----------|---------|
| Any (PyPI install) | `pipx upgrade md2star` |
| macOS / Linux from source | `make update` (git pull + `pipx install --force .`) |
| Windows from source | `powershell -ExecutionPolicy Bypass -File scripts\update.ps1` |

### For development

```bash
make dev                # creates .venv/ with `pip install -e .[dev]`
source .venv/bin/activate
python -m pytest tests/ -v
```

---

## Quick start

```bash
pipx install md2star          # one line, gets you the four CLIs + GUI
md2star doctor                # confirm the environment is healthy
md2star example -o report.md  # the bundled example, something to convert
md2docx report.md             # markdown → DOCX
md2pptx report.md             # markdown → PPTX
md2pdf  report.md             # markdown → PDF (needs LibreOffice)
md2star gui                   # local browser editor with live PDF preview
md2star twin report.pdf       # any document → an editable Markdown twin (pipx install 'md2star[ocr]')
md2star audit report.pptx     # what is wrong with a deck: overlaps, overflow, tiny type (md2star[pptx])
```

Prefer plain `pip`? Two `requirements` files mirror the install profiles:
`pip install -r requirements.txt` for the CLI, `pip install -r
requirements-gui.txt` for the CLI + GUI (same wheel, the GUI adds no
extra Python dependencies).

Prefer HTTP or MCP? md2star also ships a FastAPI surface and an MCP server:

```bash
pip install 'md2star[api,mcp]'

md2star-api                    # FastAPI: /gui, /health, /doctor, /convert, /extract, /audit, docs at /docs
curl -F 'file=@report.md' 'http://localhost:8008/convert?fmt=docx' -o report.docx
# open http://localhost:8008/gui for a minimal drop-a-file browser bench

md2star-mcp                    # the same routes as MCP tools (doctor, convert, extract, audit…)
```

`md2star-api` and `md2star-mcp` listen on `0.0.0.0:8008` so the same image runs
in a container; set `MD2STAR_HOST=127.0.0.1` to keep them on this machine, and
`MD2STAR_PORT` to move the port.

> The `md2star-api` server also serves a **minimal browser bench** at
> `GET /gui`: drop a `.md`, pick a format, download the result. It is the
> lightweight sibling of the full `md2star gui` editor (live PDF preview).

md2star has exactly one command line — `md2star` (built with click), with
`md2docx` / `md2pptx` / `md2pdf` as shorthands for the three conversions. And
md2star packages itself as
a **Claude Skill / OpenCode skill** so an agent can drive it: see
[`skills/md2star/`](https://github.com/warith-harchaoui/md2star/blob/main/skills/md2star/SKILL.md) and [`skills/README.md`](https://github.com/warith-harchaoui/md2star/blob/main/skills/README.md).
The full catalogue of what should invoke md2star (phrasings, commands, file
situations) lives in **[TRIGGERS.md](https://github.com/warith-harchaoui/md2star/blob/main/TRIGGERS.md)**.

See **[docs/installation.md](https://github.com/warith-harchaoui/md2star/blob/main/docs/installation.md)** for the full
per-OS matrix (macOS / Ubuntu / Fedora / Arch / Windows), feature-
by-feature dependency table, verification recipe, and the
troubleshooting guide.

## Supported outputs

| Format | Status | Requires                            | CLI                          |
|--------|--------|--------------------------------------|-------------------------------|
| DOCX   | Beta   | Pandoc                              | `md2docx file.md`            |
| PPTX   | Beta   | Pandoc                              | `md2pptx file.md`            |
| PDF    | Beta   | Pandoc + LibreOffice (`soffice`)    | `md2pdf  file.md`            |

"Beta" means the format works for the common cases, has automated
test coverage, and has been used to ship real documents. The
table-render bug that haunted v1.x's PDF pipeline (cells leaking out
of the table as a vertical paragraph dump) is fixed in v2.0.0: the
bundled template was rebuilt from a Pandoc-clean baseline.

## Examples (the punchy ones)

**1. Plain markdown → branded DOCX**

```bash
md2docx report.md --author "Ada Lovelace"
```

Gives you `report.docx` with the bundled template's fonts,
margins, and heading styles, the first `# Heading` lifted to the
document title, today's date localized to the document language,
and the author rendered in the subtitle.

**2. Scientific paper with bibliography**

```bash
md2docx paper.md --author "Dr. Renegade Researcher" \
                 --bib references.bib \
                 --bibliography-name "References"
```

Pandoc's `citeproc` resolves `[@einstein1905]` references against the
BibTeX file and appends a "References" section at the end.

**3. PDF that matches the DOCX 1:1**

```bash
md2pdf paper.md --author "Dr. Renegade Researcher" --bib references.bib
```

Renders the DOCX through headless LibreOffice, so the PDF inherits
every md2star polish: branded template, Mermaid PNGs, table
styles, localized dates.

A self-contained cookbook with more recipes lives at
**[EXAMPLES.md](https://github.com/warith-harchaoui/md2star/blob/main/EXAMPLES.md)**.

---

## Local GUI (`md2star gui`)

Prefer a browser to a terminal? `md2star gui` launches an
Overleaf-style local editor: Markdown on the left, a **live PDF
preview** on the right, and one-click DOCX / PPTX / PDF downloads.

```bash
pip install 'md2star[gui]'    # self-documenting "I want the GUI" install
md2star gui                   # opens http://127.0.0.1:8765 in your browser
md2star gui --port 9000       # pick a port (auto-falls-back if taken)
md2star gui --no-browser      # just print the URL, don't auto-open
```

> `md2star[gui]` resolves to the **same wheel** as plain `md2star`: the GUI is
> bundled and needs no extra Python packages, so `pip install md2star` already
> includes it. The `[gui]` form is just a clearer way to say "I'm here for the
> editor."

What it gives you:

- **Live PDF preview** rendered in-page with PDF.js: no round trip
  through Word or a PDF viewer.
- **Folder browser** confined to a single folder you open, so you can
  edit a whole project's `.md` files (open / read / save / create /
  delete) without leaving the page.
- **In-session reference template**: drag a `template.docx` /
  `template.pptx` in, and this session brands its output with it.
- **Draft auto-save** to the cache dir, so a browser crash or a
  restart never loses your text.

It is **local-first and offline**: the server binds to `127.0.0.1`
only, the entire frontend (PDF.js, CodeMirror, Tailwind, fonts) is
vendored inside the package, and it fronts the exact same converter as
the CLI. No data ever leaves your machine. Since v2.6.0 the GUI ships
in the core wheel; there is nothing extra to install (the
`pip install 'md2star[gui]'` command is a self-documenting alias for the
same wheel, not a separate download).

---

## Features

- **Frictionless Conversion**: Write in Markdown with your favorite editor (`emacs`, `vim`, `Sublime Text`, `Obsidian`, …) and produce styled `.docx`, `.pptx`, and `.pdf` files.
- **Local GUI** (`md2star gui`): an offline, localhost-only browser editor with a live PDF preview, a root-confined folder browser, in-session template upload, and draft auto-save. Bundled in the core wheel, nothing extra to install. See [Local GUI](#local-gui-md2star-gui).
- **LaTeX Math Support**: Robust rendering of complex formulas in both documents and slides.
- **Mermaid Diagrams**: ` ```mermaid ` blocks are rendered locally to PNG via the official Mermaid CLI and embedded automatically (requires Node.js ≥16).
- **Intelligent Metadata**:
  - Automatic **Title Extraction** from your first `# Heading`.
  - Smart **Subtitle Injection** combining Author and localized Date.
  - **Language Detection** via `langdetect`: date formats ship for 10 languages (English, French, Spanish, German, Italian, Portuguese, Dutch, Russian, Japanese, Chinese), with translated weekday/month names in 7 (fr, es, de, it, pt, nl, ru).
- **Scientific-Ready**: Native **BibTeX** integration via Pandoc's `citeproc`, for documents with managed reference libraries.
- **Native Footnotes**: Markdown footnotes (`text[^1]` + `[^1]: …`) pass straight through Pandoc's `footnotes` extension to real Word footnotes: DOCX gets true bottom-of-page footnotes, PPTX collects them into per-slide notes. No special syntax, no preprocessing. See [EXAMPLES.md §10](https://github.com/warith-harchaoui/md2star/blob/main/EXAMPLES.md#10-footnotes).
- **Automatic Cleanups** (quiet quality-of-life): remote `http(s)://` images downloaded for embedding (opt-in), HTML `<table>` blocks converted to Pandoc pipe-tables, and standalone images split off PPTX slides that contain a table (Pandoc otherwise drops them).
- **Reversible by Design**: md2star's output is a *faithful, recoverable* render, not a one-way dead end.

  Read the DOCX back with Pandoc and your headings, your `**bold**`/`*italic*`/`` `code` `` emphasis, your tables and your lists come back intact. Render all the way to PDF and read that back with [kreuzberg](https://github.com/Goldziher/kreuzberg): the `md → docx → pdf → text` round trip is the exact identity `g(f(x)) = x` for prose, bullet lists, multi-page documents and footnotes — verified in CI before every release.

  Repeated conversions converge on a **stable fixed point** instead of drifting. See [Round-trip fidelity](#round-trip-fidelity).
- **Markdown twin (reverse direction)**: `md2star twin <file>` reads **any PDF, or anything LibreOffice can convert to one,** back into an *editable* `<stem>.md` **plus an `assets/` folder**. Tables return as GFM pipe tables, and every embedded image is scraped out then re-linked.
  - Add `--diagrams` (opt-in, needs a local model — see the LLM Linter below) and node-and-edge figures are **re-authored as Mermaid** through a *target-matching eyeball loop*: render a candidate with the same `mmdc` the forward path uses, compare it against the scraped original with a local vision model, and iterate until it matches.
  - Other clean vector figures are re-authored as editable SVG the same way.
- **Interface in your language**: the CLI and the local GUI read message catalogues through `os_helper.Catalog`, the loader shared across the suite (stdlib `gettext` underneath, no new dependency). French is complete for every surface a person reads: the audit's findings and verdict, the line every conversion ends on, the GUI's chrome, every typed error with its hint, and `md2star doctor`.
  - **`doctor --json` deliberately stays English**, since its section names are dictionary keys and its statuses are tokens you grep.
  - **The triggers differ on purpose.** The CLI answers to `MD2STAR_LANG` *only* — it must not change the language of output a script greps just because `$LANG` says so — while the GUI negotiates `Accept-Language`, because a browser asking for French is a person asking.
  - **A partial catalogue degrades, it does not break.** Untranslated messages keep their English source. The audit's finding *kinds* stay English everywhere, since they are the machine vocabulary you grep.
  - **Adding a language** means copying `md2star/data/locales/fr/LC_MESSAGES/md2star.po` and running `python scripts/compile_catalogs.py`, a thin command line over `os_helper.compile_catalogs`. The `.mo` is written in Python, so GNU gettext's `msgfmt` is never a build dependency.

- **Template-Intelligent PPTX**: `md2pptx --smart-layout --template <designer.pptx>` maps each slide onto a real designer template's own named layouts (a marketing deck routinely ships 20-40) instead of Pandoc's ~7 generic ones, with the fit **measured before any model is asked**. The whole mechanism has its own section: [Template-Intelligent PPTX](#template-intelligent-pptx).
- **Deck Audit** (`md2star audit <deck.pptx>`): ask any PowerPoint what is wrong with it — text overlapping text, shapes past the canvas edge, placeholders nobody filled, type under a 12 pt legibility floor, and text that needs more room than its box gives it (reported with the size that *would* fit).
  - It reads **any** `.pptx`, not only one md2star produced.
  - It is pure arithmetic on the OOXML: no model, no renderer, no network, and the file is never written to.
  - It exits `1` on a defect and `0` when only observations remain (`--strict` counts overruns too), so it drops straight into CI or a pre-commit hook. `--json` for machines.
  - `POST /audit` on the HTTP surface exposes the same thing, which makes it an MCP tool as well.
- **Graceful Image Path Resolution**: URLs, absolute paths, and relative paths all "just work". Relative `![](images/foo.png)` references resolve against the input file's directory, so `md2docx subdir/file.md` from any cwd still finds the image. No need to `cd` into the source folder first.
- **Zero-Config Branding**: drop a `template.docx` / `template.pptx` next to your Markdown and md2star will pick it up automatically as `--reference-doc`. If neither exists, md2star fetches the `deraison.ai` default template by default (since v2.5.0) and caches it; pass `--no-remote-templates` / `--offline` to use the bundled template instead.
- **Discoverable CLI**: every wrapper supports `--help` / `-h` and prints the md2star-specific flags followed by `pandoc --help`, so the full conversion surface is one command away. Try `md2docx --help`, `md2pptx --help` or `md2star --help`.

  `md2star doctor` goes further and reports the optional extras too (`[pptx]`, `[ocr]`, `[api]`, `[mcp]`), each with what it unlocks and the exact `pip install`. A pip extra leaves no trace at runtime, so otherwise the only way to find out a feature is missing is to run it and watch it fail.
- **Opt-in LLM Linter**: a local model pass fixes syntax-level mistakes — broken image links, unclosed fences, malformed pipes — **before** Pandoc parses the file. **Off by default** so conversions stay deterministic; pass `--lint` to opt in.
  - **The model is not named here.** The backend and model come from the suite's **brief → engine contract**: md2star ships a committed `md2star/llm.brief.yaml` describing what its AI passes need, and [`best-engine-ai-helper`](https://pypi.org/project/best-engine-ai-helper/) resolves it against *your* machine on first use, writing the concrete pick to a gitignored `md2star/llm.engine.yaml`. There is **no hard-coded model tag anywhere in the package**.
  - **The transport owns the daemon.** Currently local Ollama, which means md2star never runs `ollama serve` or `ollama pull` itself.
  - **The pass is never load-bearing.** If no local model can be resolved, `--lint` warns and falls back to the original Markdown.
- **AI-Drafted Alt-Text**: with `--lint`, every empty `![](src)` reference gets a vision-model-drafted alt text in the document's own language, using the surrounding heading and prose as context (cached per image). The vision model comes from the same resolved engine as the linter.
- **Companion: AI Template Adapter**: when you need to brand a corporate
  PPTX template that doesn't follow Pandoc's standard layout names, use the
  sibling [md2star-adapt](https://github.com/warith-harchaoui/md2star-adapt)
  tool to build a compatible reference doc from the template + its PDF
  export.

---

## Template-Intelligent PPTX

`md2pptx --smart-layout --template <designer.pptx>` maps each slide onto a real
designer template's own named layouts — a marketing deck routinely ships 20 to 40
— instead of Pandoc's ~7 generic ones.

Opt-in (`pip install 'md2star[pptx]'`) and best-effort, on the same engine
contract as the [LLM Linter](#features). Worked example in
[EXAMPLES.md §12](https://github.com/warith-harchaoui/md2star/blob/main/EXAMPLES.md#12-template-intelligent-pptx).

### How a layout gets chosen

Selection is **measured before it is judged**.

1. **Count the slide.** Words, bullets, images, table size.
2. **Measure each layout.** Every placeholder's EMU geometry becomes a text
   capacity at a **30 pt floor** — Guy Kawasaki's 10/20/30 rule, which is what
   makes "does this fit?" arithmetic rather than opinion.
3. **Exclude the impossible.** An image with no picture placeholder, a table
   with no body placeholder: those layouts go out up front.
4. **Rank what is left** by occupancy against a ~55 % target, so a slide lands
   neither crammed nor marooned.
5. **Ask a model** among the plausible candidates. It sees the quantities and
   each layout's capacity, not just a list of feature names.
6. **Let geometry overrule it.** Name a layout that cannot hold the content and
   the measurement wins.
7. **Confirm visually.** A vision model checks that pick against the
   candidates' actual rendered thumbnails, not just their captions — and the
   candidates it is shown come from that slide's own geometric ranking, so a
   tie-break arbitrates between layouts the fit model says can carry the slide.
   Rank them by whatever the catalogue lists first instead, and you get a
   vision model recommending a two-column content design for a cover.

Two guards sit on top of that:

- **It may not flatten the deck.** Asked slide by slide, a model will happily
  answer with the same layout every time, and a tie-break between near-equals
  is not a licence to redesign. Once a layout carries half the slides, a
  further override onto it is declined and the measured pick stands.
- **A wrong pick is moved, not shrunk.** When the judge reports a slide its
  layout simply is not carrying, the Ralph Eyeball Loop re-selects from the
  geometric ranking rather than shrinking type on a decision that was wrong to
  begin with (`--eyeball-iterations N`). A layout a slide has already been
  moved off is never offered again.

### What composition scoring looks at

Scored from the template's own geometry, not from taste:

- content piled into one corner;
- a body box sitting above its title;
- boxes that fail to share an edge;
- whether a focal image lands on a rule-of-thirds line;
- whether each image's **real aspect ratio** matches the box it would go in,
  read from the file header — so a panorama routes to an image-top layout and a
  portrait to a half-and-half one without either rule being written down.

A mismatch is reported in the terms a reader would notice: *it will be
letterboxed or cropped*. Remote URLs and unreadable files are skipped rather
than penalised, because selection does no network I/O and no signal is not a
bad signal. A `python-pptx` assembler then builds the deck directly on the
chosen layout.

### `--reference-slides`: cloning the designer's own slide

This goes one level deeper than the layout. It **clones the designer's example
slide** for that layout and replaces its content, so the slide inherits their
accent bars, numbered step chevrons and decorative rules — the shapes that make
a deck look like *itself*, and that no layout carries — along with their bullet
glyph, face, size and colour.

Nothing they *wrote* comes with it. Every text frame is either filled with your
content or retired, and retiring tells filler from design: the "01" of a
numbered step stays, a bare text box goes, an autoshape is emptied but kept.
Their stand-in photo is dropped from the file itself, not merely from the slide.

A page that cannot honestly carry a slide is **declined rather than
half-filled**:

- a three-column design needs three bullets;
- an image slide needs a picture slot, and a page built around a photograph
  needs an image — their stand-in has to go, and the rest of the page was
  composed around the shape of it;
- a page with a chart or a table on it is refused outright;
- a page is refused when your text would have to **shrink past 12 pt** to fit
  frames the designer sized for their own line. The question worth asking is
  not "does it overflow" but "how small would it have to get", since a renderer
  answers overflow by quietly shrinking the type.

Every refusal falls through to the assembler above, so the flag only ever adds.
Among the pages that do qualify, a slide with an image takes the one whose slot
is biggest, since contain-fitting makes that slot the size the reader actually
sees.

### The Ralph Eyeball Loop has two eyes, and only one needs a model

Every pass also runs the deterministic audit over the file just written and
feeds each finding back as a verdict. `--eyeball-iterations N` therefore does
real work on a machine with no vision model, no LibreOffice and no network.

Where the two eyes disagree, **the measurement wins**: a model looking at a
render cannot see an overrun the renderer has already hidden by shrinking the
type.

Being a measurement, it also knows the answer and not merely the complaint. An
overrun is reported with the size that *would* fit, so the loop applies the
exact correction in one shot instead of nudging toward it — and when that size
is itself under 12 pt, it stops offering to shrink and goes looking for a
bigger box.

Cloning sharpens both ends of this seam:

- A cloned slide is judged against **the designer page it was cloned from**.
  The candidate is literally that page with your words in it, so a discrepancy
  is about this slide rather than about the layout family.
- The loop gains a correction it never had. When nothing bounded applies, it
  moves the slide onto **another of the designer's demonstrations of the same
  layout** before even considering a layout swap. Only once every page has been
  judged and refused does the slide fall through.

### The deck is editable, not merely pretty

- Each slide's title goes into the layout's own title placeholder, so the file
  has real entries in PowerPoint's outline pane and a sensible screen-reader
  reading order.
- Every placeholder left unfilled is removed, rather than shipping a "Click to
  add title" ghost under each overlay.
- A Pandoc `::: notes` block reaches the notes pane rather than the slide.
- Markdown alt text reaches each picture's accessible description.

### Kawasaki decks: `--min-pt 30`, hints, nothing dropped

`--min-pt N` turns the 30 pt target into a floor for the deck itself, not only
for choosing layouts:

- body text goes **into** the layout's own placeholders and keeps the size,
  colour, face and bullets the template declares when they clear N; nothing
  is set under N and nothing auto-shrinks;
- a layout that cannot hold a slide at N does not fit it, so the slide goes to
  a roomier one; what no layout holds becomes continuation slides titled
  "(suite)" / "(cont.)"; the eyeball loop moves or splits, never shrinks;
- `md2star audit deck.pptx --min-pt 30` fails on content under 30 pt (footer
  chrome excepted: date / footer / slide-number, fields, a single bottom line).

Nothing is dropped any more, with or without the flag: every bullet and word
reaches the slide, tables and long code included; the cover keeps its
subtitle (front matter `subtitle`, `author`, `date`); notes written after a
slide's `---` stay with it; both columns of `:::: {.columns}` are filled.

Explicit hints bypass the models: `## Title {layout="Big Number"}` names a
layout exactly; `{.statement}`, `{.bignumber}`, `{.quote}`, `{.recap}`,
`{.agenda}`, `{.section}`, `{.closing}`, `{.photo}` name a role; a "What we
have learned" / "Qu'est-ce que nous avons appris" slide goes to `Recap`; an `#`
past the cover is a section divider. `MD2STAR_LLM_MODEL` / `MD2STAR_VLM_MODEL`
pick the models, `--refresh-catalog` rebuilds the cached layout catalog.

`{.photo}` (or `{layout="Photo"}`) puts the image inside the template's
full-bleed picture frame, cropped to cover it, with the title in the banner;
the banner, logo and footer are redrawn above the photo, and any other words go
to the speaker notes. The models never pick that page on their own. A code
block goes into a single box, one source line per paragraph, in
`MD2STAR_MONO_FONT` when it is set (else the template's mono face, else
Consolas).

An image title becomes a photo credit. `![](photo.jpg "Courtesy of https://…")`
prints the title in italics on a small white-on-dark plate inside the picture's
frame, bottom right, or top right when the title band holds the bottom. A web
address is shortened to its site (`Courtesy of nga.gov`) and the full address
becomes the link, on the credit and on the picture. A credit too long for one
line goes onto two, broken after a slash, rather than being cut. This holds on the `--smart-layout` path (a
lone picture, a column, the full-bleed Photo page, a cloned page) and on the
plain Pandoc path. The plate is named `md2star-credit`, and the audit exempts it
from the type floors and the overlap check.

md2star also chooses where each title, caption and bullet line ends, from the
face's real advance widths: a line never ends on « de » or « the », never
starts with « : » or « % », and a number stays with its unit. The breaks are
written as explicit line breaks, which PowerPoint and LibreOffice keep. Speaker
notes are left to the renderer.

### The closing audit

Every run ends with a **deterministic layout audit** of the file just written:

- shapes off the canvas;
- text over text, and an image covering more than 10 % of a text box (a
  full-bleed background, 80 % of the canvas or more, is not counted);
- unfilled placeholders;
- type under 12 pt;
- **text a reader cannot separate from what is behind it** — the WCAG ratio,
  with the backdrop resolved through the slide, the layout and the master the
  way a renderer resolves it;
- text that needs more room than its box gives it, reported with the size that
  *would* fit.

No model, no render, no network. It is the half of a visual review arithmetic
can settle, which is why the quality gate still runs on a machine with no LLM
at all.


## Usage Guide

### 1. Simple Export
```bash
md2docx myfile.md
```
*Generates `myfile.docx`*.

### 2. Scientific Paper (with Citations and Math Formulas)
```bash
md2docx work.md --author "Dr. Renegade Researcher" --bib references.bib --bibliography-name "References" --lang en-US
```
*Generates `work.docx`*.


### 3. Presentation Slides
```bash
md2pptx slides.md --author "Speaker Name"
```
*Generates `slides.pptx`*.

### 4. Branded Slides with Custom Template
```bash
md2pptx slides.md --reference-doc my_branded_template.pptx
```

### 5. PDF Output
```bash
md2pdf paper.md --author "Dr. Renegade Researcher" --bib references.bib
```
*Generates `paper.pdf`* (via headless LibreOffice; requires `soffice` on PATH).

### 6. Opt-in LLM Syntax Lint

```bash
# default: lint is OFF, conversions are deterministic
md2docx draft.md

# opt in (resolves a local model on first use, then runs)
md2docx draft.md --lint

# explicit no-op (same as the default; kept for unambiguous scripting)
md2docx draft.md --no-lint
```

When you pass `--lint`, a local model fixes broken image links, unclosed code fences, and malformed table pipes before Pandoc sees the file. The same `--lint` flag also fills empty `![](src)` alt text via a local vision model, written in the document's own language.

**Which model, and how it is chosen (brief → engine contract).** md2star does not hard-code a model tag.

It ships a committed `md2star/llm.brief.yaml` describing what its AI passes need: local, text + vision, low latency, multilingual. On first use, [`best-engine-ai-helper`](https://pypi.org/project/best-engine-ai-helper/) resolves that brief against *your* machine and writes the concrete backend + model pick to a gitignored `md2star/llm.engine.yaml`. Every later run just reads that engine file.

All calls go through `best_engine_ai_helper.llm.chat`, and the transport (currently local Ollama) owns the daemon and serving lifecycle: md2star never runs `ollama serve` or `ollama pull` itself.

If no local model can be resolved, `--lint` warns on stderr and falls back to the original Markdown, so the conversion always succeeds. `best-engine-ai-helper` is a core dependency, so this works out of the box.

---

## Template Adapter (separate repo)

For branded PPTX templates whose layout names don't follow Pandoc's
defaults, use the companion tool
[md2star-adapt](https://github.com/warith-harchaoui/md2star-adapt). It runs
a three-phase pipeline: extract theme/logo/shapes from the PPTX, classify
each layout with a local VLM (Ollama) against the matching PDF, then
assemble a Pandoc-compatible reference doc, producing a
`branded_ref.pptx` you feed back to md2star via `--reference-doc`.

It lives in its own repo because its dependencies (PyMuPDF, lxml,
python-pptx, requests + a running Ollama VLM) are much heavier than the
core conversion pipeline needs, and the correctness profile (VLM-driven)
is different in kind from md2star's deterministic core.

---

## Examples

A self-contained cookbook lives at **[EXAMPLES.md](https://github.com/warith-harchaoui/md2star/blob/main/EXAMPLES.md)**,
covering titles, Mermaid, lists, multi-column slides, LaTeX math,
bibliographies, branded templates, language detection, page breaks, and
[footnotes](https://github.com/warith-harchaoui/md2star/blob/main/EXAMPLES.md#10-footnotes).

You can also find more complex examples inside the [`tests/examples/`](https://github.com/warith-harchaoui/md2star/blob/main/tests/examples) directory. To natively batch-compile all documents inside the folder, execute the bash runner:
```bash
cd tests/examples
./run.sh
```

Below are basic `.docx` and `.pptx` files generated dynamically during our test suite from sample Markdown files:

**Word Documents Examples**
- Basic Title [assets/docx/basic.docx](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/basic.docx) *(from [basic.md](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/basic.md))*
  ```bash
  md2docx assets/docx/basic.md
  ```
- Author Injected [assets/docx/with_author.docx](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/with_author.docx) *(from [with_author.md](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/with_author.md))*
  ```bash
  md2docx assets/docx/with_author.md --author "Tester"
  ```
- Bibliography [assets/docx/with_bib.docx](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/with_bib.docx) *(from [with_bib.md](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/with_bib.md))*
  ```bash
  md2docx assets/docx/with_bib.md --bib "assets/references.bib" --bibliography-name "References"
  ```
- Language & Date (French) [assets/docx/with_lang.docx](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/with_lang.docx) *(from [with_lang.md](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/with_lang.md))*
  ```bash
  md2docx assets/docx/with_lang.md --author "User"
  ```
- Math Formulas [assets/docx/math.docx](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/math.docx) *(from [math.md](https://github.com/warith-harchaoui/md2star/blob/main/assets/docx/math.md))*
  ```bash
  md2docx assets/docx/math.md
  ```
- Footnotes [tests/examples/footnotes_document.docx](https://github.com/warith-harchaoui/md2star/blob/main/tests/examples/footnotes_document.docx) *(from [footnotes_document.md](https://github.com/warith-harchaoui/md2star/blob/main/tests/examples/footnotes_document.md))*
  ```bash
  md2docx tests/examples/footnotes_document.md
  ```

**PowerPoint Slides Examples**
- Extensive Example [assets/pptx/example.pptx](https://github.com/warith-harchaoui/md2star/blob/main/assets/pptx/example.pptx) *(from [example.md](https://github.com/warith-harchaoui/md2star/blob/main/assets/pptx/example.md))*
  ```bash
  md2pptx assets/pptx/example.md
  ```
- Branded Template [tests/examples/branded_slides.pptx](https://github.com/warith-harchaoui/md2star/blob/main/tests/examples/branded_slides.pptx) *(from [branded_slides.md](https://github.com/warith-harchaoui/md2star/blob/main/tests/examples/branded_slides.md) + [Presentation1.pptx](https://github.com/warith-harchaoui/md2star/blob/main/tests/examples/Presentation1.pptx))*
  ```bash
  md2pptx tests/examples/branded_slides.md --reference-doc tests/examples/Presentation1.pptx
  ```

---

## Quality & Reliability


`md2star` is built for reliability. Our automated test suite covers:
- [x] **Metadata accuracy**: title extraction, author injection, and subtitle composition.
- [x] **Bibliography rendering**: citeproc pipeline against the curated [references.bib](https://github.com/warith-harchaoui/md2star/blob/main/assets/references.bib) snapshot.
- [x] **Date localization**: French weekday/month rendering and date-format injection.
- [x] **Preprocessor invariants**: list spacing, code-block preservation, HTML-table conversion, pipe-table separator normalization, image width injection, language detection, mermaid fallback, math-in-code unwrapping, PPTX slide isolation.
- [x] **Offline-mode enforcement**: every network-touching phase refuses to run with `--offline`.
- [x] **Deck geometry**: `md2star audit <deck.pptx>` measures any PPTX for shapes off the canvas, text over text, unfilled placeholders, type under 12 pt, and text that overruns its box — model-free, so it is a real gate rather than an opinion, and it runs at the end of every `--smart-layout` conversion.
- [x] **Cloned-slide hygiene**: with `--reference-slides`, a designer template is synthesised page by page and the built deck is checked both ways — the accent bar, the logo, the "01" ornament, the master's bullet glyph and the picture's place in the stacking order all survive, while not one line of the designer's filler text and not their stand-in photo reaches the file (the photo's relationship is dropped too, so it cannot travel inside the package unseen).
- [x] **Comparison integrity**: the star tables in LANDSCAPE / PAYSAGE must match the CSVs the positioning maps are drawn from, so the figure can never plot ratings the documents no longer claim.

### Integration tests (shell)

Requires **Pandoc** installed:
```bash
make test
```

### Unit tests (Python)

Requires **pytest** and your generated virtual environment:
```bash
python -m pytest tests/ -v
```

For more details, see [tests/README.md](https://github.com/warith-harchaoui/md2star/blob/main/tests/README.md).

---

## Round-trip fidelity

Converting to `.docx` doesn't trap your content in a binary format. md2star's
output is a **faithful, reversible rendering** of your Markdown: read the
`.docx` back with any DOCX reader and the source content comes home.

**What survives `md → docx → md`:**

| Construct                       | Recovered? |
|----------------------------------|:----------:|
| Headings (section levels)       | ✅ |
| `**bold**` / `*italic*`         | ✅ |
| Inline `` `code` `` spans       | ✅ (via Pandoc) |
| Pipe tables (every cell)        | ✅ |
| Bullet & numbered lists         | ✅ |
| Paragraph text                  | ✅ |

**It reaches a fixed point.** The round-trip is idempotent in the
mathematical sense: running it twice yields the same document as running it
once (`g(g(x)) == g(x)`), so repeated conversions *converge* instead of
accumulating cruft. This is enforced in CI by
[`tests/test_roundtrip.py`](https://github.com/warith-harchaoui/md2star/blob/main/tests/test_roundtrip.py), which converts a fixture
to DOCX, reads it back with Pandoc's native reader, and asserts both content
survival and the fixed-point property.

The one thing md2star *adds* on each run, by design, is a localized **date
subtitle** re-stamped with today's date; that (and cosmetic details like line
wrapping and the exact dash count in a table separator, which carry no
meaning) is normalized out before the idempotence check. Nothing else drifts.

**Reproduce it yourself** (any DOCX reader works; the built-in Pandoc path
needs no extra install):

```bash
md2docx report.md --offline            # report.md → report.docx
pandoc report.docx -t gfm --wrap=none  # report.docx → Markdown on stdout
```

**The `pdf → md` direction is exact too, and checked in CI before every release.** Rendered all the way
to a PDF and read back with [kreuzberg](https://github.com/Goldziher/kreuzberg)
(`extract_file_sync(path, config=ExtractionConfig(output_format=OutputFormat.PLAIN))`),
the round-trip `md → docx → pdf → text` is the **identity** `g(f(x)) = x`, proven
by exact, whole-document string equality under an explicit *normal form* in
[`tests/test_roundtrip_ocr.py`](https://github.com/warith-harchaoui/md2star/blob/main/tests/test_roundtrip_ocr.py), run for real on a full
LibreOffice + kreuzberg toolchain by the CI job every release tag starts, and
by the pre-push hook wherever both tools are installed. It holds for:

- **paragraphs** of any length (line wrapping is reflowed back);
- **bullet lists**;
- **multi-page** documents (page-number footers are normalized out);
- **footnotes**, numeric `[^1]` and named `[^aa]` alike: the footnote *text* is
  recovered even though the renderer renumbers the label.

What a PDF *cannot* give back is markup it never stored: inline emphasis, heading
*levels*, and table structure render to plain text; their words survive, their
markup does not. That structured markup is exactly what the DOCX reader above
recovers, so the two directions together cover the whole document.

---

## Customization

### Metadata Defaults
Adjust your global defaults in `md2star/data/metadata.yaml`:
```yaml
author: "Your Default Name"
date_format: "%A, %e %B %Y"
lang: "en-US"
```

Chosen conventions:

  + `date_format` uses an `strftime()`-style format string.
See [C/POSIX date-time formatting documentation](https://pubs.opengroup.org/onlinepubs/9699919799/functions/strftime.html) for more information.

  + `lang` uses a BCP 47 language tag (e.g., `en-US`, `fr-FR`).
See [RFC 5646 documentation](https://datatracker.ietf.org/doc/html/rfc5646) for more information.

### Styling Templates

Two levels of customization, from project-local to global:

**Per-project** (recommended): drop a `template.docx` or `template.pptx` next to your Markdown file. Every md2star wrapper auto-detects it and passes it as `--reference-doc`. Commit it alongside your source so collaborators and CI produce identical branded output.

If neither `template.docx` (preferred) nor the legacy `.pandoc-reference.docx` (still honored with a deprecation notice) exists, md2star fetches the default `deraison.ai` template **by default** (since v2.5.0) and caches it under XDG:

```
https://deraison.ai/template.docx
https://deraison.ai/template.pptx
```

Pass `--no-remote-templates` (or the hard `--offline` switch) to skip that fetch and use the bundled template shipped inside the wheel. A failed download (no network, 404, timeout) also falls back to the bundled template, so a conversion never breaks just because `deraison.ai` is unreachable. You then edit the local/cached copy in Word / PowerPoint / LibreOffice and commit it whenever you're happy with the styling.

**Global** (changes the bundled default for every project that hasn't pinned its own): modify the master templates in `md2star/data/` to change fonts, margins, or logos:
- `md2star/data/template.docx`
- `md2star/data/template.pptx`

These are shipped inside the wheel and used as the offline fallback when no
`template.{docx,pptx}` is found next to your Markdown. After editing, run
`make reinstall` so the changes take effect for already-installed CLIs.

---

## Developer Documentation

For contributors and advanced users interested in the inner workings of our Python logic and AST parsing hooks, check our internal API guides:
- [Developer Guide](https://github.com/warith-harchaoui/md2star/blob/main/docs/developer_guide.md)

---

## Related Projects

- **[Pandoc](https://pandoc.org/)**: The engine that makes document conversion universal.
- **[MarkItDown](https://github.com/microsoft/markitdown)**: A utility by Microsoft that performs the reverse operation, converting Office documents and other formats *into* Markdown.
- **[Obsidian](https://obsidian.md/)**: Our recommended environment for writing high-fidelity Markdown.
- **[Zotero](https://www.zotero.org/)**: The ideal research companion for managing your `.bib` bibliographies.

---

## Troubleshooting

| Issue | Solution |
|------|----------|
| `md2docx: command not found` | Add `~/.local/bin` to your PATH (`pipx ensurepath`) and restart your shell. |
| `pandoc: command not found` | Install [Pandoc](https://pandoc.org/installing.html). |
| `mmdc` errors / mermaid blocks left as code | Install Node.js ≥16 so `npx` can fetch `@mermaid-js/mermaid-cli`. |
| Want the LLM linter to run | Pass `--lint`. It is off by default. With `--lint`, `best-engine-ai-helper` resolves a local model for this machine and its transport (local Ollama today) serves it; md2star never runs `ollama serve` or `ollama pull` itself. Without a resolvable model, the pass warns on stderr and the conversion goes on with the original Markdown. |
| `--lint` printed a model-pull error | The first run resolves and pulls whatever local model `best-engine-ai-helper` picks for this machine (see "Which model, and how it's chosen" above; there is no fixed tag, so the name varies by machine). If the pull failed (e.g. offline), md2star warns on stderr and falls back to the original Markdown; fix your network and re-run. |
| `md2pdf: LibreOffice not found` | Install LibreOffice (`brew install --cask libreoffice` / `apt-get install libreoffice` / winget). |
| PPTX template layout warnings | Normal if a template lacks standard slide-layout names; output is still valid. |
| Remote image not embedded | Pass `--allow-remote-images` to opt into the download (md2star is offline-by-default). |

---

## Security model & offline mode

No `.md` file you process can make a network call on its own. Remote
images stay opt-in via `--allow-remote-images`. Since v2.5.0 the
`deraison.ai` reference template is fetched by default when no local
`template.{docx,pptx}` exists (cached under XDG, bundled fallback on
failure); use `--no-remote-templates` to skip it. The `--offline`
switch is the hard kill-switch that forbids every network touch and
makes the refusal explicit in scripts. Full security model:
**[SECURITY.md](https://github.com/warith-harchaoui/md2star/blob/main/SECURITY.md)**.

## Roadmap & status

- See **[ROADMAP.md](https://github.com/warith-harchaoui/md2star/blob/main/ROADMAP.md)** for what's coming and what's
  explicitly NOT in scope.
- See **[CHANGELOG.md](https://github.com/warith-harchaoui/md2star/blob/main/CHANGELOG.md)** for the per-release diff.
- See **[docs/audit.md](https://github.com/warith-harchaoui/md2star/blob/main/docs/audit.md)** for the latest honest
  engineering audit (forces, risks, priorities).

## Contributing

See **[CONTRIBUTING.md](https://github.com/warith-harchaoui/md2star/blob/main/CONTRIBUTING.md)** for the quickstart,
project layout, the gates and the PR checklist. The TL;DR is `make dev` +
`python -m pytest tests/` + `ruff check md2star/ tests/ scripts/` +
`ruff format --check .`.

## Rust spin-off

A separate project, [`md2star-rs`](https://github.com/warith-harchaoui/md2star-rs), reaches for the same "Markdown in, faithful DOCX/PPTX out" goal without Pandoc: a pure-Rust reader → AST → writer pipeline, compiled into a single static binary with zero runtime dependency. No Pandoc install, so it runs on phones, on locked-down machines, and eventually in WASM.

The trade-off is that it is a focused subset rather than a replacement. Missing: bibliography and citations (no stable Rust CSL processor yet), math → OMML, embedded images and hyperlink relations in the PPTX backend.

Reach for `md2star-rs` when you need a zero-install single binary for straightforward Markdown → Word/PowerPoint. Stay on `md2star` for citations, math and maximum fidelity.

## Author

[Warith HARCHAOUI](https://linkedin.com/in/warith-harchaoui)

---

## License

Distributed under the **[BSD 3-Clause License](https://github.com/warith-harchaoui/md2star/blob/main/LICENSE)**, the same
permissive license used by scikit-learn and other major scientific
Python projects.

**Author:** [Warith HARCHAOUI](https://www.linkedin.com/in/warith-harchaoui/)
