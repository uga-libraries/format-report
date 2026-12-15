import os
import unittest
from update_standardization import in_standard


class MyTestCase(unittest.TestCase):

    def setUp(self):
        """Variable used in all tests"""
        self.standardize_formats_csv = os.path.join(os.getcwd(), "standardize_formats.csv")

    def test_found_case_match(self):
        """Test for a format that matches a format in the CSV, including having the same letter cases"""
        # Runs the function being tested.
        match_status = in_standard('JPEG EXIF', self.standardize_formats_csv)

        # Tests that the function returns the correct value.
        self.assertEqual('Found', match_status, "Problem with found_case_match")

    def test_found_case_not_match(self):
        """Test for a format that matched a format in the CSV, but has different letter cases"""
        # Runs the function being tested.
        match_status = in_standard('jpeg', self.standardize_formats_csv)

        # Tests that the function returns the correct value.
        self.assertEqual('Found', match_status, "Problem with found_case_not_match")

    def test_missing(self):
        """Test for a format that does not match a format in the CSV"""
        # Runs the function being tested.
        match_status = in_standard('New AV 1', self.standardize_formats_csv)

        # Tests that the function returns the correct value.
        self.assertEqual('Missing', match_status, "Problem with missing")

    def test_missing_error(self):
        """Test for a format name that starts with ERROR: cannot read, which is automatically assigned Missing"""
        # Runs the function being tested.
        match_status = in_standard('ERROR: cannot read file', self.standardize_formats_csv)

        # Tests that the function returns the correct value.
        self.assertEqual('Missing', match_status, "Problem with missing_error")


if __name__ == '__main__':
    unittest.main()
