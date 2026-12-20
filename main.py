"""Write a one-line out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY = (
    "Out of office until Monday. If it's urgent, call Priya — "
    "she has my password, my house key, and, since Tuesday, apparently my car."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
