"""The Dinner Table Argument Line — ice in red wine.

Writes one unpopular food-opinion sentence to /output/entry.txt.
Stdlib only, deterministic, no network, no randomness.
The line is a first-person confession at the writer's own wedding:
the opinion (ice belongs in red wine) is the act itself, and the
closing clause reframes the toast as the verdict on the vows.
"""

import os

TEXT = (
    "I put ice in my red wine at my own wedding, "
    "and the toast still tasted better than the vows."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
