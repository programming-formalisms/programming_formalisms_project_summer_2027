"""Tests of 'src/main.py'."""

import unittest

from src.main import main, read_data


class TestMain(unittest.TestCase):

    """Tests of 'src/main.py'."""

    def test_read_data(self):
        """Reading the data gives a table with six columns."""
        self.assertEqual(len(read_data().columns), 6)

    def test_main(self):
        """Running the script gives no error."""
        main()
