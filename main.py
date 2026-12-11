import os

TEXT = (
    "I left early, took the scenic route to be responsible, and somehow arrived "
    "after the version of me that hit snooze twice — so technically I'm early, "
    "just in the wrong timeline."
)


def main() -> None:
    assert len(TEXT) <= 200 and "\n" not in TEXT
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
