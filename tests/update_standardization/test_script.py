import os
import subprocess
import unittest


class MyTestCase(unittest.TestCase):

    def tearDown(self):
        """Deletes the new_formats.txt file, if it is made by the test."""
        file_path = os.path.join("reports_new_formats", "new_formats.txt")
        if os.path.exists(file_path):
            os.remove(file_path)

    def test_argument_error(self):
        """Test for running the script without the required arguments"""
        # Runs the script without the required argument
        # and tests that the script exits.
        script_path = os.path.join("..", "..", "update_standardization.py")

        # Tests that the script exits due to the error.
        with self.assertRaises(subprocess.CalledProcessError):
            subprocess.run(f"python {script_path}", shell=True, check=True)

        # Tests if the expected message was produced. In production, this is printed to the terminal.
        # Must run the script a second time because cannot capture output within self.assertRaises.
        output = subprocess.run(f"python {script_path}", shell=True, stdout=subprocess.PIPE)
        msg_result = output.stdout.decode("utf-8")
        msg_expected = "Not the expected number of arguments, report_folder and standard_csv\r\n"
        self.assertEqual(msg_expected, msg_result, "Problem with argument_error, message")

    def test_new_formats(self):
        """Test for format archive_reports that include formats which are not in standardize_formats.csv"""
        # Runs the script.
        script_path = os.path.join("..", "..", "update_standardization.py")
        output = subprocess.run(f"python {script_path} reports_new_formats standardize_formats.csv",
                                shell=True, stdout=subprocess.PIPE)

        # Tests if the expected message was produced.
        msg_result = output.stdout.decode("utf-8")
        msg_expected = "New formats were found: check new_formats.txt in report_folder\r\n"
        self.assertEqual(msg_expected, msg_result, "Problem with new_formats, message")

        # Tests if the new_formats.txt file has the expected values.
        with open(os.path.join("reports_new_formats", "new_formats.txt"), "r") as file:
            result = file.read()
        expected = "New AV 1\nNew AV 2\nNew AV 3\nNew Text 1\n"
        self.assertEqual(expected, result, "Problem with new_formats, new_formats.txt")

    def test_no_new_formats(self):
        """Test for format archive_reports where all formats are in standardize_formats.csv"""
        # Runs the script.
        script_path = os.path.join("..", "..", "update_standardization.py")
        output = subprocess.run(f"python {script_path} reports_no_new_formats standardize_formats.csv",
                                shell=True, stdout=subprocess.PIPE)

        # Tests if the expected message was produced.
        msg_result = output.stdout.decode("utf-8")
        self.assertEqual("No new formats: standardize_formats.csv is up to date.\r\n", msg_result,
                         "Problem with no_new_formats, message")

        # Tests that the new_formats.txt file was not created.
        result = os.path.exists(os.path.join("reports_no_new_formats", "new_formats.txt"))
        self.assertEqual(False, result, "Problem with no new formats, new_formats.txt")


if __name__ == '__main__':
    unittest.main()
