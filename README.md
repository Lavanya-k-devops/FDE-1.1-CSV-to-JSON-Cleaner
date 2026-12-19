
# FDE Level 1 – Topic 1.1
## CSV-to-JSON Data Cleaner

### Project Objective
Build a Python application that reads customer records from CSV,
validates the data, rejects invalid records, and saves valid records as JSON.

### Technologies
- Python
- CSV module
- JSON module
- Logging module
- Regular Expressions
- Object-Oriented Programming

### Features
1. CSV file reading.
2. Customer data validation.
3. Missing value detection.
4. Email format validation.
5. Data type validation.
6. Exception handling.
7. Error logging.
8. JSON file generation.

### Project Structure

csv-json-cleaner/
    input/
    output/
    logs/
    cleaner.py
    README.md

### Main Test Results
Total records: 5
Valid records: 3
Invalid records: 2

### Bad Input Test Results
- missing_values.csv: PASSED
- invalid_types.csv: PASSED
- missing_columns.csv: PASSED

### Execution
The application successfully processes valid and invalid CSV inputs
without crashing and generates JSON output for valid records.
