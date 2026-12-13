import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Stunning graphics, zero save points: "
    "one (1) body, knees that forecast rain, and a brain replaying an "
    "awkward 2014 handshake at 3 a.m., not sleeping. "
    "Would not respawn."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
