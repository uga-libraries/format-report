 # ARCHive Format Analysis Workflow
 
## Overview and Purpose

The Head of Digital Stewardship analyzes the formats in ARCHive every three years 
to monitor for preservation risks based on format.
The data is summarized across all our holdings and, starting in 2023, for each department.
The [NARA Digital Preservation Plan spreadsheet](https://github.com/usnationalarchives/digital-preservation) 
is used to assign risks to our formats.

## Data Gathering

Data is exported from ARCHive on or around November 1, at a time that no new content is being ingested into the system.

1. Create a folder in DCWG Teams [ARCHive > Format Analysis] named with the year for all documentation. 
   With the analysis year folder, make a folder named archive_reports_YYYY-MM-DD for the data.


2. From the Reports page in the ARCHive interface, download the File Formats report for every group, 
   except for Emory and Test AIP Group, and save them to the archive_reports folder. 
   It can take a long time to download, with DLG requiring multiple days (reports are background job and should not time out).
   Delete the format identification in Russell that is a path error ("ERROR: cannot read..."). The file also has an accurate identification.
   Delete the format identification in DLG-MAGIL and Hargrett "after the length byte...", which is not a meaningful identification.


3. From the Reports page in the ARCHive interface, download the Usage report and save it to the archive_reports folder.
   - For the Start Date, click "Set to ARCHive start date"
   - For the End Date, use the date the file format reports were downloaded


4. From [NARA's GitHub](https://github.com/usnationalarchives/digital-preservation), 
   download the CSV version of the most recent Digital_Preservation_Plan_Spreadsheet 
   and save it to the folder for this year's Format Analysis (but not in archive_reports). 


5. Download a copy of all the data to your local machine to run the scripts for the next steps.


6. Make a new branch in the format-report repo for changes made while generating the reports.
   This can include adding information for new formats and AIP ID structures, 
   fixing things that new data variations break, and updating the procedure documentation.

## Format Standardization

In this step, find new formats since the last analysis and add them to the standardization spreadsheet.

Each format in ARCHive is assigned a format type and format name to better reveal trends.
Format type is based on MIME type and format name is based on PRONOM, with local rules to make them more useful.

1. Run the update_standardization.py script to generate a report (new_formats.txt) of formats that do not have standardization rules. 
   The script has one argument, report_folder, which is the path to archive_reports on your local machine.
   It will automatically skip any other files in that folder, like the NARA CSV or usage report.


2. Copy the contents of new_formats.txt to the Format_Name column of standardize_formats.csv in this repo.


3. Use the [guidelines for standardizing formats](standardize_formats_guidelines.md) to assign a type and name to each format 
   and record that in the appropriate columns of standardize_formats.csv.


4. Run the script again, repeating steps 1-3, until no new_formats.txt is made.
   Not clear why, but sometimes it doesn't get them all the first time.


5. Open standardize_formats.csv in a spreadsheet program
   * Check for standardized format names assigned to multiple types.
     * Copy the two columns to another sheet.
     * Remove duplicates across both columns.
     * Highlight duplicates remaining in format names.
     * A few are purposefully in multiple types (e.g., can be audio or visual)
   * Sort alphabetically by standardized format name and scan for more to combine. 
   * Sort alphabetically by Format_Name and save.


5. Move new_formats.txt to the Format Analysis folder in Teams for this year, as a record of new formats. 

## Combine Department Data

In this step, combine format data from all the ARCHive groups into one spreadsheet,
and add collections, standardized format type and name, and NARA preservation information.

1. Run the merge_format_reports.py script to generate two spreadsheets with combined format data. 
   The script has three arguments, report_folder, which is the path to archive_reports, 
   nara_csv, which is the path to NARA's Digital Preservation Plan Spreadsheet,
   and standardize_csv, which is the path to standardize_formats.csv in the scrit repo. Script outputs:
   - archive_formats_by_aip_YYYYMM.csv has collection information
   - archive_formats_by_group_YYYYMM.csv has file counts and size in GB
   - Both reports have format information and NARA preservation information.


2. The script will print a warning if there are new AIP ID patterns that prevented calculating the collection id.
   Review the archive_formats_by_aip report for any with "UNABLE TO CALCULATE" in the collection column.
   Update the function collection_from_aip() to include the new patterns or expand existing ones to match,
   and add an example of each to the function's unit tests.
   Use ARCHive application to determine what the collection id is.


3. Review and update the NARA matches in Excel, following the [Match Guidelines](archive_nara_match_guidelines.md).


4. Run the fix_excel.py script to fix the version numbers and blank rows from opening the CSVs in Excel.


5. Save a copy of both versions of both spreadsheets to the Format Analysis folder in Teams for this year,
   in a folder named archive_reports_merged. 
   The CSV is the authoritative version, because version numbers are correct. Do not open it in Excel. 
   The Excel version is for additional manual analysis, but note that the version number may be incorrect.

## Create ARCHive Reports

In this step, make summaries of the merged format reports, and use those summaries to create a narrative report.

1. Run the archive_reports.py script to generate four Excel spreadsheets with different types of summaries. 
   The script has one argument, report_folder, which is the path to archive_reports. Script outputs:
   - ARCHive-Formats-Analysis_Frequency.xlsx
   - ARCHive-Formats-Analysis_Group-Overlap.xlsx
   - ARCHive-Formats-Analysis_Ranges.xlsx
   - ARCHive-Formats-Analysis_Risk.xlsx


2. Verify the contents of the report look reasonable. 
   All sheets should have data, images and video should be the most common formats, 
   departments with born-digital will have more formats and more at higher risk, etc. 


3. Reformat each sheet in each report to make them easier to read.
   In future years, consider changing what is bold and what has cell outlines as well.
   - Expand columns to show all the data.
   - Left justify all columns.
   - Freeze the top row (column headers) if there are more rows than can be viewed on a normal computer monitor.


4. Save the four spreadsheets in the Format Analysis folder in Teams for this year, in a folder named "ARCHive Format Report".


5. Using a previous year's narrative report as a template, make the narrative report for this year: [detailed instructions](archive_narrative_report_instructions.md). 
   Save it in the ARCHive Format Report folder.
 
## Create Department Reports

In this step, make format risk summaries of the merged format reports for each department (ARCHive group).

1. Run the department_reports.py script to generate one Excel spreadsheet per department. 
   The script has two arguments, current_formats_csv, which is the path to the by_aip merged report from this year,
   and previous_formats_csv, which is the path to the by_aip merged report from a previous year.


2. Save the spreadsheets to a folder named "Department Format Reports" in the Teams folder for this year's Format Analysis.


3. Make a narrative report for each department using the [Department Narrative Report Instructions](department_narrative_report_instructions.md).
