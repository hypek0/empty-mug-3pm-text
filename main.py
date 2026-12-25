# An empty mug makes its afternoon case after six stapler refills.
from pathlib import Path


def main():
    fragments = [
        "Ava, it's 3 PM; empty since 1:15. ",
        "I've watched you refill your stapler 6 times. ",
        "Demote me and dust gets tenure. ",
        "I'm your afternoon; refill me, please.",
    ]
    text = "".join(fragments)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(text) <= 160, len(text)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
