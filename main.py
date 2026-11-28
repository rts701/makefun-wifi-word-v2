import os


ENTRY = "Moody"

# The gate requires 1-20 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 20, "entry must be 1-20 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
