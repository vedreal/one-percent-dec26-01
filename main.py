"""One Percent, One Last Line.

Writes one dramatic, funny final line from a smartphone at 1 percent
battery to /output/entry.txt (gate: UTF-8, 1-159 characters).
"""

import os

# Tournament winner (see NOTES.md): a dying phone forgives the lamp that
# got plugged in all night instead of it; the punch lands last, on the 1%.
LINE = (
    "Tell the lamp I forgive her. She got the cable, the socket, "
    "and all night with you. I got 1 percent."
)


def write_entry(path="/output/entry.txt"):
    assert 1 <= len(LINE) <= 159 and LINE.strip(), "gate: 1-159 chars"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return LINE


if __name__ == "__main__":
    write_entry()
