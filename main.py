from pathlib import Path

SLOGAN = "Make fun. Get paid. make.fun."


def check_slogan(text):
    if not isinstance(text, str) or not text.strip():
        raise SystemExit("slogan must be non-blank text")
    if len(text) > 140:
        raise SystemExit("slogan must fit in 140 characters")
    if "\n" in text:
        raise SystemExit("slogan must stay on one line")
    return text


def main():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(check_slogan(SLOGAN), encoding="utf-8")


if __name__ == "__main__":
    main()
