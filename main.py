"""Write one original one-line excuse for forgetting to reply."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I read your text while brushing my teeth, nodded at the mirror "
    "like that counted as sending it, and the mirror never had the decency "
    "to correct me."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
