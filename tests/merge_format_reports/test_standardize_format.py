import unittest
from merge_format_reports import standardize_format


class MyTestCase(unittest.TestCase):

    def test_identification_error(self):
        """Test for when the format is an identification error"""
        # Runs the function being tested.
        format_standard, format_type = standardize_format('ERROR: cannot read path\\file', 'standardize_formats.csv')

        # Checks the value of format_standard is correct.
        self.assertEqual('IDENTIFICATION ERROR', format_standard, "Problem with identification_error, format_standard")

        # Checks the value of format_type is correct.
        self.assertEqual('IDENTIFICATION ERROR', format_type, "Problem with identification_error, format_type")

    def test_match_case(self):
        """Test for when the format in the CSV and matches the case exactly"""
        # Runs the function being tested.
        format_standard, format_type = standardize_format('DV', 'standardize_formats.csv')

        # Checks the value of format_standard is correct.
        self.assertEqual('Digital Video', format_standard, "Problem with match_case, format_standard")

        # Checks the value of format_type is correct.
        self.assertEqual('video', format_type, "Problem with match_case, format_type")

    def test_match_case_insensitive(self):
        """Test for when the format is in the CSV but does not match the case (still a match)"""
        # Runs the function being tested.
        format_standard, format_type = standardize_format('jpeg Exif', 'standardize_formats.csv')

        # Checks the value of format_standard is correct.
        self.assertEqual('JPEG', format_standard, "Problem with match_case_insensitive, format_standard")

        # Checks the value of format_type is correct.
        self.assertEqual('image', format_type, "Problem with match_case_insensitive, format_type")

    def test_no_match(self):
        """Test for when the format is not in the CS, which quits the script"""
        with self.assertRaises(SystemExit):
            standardize_format('new format', 'standardize_formats.csv')


if __name__ == '__main__':
    unittest.main()
