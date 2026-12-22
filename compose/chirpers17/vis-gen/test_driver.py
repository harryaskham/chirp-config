import argparse
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from print import driver, fresh, open_context


class Context(unittest.TestCase):
    def test_protect_links(self):
        with tempfile.TemporaryDirectory() as d:
            fresh(Path(d))  # A directory of stills has multiple links by design.
            source = Path(d) / "a.mp4"
            link = Path(d) / "b.mp4"
            fresh(source)
            link.symlink_to(source)
            with self.assertRaises(ValueError):
                fresh(link)
            link.unlink()
            source.write_bytes(b"1234")
            link.hardlink_to(source)
            with self.assertRaises(ValueError):
                fresh(source)
            with self.assertRaises(ValueError):
                fresh(link)

    def test_cpu(self):
        p = argparse.ArgumentParser()
        p.add_argument("--guard")
        driver(p)
        with (
            patch.dict(os.environ),
            patch("print.gl.create_standalone_context") as create,
        ):
            with self.assertRaises(ValueError):
                open_context(p.parse_args(["--software", "--guard", "hw"]))
            create.assert_not_called()
            ctx = create.return_value
            ctx.info = {"GL_RENDERER": "hardware"}
            with self.assertRaises(RuntimeError):
                open_context(p.parse_args(["--software"]))
            ctx.info = {"GL_RENDERER": "llvmpipe (LLVM)"}
            self.assertEqual(open_context(p.parse_args(["--software"])), (ctx, 0))
            create.assert_called_with(backend="egl")
            self.assertEqual(os.environ["LIBGL_ALWAYS_SOFTWARE"], "1")

    def test_gpu(self):
        opts = argparse.Namespace(device=3, guard="hw", software=False)
        with (
            patch("print.room", side_effect=[4.8, 5.2]),
            patch("print.gl.create_standalone_context") as create,
        ):
            with self.assertRaises(RuntimeError):
                open_context(opts)
            create.assert_not_called()
            self.assertEqual(open_context(opts), (create.return_value, 5.2))
            create.assert_called_once_with(backend="egl", device_index=3)
