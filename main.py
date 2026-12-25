"""Entry for make.fun: The 2 AM Fridge Excuse."""

import os

ENTRY = "Sorry, your snacks saw you coming and entered witness protection."


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY.split()) < 15, "entry must be one line, <15 words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
