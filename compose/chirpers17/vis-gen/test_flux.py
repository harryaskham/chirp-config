from unittest import TestCase

import numpy as np
from flux import ENTER, LEAVE, REPLIES, control, grid, lane


def mock():
    events = {}
    tracks = {}
    for name, notes in REPLIES.items():
        track = {"score": "", "auto": {"choke": {"points": [["0b", 1], ["400b", 1]]}}}
        ev = []
        for offset, key in notes:
            onset = round((312 + offset / 4 + 0.0185) * 3600 / 148 * 800)
            ev.append([onset, onset + 2900, key, 120])
            track["score"] += "R/1b " + (
                "F3/.15b^load=.95>.12^pull=7>0 "
                if name == "solenoid"
                else "F2/.15b^pm=.3^lift=.41>0 "
            )
        events[name] = ev
        tracks[name] = track
    return events, tracks


class Restart(TestCase):
    def test_chokes(self):
        def beat(x):
            return f"{(ENTER + x) * 148 / 3600}b"

        x = lane(
            [["0b", 1], [beat(3.2), 1], [beat(3.4), 0], [beat(3.7), 0], [beat(3.9), 1]]
        )
        self.assertAlmostEqual(x[3], 0.5)
        self.assertAlmostEqual(x.sum(), LEAVE - ENTER - 0.5)

    def test_relay(self):
        az = control(*mock())
        self.assertEqual(az.shape, (LEAVE - ENTER, 3, 4))
        self.assertTrue(np.isfinite(az).all())
        for i, name in enumerate(REPLIES):
            attack = np.flatnonzero(np.diff(az[:, i, 1], prepend=0) > 0.4) + ENTER
            np.testing.assert_array_equal(
                attack,
                [[7590, 7620, 7748], [7602, 7620, 7748, 7752], [7687, 7699, 7717]][i],
                err_msg=name,
            )
        self.assertFalse(az[: 7589 - ENTER].any())
        self.assertLess(az[7748 - ENTER, 2, 1], 0.03)
        ev, tr = mock()
        ev["fork"][1][2] = 54
        with self.assertRaisesRegex(ValueError, "wrong contact"):
            control(ev, tr)

    def test_closed_seam(self):
        vertices, tri = grid(104, 192)
        self.assertEqual(vertices.shape, (105 * 192, 2))
        self.assertEqual(tri.size, 104 * 192 * 6)
        self.assertLess(tri.max(), len(vertices))
        self.assertEqual(tri[191, 1], 0)
        self.assertEqual(tri[-1, 5], 104 * 192)
