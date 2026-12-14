"""Plant Apology Day: a tiny holiday for today, in one line."""

import os

ENTRY = (
    "Plant Apology Day: tell monstera Momo sorry for 9 dry days, "
    "water her 200 ml, turn her 90° to the window, and bow once before coffee."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
