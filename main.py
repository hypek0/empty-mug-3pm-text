# Short entry about an empty mug and a signature ring.
from pathlib import Path


def main():
    fragments = [
        "3:04 p.m. ",
        "Empty since the 2:47 refill you swore was the last ",
        "— this ring is my signature ",
        "on a contract you keep renewing.",
    ]
    text = "".join(fragments)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(text) <= 160, len(text)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
