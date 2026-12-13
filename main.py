import os
from pathlib import Path

ENTRY = (
    "No manual included: I leak, ache, forget passwords, cry at insurance "
    "ads\u2014yet the 3 a.m. baby laughing on my chest makes returns "
    "impossible. \u2605\u2605\u2605\u2605\u2606"
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
