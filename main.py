"""One-line product review of being human."""
import os
from pathlib import Path

REVIEW = (
    "One nonrefundable body, eight hours' mandatory downtime nightly, "
    "knees filing complaints at forty, spine invoicing me for sitting, "
    "memory deleting itself — still renewed. ★★★☆☆"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(out_dir / "entry.txt", 0o644)


if __name__ == "__main__":
    main()
