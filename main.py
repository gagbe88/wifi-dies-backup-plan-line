"""Write the one sentence Wi-Fi backup plan to entry.txt for the make.fun contest."""

import os

LINE = (
    "When the Wi-Fi dies I will finally read the manual, which is in the drawer "
    "under the takeout menus, then order takeout and call it research."
)
MAX_CHARS = 240


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters, got {len(LINE)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
