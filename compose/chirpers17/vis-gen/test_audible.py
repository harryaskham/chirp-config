import io
import wave
from unittest import TestCase

import numpy as np
from inspect_cut import audible


class QuietPassage(TestCase):
    def test_gap(self):
        stream = io.BytesIO()
        with wave.open(stream, "wb") as w:
            w.setparams((2, 2, 48000, 0, "NONE", ""))
            data = np.zeros((96000, 2), dtype="<i2")
            data[48000:50400] = 1300
            w.writeframes(data.tobytes())
        stream.seek(0)
        with wave.open(stream, "rb") as w:
            section = {"start": 0, "end": 96000}
            self.assertEqual(audible(w, section, 48000), 48000)
            self.assertEqual(audible(w, section, 24000), 43200)
            self.assertEqual(audible(w, section, 57600), 48000)
            self.assertEqual(audible(w, {"start": 0, "end": 48000}, 24000), 24000)
            self.assertEqual(audible(w, {"start": 50400, "end": 96000}, 57600), 57600)
