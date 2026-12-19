# FDE Level 1 – Topic 1.1
## CSV-to-JSON Data Cleaner

### 1. Project Objective

Build a Python application that reads customer records from CSV files, validates the data, removes invalid records, and exports valid records into JSON format.

### 2. Technologies Used

- Python
- CSV Module
- JSON Module
- Logging Module
- Regular Expressions
- Object-Oriented Programming (OOP)

### 3. Key Features

1. CSV file reading using `csv.DictReader`.
2. Customer record validation.
3. Missing value detection.
4. Email format validation using Regular Expressions.
5. Data type validation.
6. Exception handling.
7. Error logging for invalid records.
8. JSON file generation.
9. Automatic creation of output and log directories.
10. Row-level error handling to prevent application crashes.

### 4. Project Structure

```text
csv-json-cleaner/
│
├── input/
│   ├── customers.csv
│   └── bad_inputs/
│       ├── missing_values.csv
│       ├── invalid_types.csv
│       └── missing_columns.csv
│
├── output/
│   ├── customers_clean.json
│   └── [Generated test JSON files]
│
├── logs/
│   └── [Generated application log files]
│
├── cleaner.py
└── README.md
```

### 5. Main Test Results

- Total input records: 5
- Valid records: 3
- Invalid records: 2
- JSON validation: PASSED
- Standalone execution: PASSED

### 6. Bad Input Test Results

| Test File | Result |
|---|---|
| missing_values.csv | PASSED |
| invalid_types.csv | PASSED |
| missing_columns.csv | PASSED |

All three test cases were processed without application crashes.

### 7. How to Execute

Run the following command from the project directory:

```bash
python cleaner.py
```

Expected output:

```text
Cleaned JSON file saved successfully!
Total valid records: 3
```

### 8. Expected Output

The application generates:

- Cleaned customer records in JSON format.
- Application logs containing validation warnings and errors.

### 9. Conclusion

Successfully developed and tested an Object-Oriented Python CSV-to-JSON data cleaning application with input validation, exception handling, logging, and automated output generation.

The application successfully handles valid records and multiple bad-input scenarios without crashing.
