from pathlib import Path
# Small entry that prints its verdict line when run.

ENTRY = "Only Admins Can Send Verdicts"
# The group-chat name, written exactly as the entry.


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
