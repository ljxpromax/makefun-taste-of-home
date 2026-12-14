"""Write the one-line home recipe entry for make.fun."""

import os

ENTRY = (
    "Mom's tomato egg: scramble the eggs in the tomato juice first, "
    "then add the tomatoes back — it tastes like Sunday and costs "
    "almost nothing."
)


def main() -> None:
    # The bounty gate accepts 1 to 200 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
