import os
from pathlib import Path

TEXT = "One star. Eight hours pawing his mouse kept Slack green; he napped on my sofa, got promoted, paid me kibble."
# The review itself is the whole entry: one grievance, one punchline.


def main() -> None:
    assert 1 <= len(TEXT) <= 130
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
