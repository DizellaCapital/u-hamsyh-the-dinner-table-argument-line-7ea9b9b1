"""Dinner-table argument line, v2: cutting spaghetti with a knife.

One first-person sentence. The opinion breaks a dinner-table taboo every
guest knows (never cut spaghetti); the scene is the punishment, doubled:
disowned once for the act, once for confessing it. Stdlib only, no I/O
beyond the entry file, no network, no randomness, byte-identical on
every run.
"""

import os

LINE = (
    "I cut my spaghetti with a knife, and my Italian grandmother "
    "has disowned me twice \u2014 once for the knife, "
    "once for telling her."
)


def write_entry() -> str:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    entry_path = os.path.join(target, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return entry_path


if __name__ == "__main__":
    write_entry()
