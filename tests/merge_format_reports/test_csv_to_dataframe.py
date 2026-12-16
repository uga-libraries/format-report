import os
import unittest
from merge_format_reports import csv_to_dataframe


class MyTestCase(unittest.TestCase):

    def test_by_aip(self):
        """Test for reading the archive_formats_by_aip spreadsheet"""
        # Runs the function being tested and converts the resulting dataframe into a list, including the column names.
        df = csv_to_dataframe(os.path.join('csv_to_dataframe', 'archive_formats_by_aip.csv'))
        result = [df.columns.to_list()] + df.values.tolist()

        # Tests that the resulting dataframe contains the correct information.
        expected = [['Group', 'Collection', 'AIP', 'Format_Type', 'Format_Standardized_Name', 'Format_Identification',
                     'Format_Name', 'Format_Version', 'Registry_Name', 'Registry_Key', 'Format_Note'],
                    ['dlg', 'dlg_vsbg', 'dlg_vsbg_jaj001', 'image', 'DNG', 'Digital Negative|NO VALUE|fmt/436',
                     'Digital Negative', 'NO VALUE', 'https://www.nationalarchives.gov.uk/PRONOM', 'fmt/436',
                     'NO VALUE'],
                    ['dlg', 'dlg_vsbg', 'dlg_vsbg_jaj002', 'image', 'DNG', 'Digital Negative|NO VALUE|fmt/436',
                     'Digital Negative', 'NO VALUE', 'https://www.nationalarchives.gov.uk/PRONOM', 'fmt/436',
                     'NO VALUE'],
                    ['hargrett', 'harg-ms3786', 'harg-ms3786er0006', 'structured_text', 'HTML', 'HTML|1.0|fmt/102',
                     'HTML', '1.0', 'https://www.nationalarchives.gov.uk/PRONOM', 'fmt/102', 'NO VALUE']]
        self.assertEqual(expected, result, "Problem with by_aip")

    def test_by_group(self):
        """Test for reading the archive_formats_by_group spreadsheet"""
        # Runs the function being tested and converts the resulting dataframe into a list, including the column names.
        df = csv_to_dataframe(os.path.join('csv_to_dataframe', 'archive_formats_by_group.csv'))
        result = [df.columns.to_list()] + df.values.tolist()

        # Tests that the result dataframe contains the correct information.
        expected = [['Group', 'File_IDs', 'Size_GB', 'Format_Type', 'Format_Standardized_Name',
                     'Format_Identification', 'Format_Name', 'Format_Version', 'Registry_Name', 'Registry_Key',
                     'Format_Note'],
                    ['dlg', '300', '20', 'image', 'DNG', 'Digital Negative|NO VALUE|fmt/436', 'Digital Negative',
                     'NO VALUE', 'https://www.nationalarchives.gov.uk/PRONOM', 'fmt/436', 'NO VALUE'],
                    ['hargrett', '90', '0.04', 'structured_text', 'HTML', 'HTML|1.0|fmt/102', 'HTML', '1.0',
                     'https://www.nationalarchives.gov.uk/PRONOM', 'fmt/102', 'NO VALUE']]
        self.assertEqual(expected, result, "Problem with by_group")

    def test_nara(self):
        """Test for reading the NARA risk spreadsheet (NARA_PreservationActionPlan_FileFormats.csv)
        Result for testing is the number of rows in the dataframe and the column names are correct.
        Not testing the exact values since there is a lot of data."""
        # Runs the function being tested.
        df = csv_to_dataframe("NARA_PreservationActionPlan_FileFormats_test.csv")

        # Tests that the number of rows in the dataframe is correct.
        result_rows = len(df.index)
        self.assertEqual(63, result_rows, "Problem with nara, row count")

        # Tests that the columns in the dataframe, which were renamed by the function, are correct.
        result_columns = df.columns.to_list()
        expected_columns = ["NARA_Format_Name", "NARA_File_Extensions", "NARA_PRONOM_URL", "NARA_Risk_Level",
                            "NARA_Preservation_Action", "NARA_Proposed_Preservation_Plan",
                            "NARA_Description_and_Justification",
                            "NARA_Preferred_Processing_and_Transformation_Tools"]
        self.assertEqual(expected_columns, result_columns, "Problem with nara, column names")

    def test_encoding_error(self):
        """Test for reading a spreadsheet with an encoding error"""
        # Runs the function being tested and converts the resulting dataframe into a list, including the column names.
        # NOTE: the function prints an error message to the terminal if it is working correctly.
        df = csv_to_dataframe(os.path.join('csv_to_dataframe', 'archive_formats_encoding_error.csv'))
        result = [df.columns.to_list()] + df.values.tolist()

        # Tests that the result dataframe contains the correct information.
        expected = [['Group', 'File_IDs', 'Size_GB', 'Format_Type', 'Format_Standardized_Name',
                     'Format_Identification', 'Format_Name', 'Format_Version', 'Registry_Name', 'Registry_Key',
                     'Format_Note'],
                    ['dlg', '300', '20', 'image', 'DNG', 'Digital Negative|NO VALUE|fmt/436', 'Digital Negative',
                     'NO VALUE', 'https://www.nationalarchives.gov.uk/PRONOM', 'fmt/436', 'NO VALUE'],
                    ['hargrett', '90', '0.04', 'structured_text', 'HTML', 'HTML|1.0|fmt/102', 'HTML', '1.0',
                     'https://www.nationalarchives.gov.uk/PRONOM', 'fmt/102', 'NO VALUE']]
        self.assertEqual(expected, result, "Problem with encoding_error")


if __name__ == "__main__":
    unittest.main()
