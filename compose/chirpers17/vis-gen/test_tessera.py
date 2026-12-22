from unittest import TestCase

import numpy as np
from tessera import BLACK, COUNT, EXIT, RETURN, START, scatter, tile


class Mirrors(TestCase):
    def test_geometry(self):
        triangles = tile().reshape(-1, 3, 4)
        self.assertEqual((COUNT, len(triangles)), (504, 20))
        self.assertEqual(set(triangles[:, :, 3].flat), {9, 10, 11, 12})
        a, b, c = triangles[:, :, :3].transpose(1, 0, 2)
        self.assertTrue(np.all(np.linalg.norm(np.cross(b - a, c - a), axis=1) > 0))
        # Three equal release groups, no phase-band clumps at the poles.
        self.assertEqual(
            np.bincount([(j % 36 + 2 * (j // 36)) % 3 for j in range(COUNT)]).tolist(),
            [168] * 3,
        )

    def test_hold_and_return(self):
        def note(k, key):
            return [k * 800, k * 800 + 6400, key, 120]

        ev = {
            "click": [note(n, 33) for n in (4976, 5003, 5016, 5029)],
            "toms": [
                note(n, key)
                for n, key in zip(
                    (5036, 5043, 5062, 5069, 5076), (54, 50, 45, 41, 37), strict=True
                )
            ],
            "kick": [note(RETURN, 42)],
        }
        s = scatter(ev, 11859)
        self.assertEqual((START, BLACK, EXIT, RETURN), (4977, 5083, 5930, 11753))
        self.assertTrue(np.all(s[:5003] == 0))
        self.assertTrue(np.all(s[5014, 1:] == 0))
        self.assertTrue(np.all(s[5037, :4] > 0))
        self.assertTrue(np.all(s[5037, 4:] == 0))
        self.assertTrue(np.all(s[BLACK:EXIT] == s[BLACK]))
        self.assertTrue(np.all(s[BLACK] > 0.9))
        self.assertTrue(np.all(s[EXIT:RETURN] == 0))
        self.assertTrue(np.all(np.diff(s[RETURN:], axis=0) <= 0))
        self.assertTrue(np.all(s[RETURN + 72 :] == 0))
        ev["toms"].pop()
        with self.assertRaises(ValueError):
            scatter(ev, 11859)
