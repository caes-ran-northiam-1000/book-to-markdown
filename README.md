# Book to Markdown

A Python application for converting EPUB and PDF books into navigable Markdown with source-location metadata for review and downstream RAG ingestion.

The project is designed around a shared conversion pipeline:

```text
EPUB/PDF → extractor → normalized document model → Markdown + manifest


EPUBs generally provide more semantic structure than PDFs. PDF text extraction can lose layout, reading order, tables, footnotes, and other formatting. Scanned PDFs may require a separately installed OCR tool.

Project status
The repository layout is a scaffold. Modules must be implemented before the package can convert books. The planned CLI and GUI entry points will become usable as their modules are added.

Requirements
Python 3.10 or newer
pypdf for PDF extraction
PySide6 for the optional graphical interface
Development installation
From the project root:

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
For a minimal EPUB-oriented environment:

pip install -e .
Planned usage
After the CLI and GUI modules are implemented:

book-to-markdown convert path/to/book.epub
book-to-markdown convert path/to/book.pdf --output path/to/book.md
book-to-markdown-gui
Output
A conversion is intended to produce:

A .md document containing book metadata, a linked table of contents, extracted content, and source-location markers where available.
A .manifest.json sidecar containing hashes, extraction details, warnings, and section metadata.
The Markdown document should remain the canonical parent document. RAG chunks should be generated downstream and retain the parent document ID, heading path, and source location.

Design principles
Preserve source wording and structure where extraction supports it.
Keep PDF and EPUB extraction separate from rendering.
Record provenance at the smallest practical unit, such as a PDF page or EPUB content file.
Do not silently invent headings, citations, licenses, or missing text.
Report extraction limitations and warnings.
Treat OCR text and inferred structure as potentially uncertain.
Keep chunking as a derived downstream operation.
Limitations
This tool extracts and formats text; it does not verify the contents of a book or its references. PDF layouts vary substantially, and extraction quality depends on the source file and extraction library. Scanned PDFs generally require OCR. Always review generated Markdown before relying on it.

Copyright and reuse terms vary by book and jurisdiction. Users are responsible for ensuring they have the rights to process, store, and redistribute source material and generated output.

Development
Run tests with:

pytest
Format and lint with:

ruff check .
ruff format --check .
See docs/ for architecture, output-format, limitations, development, and RAG-ingestion notes.