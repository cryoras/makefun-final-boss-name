"""Write the final boss name identically on every run."""

import os


ENTRY = "The Unmaking Bell"


def main():
    assert 1 <= len(ENTRY) <= 60 and ENTRY.strip(), "ENTRY must pass the 1-60 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as artifact:
        artifact.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
