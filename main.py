# Entry line: 200 characters, at the 200-character limit.
import os
from pathlib import Path

LINE = (
    "I simmer chicken, ginger and shiitake 45 minutes; at 11:47 p.m. I whisk "
    "miso, soy and chili oil in a bowl, add 90-second noodles, a 6-minute "
    "egg, scallions and burnt garlic oil Grandpa called perfume."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
