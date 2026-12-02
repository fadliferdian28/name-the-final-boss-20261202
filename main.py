"""Write the final-boss entry name to the make.fun output file."""

import os


NAME = "The Morrowless"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(NAME)
    with open(entry_path, "rb") as entry_file:
        written = entry_file.read()
    if written != NAME.encode("utf-8"):
        raise RuntimeError("entry.txt does not match the chosen name")


if __name__ == "__main__":
    main()
