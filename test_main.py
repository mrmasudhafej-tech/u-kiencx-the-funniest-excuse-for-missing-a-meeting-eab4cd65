import unittest

from main import EXCUSE, validate


class ExcuseTests(unittest.TestCase):
    def test_word_limit(self):
        self.assertLessEqual(len(EXCUSE.split()), 20)

    def test_character_gate(self):
        self.assertGreaterEqual(len(EXCUSE), 1)
        self.assertLessEqual(len(EXCUSE), 150)

    def test_one_sentence(self):
        self.assertEqual(EXCUSE.count("."), 1)
        self.assertTrue(EXCUSE.endswith("."))

    def test_validate_returns_same_text(self):
        self.assertEqual(validate(EXCUSE), EXCUSE)

    def test_deterministic(self):
        self.assertEqual(EXCUSE, EXCUSE.encode("utf-8").decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
