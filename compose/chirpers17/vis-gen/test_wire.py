from io import BytesIO
from unittest import TestCase

import numpy as np
from wire import FLAGS, compare, measure


class Wire(TestCase):
    def test_repeats_in_gaps_are_also_errors(self):
        a, b, c, d = [bytes([x, x, 220, 150, 128, 127]) for x in (1, 45, 65, 145)]
        spans = [(9, 2), (12, 2)]
        result = measure(BytesIO(a + b + c + d + a), 4, spans)
        np.testing.assert_array_equal(result[9], [44, 44, 0, 0])
        np.testing.assert_array_equal(result[12], [-144, -144, 0, 0])
        self.assertEqual(compare(result[9], result[12]), (0.0, 2))
        with self.assertRaisesRegex(ValueError, "repeated exposure at 11"):
            measure(BytesIO(a + b + b + c + d), 4, spans)
        with self.assertRaisesRegex(ValueError, "short decode"):
            measure(BytesIO(a + b + c + d), 4, spans)

    def test_threshold_and_length(self):
        self.assertEqual(sum(FLAGS[-1]) - FLAGS[0][0], 451)
        ref = np.array([255, -255, 12, -12, 13, 18], "i2")
        test = np.array([255, -255, -240, 244, -13, 0], "i2")
        self.assertEqual(compare(ref, test), (0.5, 5))
        with self.assertRaisesRegex(ValueError, "no significant"):
            compare(ref * 0, test)
