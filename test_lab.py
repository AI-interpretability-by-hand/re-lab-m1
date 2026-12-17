from contextlib import redirect_stdout
from io import StringIO
import unittest
from lab import M1


class ChapterM1(unittest.TestCase):
    def test_experiment(self):
        with redirect_stdout(StringIO()) as result:
            M1()
        self.assertEqual(result.getvalue().splitlines(), [
            '0 0 0 0',
            '0 1 -1 0',
            '1 0 -1 -1',
            '1 1 -1 -1',
        ])


if __name__ == "__main__":
    unittest.main()
