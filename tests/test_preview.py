import unittest

from video_combiner.preview import resize_box


class ResizeBoxTest(unittest.TestCase):
    def test_bottom_right_corner_shrinks_to_a_pip_keeping_the_shape(self):
        self.assertEqual(resize_box((0, 0, 1920, 1080), (1, 1), (480, 100), True), (0, 0, 480, 270))

    def test_top_left_corner_keeps_the_bottom_right_in_place(self):
        self.assertEqual(resize_box((100, 100, 400, 200), (0, 0), (300, 250), False), (300, 250, 200, 50))

    def test_never_smaller_than_the_minimum(self):
        x, y, w, h = resize_box((0, 0, 1600, 900), (1, 1), (1, 1), True)
        self.assertGreaterEqual(min(w, h), 16)


if __name__ == "__main__":
    unittest.main()
