#!/usr/bin/env python3
"""climb.py's multi(): a flag's values from EVERY time it is given. `done ID --with a --with b` once committed only
`a`, and only `a` went through the library and board gates (chirper-zero's Seven to Five v10, 30 Nov: the song and
motifs.md were left out of ec65aeb7e and committed by hand in e55528910).

  python3 tools/tests/test_climb_multi.py      (from ~/.config/chirp; well under a second; no git, no files)
"""
import os
import sys
import unittest

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, TOOLS)
import climb  # noqa: E402


class Multi(unittest.TestCase):
    def test_one_flag_many_values(self):
        self.assertEqual(climb.multi(["done", "x", "--with", "a", "b", "--note", "n"], "--with"), ["a", "b"])

    def test_repeated_flag(self):
        a = ["done", "x", "--with", "a", "--note", "n", "--with", "b", "c", "--keep", "--with", "d"]
        self.assertEqual(climb.multi(a, "--with"), ["a", "b", "c", "d"])

    def test_absent_and_empty(self):
        self.assertEqual(climb.multi(["done", "x", "--note", "n"], "--with"), [])
        self.assertEqual(climb.multi(["done", "x", "--with", "--keep"], "--with"), [])

    def test_other_flag_values_not_taken(self):
        self.assertEqual(climb.multi(["done", "x", "--note", "a b", "--with", "f"], "--with"), ["f"])


if __name__ == "__main__":
    unittest.main()
