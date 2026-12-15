"""Deploying on a Friday: an archaeology dig of your own hubris."""

from pathlib import Path

ENTRY_TEXT = "A Friday afternoon deploy is just an archaeology dig through layers of your own hubris."

def main():
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        file_path = output_dir / "entry.txt"
        file_path.write_text(ENTRY_TEXT, encoding="utf-8")
    except (PermissionError, OSError):
        file_path = Path("entry.txt")
        file_path.write_text(ENTRY_TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
