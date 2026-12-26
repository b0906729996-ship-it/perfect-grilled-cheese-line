from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    entry = (root / "ENTRY.txt").read_text(encoding="utf-8")
    output = Path("/output")
    if not output.is_dir():
        output = root / "output"
        output.mkdir(exist_ok=True)
    (output / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
