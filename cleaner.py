%%writefile cleaner.py

import csv
import json
import logging
import re


class DataCleaner:

    REQUIRED_COLUMNS = {"customer_id", "name", "email", "age"}

    def __init__(self, input_file, output_file, log_file):
        self.input_file = input_file
        self.output_file = output_file
        self.log_file = log_file

        logging.basicConfig(
            filename=self.log_file,
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            force=True
        )

    def validate_record(self, row):

        for field in self.REQUIRED_COLUMNS:
            value = row.get(field)

            if value is None or not str(value).strip():
                return False

        try:
            int(row["customer_id"])
            int(row["age"])
        except (ValueError, TypeError):
            return False

        if not re.match(
            r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
            row["email"]
        ):
            return False

        return True

    def clean_file(self):

        valid_records = []

        try:
            with open(self.input_file, "r", newline="") as file:

                reader = csv.DictReader(file)

                if not reader.fieldnames:
                    logging.error("CSV file is empty or has no headers.")
                    return valid_records

                missing = self.REQUIRED_COLUMNS - set(reader.fieldnames)

                if missing:
                    logging.error(
                        "Missing required columns: %s",
                        ", ".join(sorted(missing))
                    )
                    return valid_records

                for row_number, row in enumerate(reader, start=2):

                    try:
                        if self.validate_record(row):
                            valid_records.append({
                                "customer_id": int(row["customer_id"]),
                                "name": row["name"].strip(),
                                "email": row["email"].strip(),
                                "age": int(row["age"])
                            })
                        else:
                            logging.warning(
                                "Invalid record at row %s: %s",
                                row_number, row
                            )

                    except Exception:
                        logging.exception(
                            "Error processing row %s", row_number
                        )

        except FileNotFoundError:
            logging.error("Input CSV file not found.")

        except PermissionError:
            logging.error("Permission denied while reading input file.")

        except Exception:
            logging.exception("Unexpected processing error.")

        return valid_records

    def save_json(self, records):

        try:
            with open(self.output_file, "w") as file:
                json.dump(records, file, indent=4)

            logging.info("JSON output saved successfully.")
            print("Cleaned JSON file saved successfully!")

        except (OSError, TypeError, ValueError):
            logging.exception("Failed to save JSON output.")
            print("Error: Unable to save JSON output.")
