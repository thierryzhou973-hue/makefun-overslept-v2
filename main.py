"""Overslept excuse one-liner entry.

The dream had a loading screen and the alarm was
buffering in another room: two small tech failures
stacked into one excuse. It stays honest about
sleeping in while blaming the buffering, not fate.
"""
import os

DREAM = "Sorry — my dream had a loading screen"
ALARM = "and my alarm was buffering in another room."
ENTRY = DREAM + ", " + ALARM


def write_entry():
    """Write the excuse to entry.txt in the output folder."""
    assert "buffering" in ENTRY, "tech failure missing"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
