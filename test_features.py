import unittest
import numpy as np
from src.har.features import extract_features


class FeatureTests(unittest.TestCase):
    def test_feature_vector_has_expected_length(self):
        x = np.ones((128, 6), dtype=float)
        self.assertEqual(extract_features(x).shape, (52,))

    def test_non_finite_values_are_rejected(self):
        x = np.ones((10, 6))
        x[0, 0] = np.nan
        with self.assertRaises(ValueError):
            extract_features(x)

    def test_wrong_channel_count_is_rejected(self):
        with self.assertRaises(ValueError):
            extract_features(np.ones((10, 5)))


if __name__ == "__main__":
    unittest.main()
