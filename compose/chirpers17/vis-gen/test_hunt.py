"""Check the choreography and the joint solver without opening a GPU context."""

import unittest

import numpy as np
from hunt import SHOTS, pose
from kennel import JAW, LEGS, PARTS, Cast


class Pack(unittest.TestCase):
    def test_sculpture(self):
        mesh = Cast().build()
        self.assertEqual(mesh.shape, (9844 * 3, 8))
        self.assertEqual(set(mesh[:, -1]), set(range(PARTS)))
        np.testing.assert_allclose(np.linalg.norm(mesh[:, 3:6], axis=1), 1, atol=1e-6)

    def test_camera_and_legs(self):
        cuts = [s[0] for s in SHOTS] + [140]
        self.assertEqual(cuts[0], 0)
        self.assertTrue(np.all((0 < np.diff(cuts)) & (np.diff(cuts) <= 4)))
        for bar in cuts[:-1]:
            state = np.array([bar, bar * 1.75, 1] + [0.95] * 13)
            _, camera, lens, bones, count, _, _ = pose(state)
            np.testing.assert_allclose(camera @ camera.T, np.eye(3), atol=1e-6)
            self.assertGreater(lens, 0)
            self.assertEqual(len(bones), PARTS * count)
            self.assertTrue(np.isfinite(bones).all())
            for animal in bones.reshape(count, PARTS, 4, 4):
                for j, (_, lower, ankle, paw) in enumerate(
                    animal[LEGS:].reshape(4, 4, 4, 4)
                ):
                    length = 0.579 if j < 2 else 0.623
                    np.testing.assert_allclose(
                        lower @ [0, -length, 0, 1], ankle[:, 3], atol=1e-6
                    )
                    np.testing.assert_allclose(
                        ankle @ [0, -0.34, 0, 1], paw[:, 3], atol=1e-6
                    )

    def test_call_and_answer(self):
        state = np.array([41.0, 50.0, 1.0] + [0.0] * 13)
        still = pose(state)[3]
        for channel, animal in [(6, 0), (7, 1)]:
            strike = state.copy()
            strike[channel] = 1
            active = pose(strike)[3]
            self.assertFalse(
                np.allclose(still[JAW + PARTS * animal], active[JAW + PARTS * animal])
            )
            np.testing.assert_array_equal(
                still[JAW + PARTS * (1 - animal)], active[JAW + PARTS * (1 - animal)]
            )


if __name__ == "__main__":
    unittest.main()
