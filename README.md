# Book to Markdown

A Python application for converting EPUB and PDF books into navigable Markdown with source-location metadata for review and downstream RAG ingestion.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Supported Formats](#supported-formats)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Planned Usage](#planned-usage)
- [Output Format](#output-format)
- [Design Principles](#design-principles)
- [Project Status](#project-status)
- [Limitations](#limitations)
- [Development](#development)
- [License](#license)
- [Contributing](#contributing)

## Overview

Book to Markdown is a Python application designed to convert EPUB and PDF books into well-structured Markdown documents with source-location metadata. The extracted Markdown is suitable for review and downstream RAG (Retrieval-Augmented Generation) ingestion.

### Key Characteristics

- **Dual format support**: EPUB and PDF input
- **Source-location metadata**: Preserves provenance information
- **RAG-ready output**: Structured for downstream chunking
- **Separate extraction**: Extraction is separate from rendering
- **Conservative approach**: Doesn't silently invent content

## Features

### Conversion Pipeline

```
EPUB/PDF → extractor → normalized document model → Markdown + manifest
```

### EPUB Handling

- Better semantic structure preservation
- Content file-based provenance
- Table of contents extraction
- Metadata preservation

### PDF Handling

- Text extraction via pypdf
- Page-based provenance
- Layout-aware extraction where possible
- OCR support for scanned PDFs (requires separate OCR tool)

### Output

- **Markdown document**: Metadata, TOC, content, source markers
- **Manifest JSON**: Hashes, extraction details, warnings, section metadata

## Supported Formats

### Input Formats

| Format | Quality | Notes |
|--------|---------|-------|
| EPUB | High | Better semantic structure, recommended |
| PDF | Variable | Depends on source file quality |
| Scanned PDF | Requires OCR | Needs separate OCR tool |

### Output Formats

- `.md` - Canonical Markdown document
- `.manifest.json` - Sidecar metadata file

## Prerequisites

- **Python**: 3.10 or newer
- **pypdf**: For PDF extraction
- **PySide6**: For the optional graphical interface (GUI)

## Installation

### Development Installation

```bash
cd book-to-markdown
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

### Minimal Installation

For EPUB-oriented environment:

```bash
pip install -e .
```

## Quick Start

### Project Status

⚠️ **The repository layout is a scaffold.** Modules must be implemented before the package can convert books. The planned CLI and GUI entry points will become usable as their modules are added.

### Planned Usage

After the CLI and GUI modules are implemented:

```bash
# Convert EPUB
book-to-markdown convert path/to/book.epub

# Convert PDF with custom output
book-to-markdown convert path/to/book.pdf --output path/to/book.md

# Launch GUI
book-to-markdown-gui
```

## Output Format

### Markdown Document

A conversion produces a `.md` document containing:
- Book metadata (title, author, etc.)
- Linked table of contents
- Extracted content
- Source-location markers where available

### Manifest JSON

A `.manifest.json` sidecar containing:
- Hashes
- Extraction details
- Warnings
- Section metadata

### RAG Integration

The Markdown document should remain the canonical parent document. RAG chunks should be generated downstream and retain:
- Parent document ID
- Heading path
- Source location

## Design Principles

### Preservation

- **Source wording**: Preserve original wording where extraction supports it
- **Structure**: Maintain original structure where possible
- **Provenance**: Record at smallest practical unit (PDF page, EPUB content file)

### Separation of Concerns

- **Extraction vs Rendering**: Keep PDF/EPUB extraction separate from rendering
- **Chunking**: Keep chunking as a derived downstream operation

### Honesty

- **No invention**: Don't silently invent headings, citations, licenses, or missing text
- **Report limitations**: Report extraction limitations and warnings
- **OCR uncertainty**: Treat OCR text and inferred structure as potentially uncertain

## Project Status

### Current State

The repository is a scaffold. Modules must be implemented before conversion functionality is available.

### Planned Modules

- EPUB extractor
- PDF extractor
- Document model normalization
- Markdown formatter
- Manifest generator
- CLI entry point
- GUI entry point

## Limitations

### PDF Extraction

- **Layout variability**: PDF layouts vary substantially
- **Quality depends on source**: Extraction quality depends on source file
- **Scanned PDFs**: Require OCR (not included)
- **Possible losses**: May lose layout, reading order, tables, footnotes

### General

- **No verification**: Does not verify book contents or references
- **Copyright**: Users are responsible for ensuring rights to process, store, and redistribute
- **Review required**: Always review generated Markdown before relying on it

## Development

### Run Tests

```bash
pytest
```

### Format and Lint

```bash
ruff check .
ruff format --check .
```

### Documentation

See `docs/` for:
- Architecture notes
- Output format specification
- Limitations documentation
- Development guidelines
- RAG ingestion notes

## License

MIT License. See [LICENSE](LICENSE).

## Contributing

Contributions are welcome! This is a scaffold project looking for implementation of the planned modules.

### Getting Started

1. Fork the repository
2. Create a feature branch
3. Implement a module (see docs/architecture.md)
4. Add tests
5. Submit a pull request

### Module Implementation Priority

1. EPUB extractor (highest priority - better structure)
2. Document model normalization
3. Markdown formatter
4. Manifest generator
5. PDF extractor
6. CLI entry point
7. GUI entry point (lowest priority)
