import unittest
import numpy as np
from src.har.features import sliding_windows


class WindowTests(unittest.TestCase):
    def test_half_overlap(self):
        x = np.arange(300 * 6).reshape(300, 6)
        windows = list(sliding_windows(x, window_size=128, overlap=0.5))
        self.assertEqual([start for start, _ in windows], [0, 64, 128])
        self.assertTrue(all(w.shape == (128, 6) for _, w in windows))

    def test_short_input_has_no_complete_window(self):
        self.assertEqual(list(sliding_windows(np.ones((50, 6)), 128, 0.5)), [])

    def test_invalid_overlap(self):
        with self.assertRaises(ValueError):
            list(sliding_windows(np.ones((200, 6)), 128, 1.0))


if __name__ == "__main__":
    unittest.main()
