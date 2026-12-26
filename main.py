from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    recipe_bytes = (root / "ENTRY.txt").read_bytes()
    recipe = recipe_bytes.decode("utf-8")
    if not 1 <= len(recipe) <= 200 or recipe != recipe.strip() or "\n" in recipe or "\r" in recipe:
        raise ValueError("ENTRY.txt must contain one nonblank line of at most 200 characters")
    output = Path("/output")
    if not output.is_dir():
        output = root / "output"
        output.mkdir(exist_ok=True)
    (output / "entry.txt").write_bytes(recipe_bytes)
    print(recipe)


if __name__ == "__main__":
    main()
