import os
from pathlib import Path

LINE = (
    "New rule: next reply is a four-minute voice note defending your side. "
    "No speeding up, no 'long story short.'"
)


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
