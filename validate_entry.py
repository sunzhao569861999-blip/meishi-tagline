"""Validate the entry: run main.py fresh and check its line."""

import os
import subprocess
import sys
import tempfile


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        run = subprocess.run([sys.executable, os.path.join(here, "main.py")],
                             env=env, capture_output=True, text=True)
        assert run.returncode == 0, run.stderr
        text = open(os.path.join(tmp, "entry.txt"), encoding="utf-8").read().strip()
    assert "\n" not in text, "must be one line"
    size = len(text)
    assert size <= 139, f"{size} chars exceeds 139"
    assert "bount" in text.lower()
    print(f"OK: one line, {size}/139 chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
