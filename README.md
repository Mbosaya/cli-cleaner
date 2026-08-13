# CLI Cleaner 🧹

A lightweight, zero-dependency command-line utility built in Python to automatically organize messy directories (like your Downloads folder) into structured category subfolders.

## Features
- Automatically sorts files into **Images**, **Documents**, **Archives**, **Code**, **Audio_Video**, and **Others**.
- Includes a `--dry-run` flag to preview organizational changes safely before moving files.
- Written in pure Python with built-in libraries (no `pip install` required!).

## Usage

Run the script on any target folder:
\`\`\`bash
python main.py "path/to/your/folder"
\`\`\`

Preview changes without moving files:
\`\`\`bash
python main.py "path/to/your/folder" --dry-run
\`\`\`

## License
MIT License