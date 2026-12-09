import os

# Famous last words before prod breaks: a "reversible" migration
# that can only be undone by retyping 40,000 rows by hand.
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
