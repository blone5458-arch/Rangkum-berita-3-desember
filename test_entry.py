#!/usr/bin/env python3
"""Tests for main.py: runs it twice, checks determinism, size and dimensions.
Uses only the standard library. Run: python3 test_entry.py
"""
import hashlib
import os
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def png_size(p: Path):
    data = p.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    w, h = struct.unpack(">II", data[16:24])
    return w, h


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        out1 = Path(td) / "run1" / "entry.png"
        out2 = Path(td) / "run2" / "entry.png"
        for out in (out1, out2):
            env = dict(os.environ, ENTRY_OUTPUT=str(out))
            r = subprocess.run([sys.executable, str(ROOT / "main.py")],
                               capture_output=True, text=True, env=env)
            assert r.returncode == 0, f"main.py failed: {r.stderr}"
            assert out.exists(), "output not written"
        h1, h2 = sha256(out1), sha256(out2)
        assert h1 == h2, f"not deterministic: {h1} != {h2}"
        size = out1.stat().st_size
        assert size <= 1024 * 1024, f"too large: {size}"
        w, h = png_size(out1)
        assert w <= 1024 and h <= 1024, f"too big: {w}x{h}"
        print(f"PASS determinism sha256={h1}")
        print(f"PASS size {size} bytes (<= 1048576)")
        print(f"PASS dimensions {w}x{h} (<= 1024x1024)")
    print("ALL TESTS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
