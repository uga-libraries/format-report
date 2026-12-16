import unittest
from merge_format_reports import check_arguments


class MyTestCase(unittest.TestCase):

    def test_correct(self):
        """Test for when all required arguments are present and valid paths"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py', 'reports_one', 'NARA_PreservationActionPlan_FileFormats_test.csv',
                    'standardize_formats.csv']
        report_folder, nara_csv, standardize_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual('reports_one', report_folder, "Problem with correct, report path")
        self.assertEqual('NARA_PreservationActionPlan_FileFormats_test.csv', nara_csv, "Problem with correct, nara path")
        self.assertEqual('standardize_formats.csv', standardize_csv, "Problem with correct, standardize path")
        self.assertEqual([], errors_list, "Problem with correct, errors list")

    def test_name_error(self):
        """Test for when all required arguments are present but csvs are the wrong name (order switched)"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py', 'reports_one', 'standardize_formats.csv',
                    'NARA_PreservationActionPlan_FileFormats_test.csv']
        report_folder, nara_csv, standardize_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual('reports_one', report_folder, "Problem with name_error, report path")
        self.assertEqual(None, nara_csv, "Problem with name_error, nara path")
        self.assertEqual(None, standardize_csv, "Problem with name_error, standardize path")
        self.assertEqual(["NARA CSV 'standardize_formats.csv' is not the path to NARA_PreservationActionPlan",
                          "Standardize CSV 'NARA_PreservationActionPlan_FileFormats_test.csv' is not the path to standardize_format.csv"],
                         errors_list, "Problem with name_error, errors list")

    def test_path_error(self):
        """Test for when all required arguments are present but are not valid paths"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py', 'reports_error', 'nara_error.csv', 'standardize_error.csv']
        report_folder, nara_csv, standardize_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual(None, report_folder, "Problem with path_error, report path")
        self.assertEqual(None, nara_csv, "Problem with path_error, nara path")
        self.assertEqual(None, standardize_csv, "Problem with path_error, standardize path")
        self.assertEqual(["Report folder 'reports_error' does not exist", "NARA CSV 'nara_error.csv' does not exist",
                          "Standardize CSV 'standardize_error.csv' does not exist"],
                         errors_list, "Problem with path_error, errors list")

    def test_too_few(self):
        """Test for fewer than the expected three arguments are provided"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py', 'reports']
        report_folder, nara_csv, standardize_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual(None, report_folder, "Problem with too_few, report path")
        self.assertEqual(None, nara_csv, "Problem with too_few, nara path")
        self.assertEqual(None, standardize_csv, "Problem with too_few, standardize path")
        self.assertEqual(['Not the expected number of arguments, report_folder and nara_csv and standardize_csv'],
                         errors_list, "Problem with too_few, errors list")

    def test_too_many(self):
        """Test for more than the expected three arguments are provided"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py', 'reports', 'nara', 'standardize', 'extra1', 'extra2']
        report_folder, nara_csv, standardize_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual(None, report_folder, "Problem with too_many, report path")
        self.assertEqual(None, nara_csv, "Problem with too_many, nara path")
        self.assertEqual(None, standardize_csv, "Problem with too_many, standardize path")
        self.assertEqual(['Not the expected number of arguments, report_folder and nara_csv and standardize_csv'],
                         errors_list, "Problem with too_many, errors list")



if __name__ == '__main__':
    unittest.main()
