import unittest
from update_standardization import format_check


class MyTestCase(unittest.TestCase):

    def test_blank_row(self):
        """Test for when the format archive_reports include a blank row at the end of the CSV (skipped)"""
        # Runs the function being tested.
        formats_checked = format_check('reports_blank_row', 'standardize_formats.csv')

        # Tests that the formats_checked dictionary contains the correct information.
        expected = {'DPX': 'Found',
                    'JPEG File Interchange Format': 'Found',
                    'Microsoft Word Binary File Format': 'Found',
                    'New AV 1': 'Missing',
                    'QuickTime': 'Missing',
                    'cue': 'Found'}
        self.assertEqual(expected, formats_checked, "Problem with blank_row")

    def test_not_a_report(self):
        """Test for a format_reports folder that includes files which are not format archive_reports (skipped)"""
        # Runs the function being tested.
        formats_checked = format_check('reports_not_a_report', 'standardize_formats.csv')

        # Tests that the formats_checked dictionary contains the correct information.
        expected = {'DPX': 'Found',
                    'JPEG File Interchange Format': 'Found',
                    'Microsoft Word Binary File Format': 'Found',
                    'New AV 1': 'Missing',
                    'QuickTime': 'Missing',
                    'cue': 'Found'}
        self.assertEqual(expected, formats_checked, "Problem with not_a_report")

    def test_one_report(self):
        """Test for a format_reports folder that only contains one format report"""
        # Runs the function being tested.
        formats_checked = format_check('reports_one', 'standardize_formats.csv')

        # Tests that the formats_checked dictionary contains the correct information.
        expected = {'JPEG File Interchange Format': 'Found',
                    'Microsoft Word Binary File Format': 'Found',
                    'New AV 1': 'Missing'}
        self.assertEqual(expected, formats_checked, "Problem with one_report")

    def test_three_reports(self):
        """Test for a format_reports folder that contains three format archive_reports"""
        # Runs the function being tested.
        formats_checked = format_check('reports_three', 'standardize_formats.csv')

        # Tests that the formats_checked dictionary contains the correct information.
        expected = {'DPX': 'Found',
                    'JPEG File Interchange Format': 'Found',
                    'Microsoft Word Binary File Format': 'Found',
                    'New AV 1': 'Missing',
                    'QuickTime': 'Missing',
                    'Tagged Image File Format': 'Found',
                    'TIFF': 'Found',
                    'cue': 'Found'}
        self.assertEqual(expected, formats_checked, "Problem with three_reports")


if __name__ == '__main__':
    unittest.main()
