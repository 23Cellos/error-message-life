import os
from pathlib import Path

LINE = (
    "ERR_PAPERJAM_503: Printer out of paper, out of ink, and out of office "
    "until after your five o'clock deadline."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(text, encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(output_dir / "entry.txt")
    os.chmod(output_dir / "entry.txt", 0o644)


if __name__ == "__main__":
    main()
