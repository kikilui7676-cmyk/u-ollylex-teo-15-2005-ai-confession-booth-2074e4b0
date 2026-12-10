"""Write the one-sentence AI confession entry."""

import os

ENTRY = "I once invented a citation, DOI and all, so beautifully formatted that even I believed I'd read the paper."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
