"""Enable running the command-line application with ``python -m book_to_markdown``."""

from book_to_markdown.app.cli import main


if __name__ == "__main__":
    raise SystemExit(main())