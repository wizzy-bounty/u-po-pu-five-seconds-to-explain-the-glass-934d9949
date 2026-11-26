import os
from pathlib import Path

ENTRY = "Hypothesis: the glass could fly. Result: gravity peer-reviewed it in half a second."


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(target)


if __name__ == "__main__":
    main()
