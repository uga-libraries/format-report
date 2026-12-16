import unittest
from merge_format_reports import check_arguments


class MyTestCase(unittest.TestCase):

    def test_correct(self):
        """Test for when both required arguments are present and valid paths"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py', 'reports_one', 'NARA_PreservationActionPlan_FileFormats_test.csv']
        report_folder, nara_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual('reports_one', report_folder, "Problem with correct, report path")
        self.assertEqual('NARA_PreservationActionPlan_FileFormats_test.csv', nara_csv, "Problem with correct, nara path")
        self.assertEqual([], errors_list, "Problem with correct, errors list")

    def test_missing(self):
        """Test for when neither required argument is present"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py']
        report_folder, nara_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual(None, report_folder, "Problem with missing, report path")
        self.assertEqual(None, nara_csv, "Problem with missing, nara path")
        self.assertEqual(['Required argument report_folder is missing', 'Required argument nara_csv is missing'], 
                         errors_list, "Problem with missing, errors list")

    def test_path_error(self):
        """Test for when both required arguments are present but are not valid paths"""
        # Makes the variable used for function input and runs the function being tested.
        arg_list = ['merge_format_reports.py', 'reports_error', 'nara_error.csv']
        report_folder, nara_csv, errors_list = check_arguments(arg_list)

        # Tests each returned value.
        self.assertEqual('reports_error', report_folder, "Problem with path_error, report path")
        self.assertEqual('nara_error.csv', nara_csv, "Problem with path_error, nara path")
        self.assertEqual(["Report folder 'reports_error' does not exist", "NARA CSV 'nara_error.csv' does not exist"], 
                         errors_list, "Problem with path_error, errors list")


if __name__ == '__main__':
    unittest.main()
