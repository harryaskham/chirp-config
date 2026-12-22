from io import BytesIO
from unittest import TestCase

import numpy as np
from inspect_cut import audio_windows


class Windows(TestCase):
    def test_identical_to_whole_decode(self):
        class Bounded(BytesIO):
            def read(self, n=-1):
                if not 0 < n <= 65536:
                    raise ValueError("unbounded read")
                return super().read(n)

        pcm = np.random.default_rng(1492).integers(
            -32768, 32768, (205301, 2), dtype="<i2"
        )
        source = Bounded(pcm.tobytes())
        starts = [2400, 2400, 2401, 6100, 20500, 35000, 154201]
        for start, chunk in zip(starts, audio_windows(source, starts), strict=True):
            np.testing.assert_array_equal(chunk, pcm[start - 2400 : start + 12000])
        self.assertEqual(source.tell(), pcm.nbytes)

    def test_short_and_backwards(self):
        for positions in [[2399], [2410, 2400], [2400, 2400, 2411]]:
            with self.assertRaises(ValueError):
                list(audio_windows(BytesIO(bytes(14410 * 4)), positions))
