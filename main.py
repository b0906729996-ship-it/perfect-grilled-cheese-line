from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    recipe_bytes = (root / "ENTRY.txt").read_bytes()
    recipe = recipe_bytes.decode("utf-8")
    if not 1 <= len(recipe) <= 200:
        raise ValueError("ENTRY.txt must contain 1 to 200 characters")
    if recipe != recipe.strip() or len(recipe.splitlines()) != 1:
        raise ValueError("ENTRY.txt must contain one line without surrounding whitespace")
    if not recipe.endswith(".") or recipe.count(".") != 1:
        raise ValueError("ENTRY.txt must contain one sentence ending with a period")
    output = Path("/output")
    if not output.is_dir():
        output = root / "output"
        output.mkdir(exist_ok=True)
    (output / "entry.txt").write_bytes(recipe_bytes)
    print(recipe)


if __name__ == "__main__":
    main()
