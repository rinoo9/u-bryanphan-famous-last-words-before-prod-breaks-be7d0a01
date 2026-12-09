"""Famous Last Words Before Prod Breaks — round 2 entry.

A one-liner for the make.fun bounty: the last confident sentence a
developer says right before production falls over — spoken as if the
rollback plan were a real plan, which it is not.
"""

import os

ENTRY = "Don't worry, the migration is reversible — I just have to retype all 40,000 rows by hand."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
