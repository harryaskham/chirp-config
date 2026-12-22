from unittest import TestCase

import numpy as np
from phalanx import expose
from silverprint import PATHS, mineral, telegram


class Silverprint(TestCase):
    def test_flexion(self):
        for bar in [0.0, 36.0, 53.0, 62.0, 66.5, 76.0, 108.0, 125.0, 127.99]:
            state = np.ones(20)
            state[0] = bar
            shafts = []
            thin = expose(state, shafts)
            v = np.asarray(shafts)
            self.assertEqual(v.shape, (21, 7))
            self.assertEqual(len(thin), len(expose(state)) - 4 * len(v))
            self.assertEqual(len(PATHS), len(v))
            diff = v[:, 4:] - v[:, :3]
            self.assertTrue((np.linalg.norm(diff[:, [0, 2]], axis=1) > 0.1).all())
            for start in [2, 6, 10, 14, 18]:
                group = slice(start, start + 4)
                np.testing.assert_allclose(v[group][:-1, 4:], v[group][1:, :3])
                np.testing.assert_allclose(PATHS[group][:-1, 1], PATHS[group][1:, 0])

    def test_cortex(self):
        atlas = mineral(112, 40)
        np.testing.assert_array_equal(atlas, mineral(112, 40))
        self.assertEqual(atlas.shape, (40, 40, 112, 2))
        self.assertEqual(atlas.dtype, np.uint8)
        self.assertFalse(atlas[:, :, [0, -1], :].any())
        self.assertGreater(atlas[:, 25:32, 49:58, 0].max(), 180)
        self.assertGreater(atlas[17:23, 17:23, 49:58, 1].max(), 128)

    def test_spark(self):
        events = {
            "wiretap": [(8000, 11200, 60, 127)],
            "contact": [(48000, 49000, 67, 120)],
        }
        field = telegram(events, 110)
        self.assertEqual(field.shape, (110, 128))
        self.assertEqual(field.dtype, np.float32)
        self.assertFalse(field[:10].any())
        self.assertEqual(field[:39, 0].argmax(), 10)
        self.assertEqual(field[:39, -1].argmax(), 25)
        self.assertEqual(field[60:, 0].argmax(), 19)
        self.assertEqual(field[60:, -1].argmax(), 0)
        self.assertFalse(field[91:].any())
