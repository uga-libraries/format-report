import os
import unittest
from update_standardization import check_arguments


class MyTestCase(unittest.TestCase):

    def setUp(self):
        """Variables for valid arguments used in multiple tests"""
        self.report = os.path.join(os.getcwd(), "reports_new_formats")
        self.standard = os.path.join(os.getcwd(), "standardize_formats.csv")

    def test_correct(self):
        """Test for when both required arguments are present and valid."""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ["update_standardization.py", self.report, self.standard]
        report_folder, standardize_formats, error_list = check_arguments(arg_list)

        # Tests that each of the returned values is correct.
        self.assertEqual(self.report, report_folder, "Problem with correct, report_folder")
        self.assertEqual(self.standard, standardize_formats, "Problem with correct, standardize_formats")
        self.assertEqual([], error_list, "Problem with correct, error_list")

    def test_too_few(self):
        """Test for when both the required arguments are not present."""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ["update_standardization.py"]
        report_folder, standardize_formats, error_list = check_arguments(arg_list)

        # Tests that each of the returned values is correct.
        self.assertEqual(None, report_folder, "Problem with too_few, report_folder")
        self.assertEqual(None, standardize_formats, "Problem with too_few, standardize_formats")
        self.assertEqual(["Not the expected number of arguments, report_folder and standard_csv"],
                         error_list, "Problem with too_few, error_list")

    def test_too_many(self):
        """Test for when more than the required arguments are present."""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ["update_standardization.py", self.report, self.standard, "extra"]
        report_folder, standardize_formats, error_list = check_arguments(arg_list)

        # Tests that each of the returned values is correct.
        self.assertEqual(None, report_folder, "Problem with too_many, report_folder")
        self.assertEqual(None, standardize_formats, "Problem with too_many, standardize_formats")
        self.assertEqual(["Not the expected number of arguments, report_folder and standard_csv"],
                         error_list, "Problem with too_many, error_list")

    def test_name_error(self):
        """Test for when the required arguments are present but the second is to to standard_formats.csv."""
        # Makes the variable used for function input and runs the function being tested.
        standardize = os.path.join(os.getcwd(), "standardize_error.csv")
        arg_list = ["update_standardization.py", self.report, standardize]
        report_folder, standardize_formats, error_list = check_arguments(arg_list)

        # Tests that each of the returned values is correct.
        self.assertEqual(self.report, report_folder, "Problem with name_error, report_folder")
        self.assertEqual(None, standardize_formats, "Problem with name_error, standardize_formats")
        self.assertEqual([f"Standardize format '{standardize}' is not the path to standardize_format.csv"],
                         error_list, "Problem with name_error, error_list")

    def test_path_error(self):
        """Test for when the required arguments are present but not valid path."""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ["update_standardization.py", "report_error", "csv_error"]
        report_folder, standardize_formats, error_list = check_arguments(arg_list)

        # Tests that each of the returned values is correct.
        self.assertEqual(None, report_folder, "Problem with path_error, report_folder")
        self.assertEqual(None, standardize_formats, "Problem with path_error, standardize_formats")
        self.assertEqual(["Report folder 'report_error' does not exist", "Standardize format 'csv_error' does not exist"],
                         error_list, "Problem with path_error, error_list")


if __name__ == '__main__':
    unittest.main()
