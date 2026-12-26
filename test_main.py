import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


def test_line_gate():
    assert 1 <= len(main.LINE) <= 159
    assert main.LINE.strip()
    main.LINE.encode("utf-8")


def test_write_entry():
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "out", "entry.txt")
        main.write_entry(path)
        with open(path, encoding="utf-8") as f:
            assert f.read() == main.LINE


if __name__ == "__main__":
    test_line_gate()
    test_write_entry()
    print("OK", len(main.LINE), "chars:", main.LINE)
