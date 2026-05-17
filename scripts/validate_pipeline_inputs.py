import sys
import csv
import json
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
CONFIG_PATH = BASE_DIR / "config" / "pipeline_validation_config.json"
INPUT_DIR = BASE_DIR / "data" / "input"
SAMPLE_DIR = BASE_DIR / "data" / "sample"
REPORTS_DIR = BASE_DIR / "reports"


def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def get_input_files(config):
    allowed_extensions = set(config["allowed_file_extensions"])

    input_files = [
        file_path
        for file_path in INPUT_DIR.iterdir()
        if file_path.is_file() and file_path.suffix.lower() in allowed_extensions
    ]

    if input_files:
        return input_files, "production_input"

    sample_files = [
        file_path
        for file_path in SAMPLE_DIR.iterdir()
        if file_path.is_file() and file_path.suffix.lower() in allowed_extensions
    ]

    return sample_files, "sample_input"


def read_headers(file_path):
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return reader.fieldnames or []


def validate_file(file_path, config):
    required_columns = config["required_columns"]
    non_empty_columns = config["non_empty_columns"]

    result = {
        "file_name": file_path.name,
        "status": "PASS",
        "row_count": 0,
        "missing_columns": "",
        "empty_required_values": 0,
        "notes": "File passed validation checks."
    }

    headers = read_headers(file_path)
    missing_columns = [column for column in required_columns if column not in headers]

    if missing_columns:
        result["status"] = "FAIL"
        result["missing_columns"] = "; ".join(missing_columns)
        result["notes"] = "Missing required columns."
        return result

    empty_required_values = 0
    row_count = 0

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row_count += 1

            for column in non_empty_columns:
                value = row.get(column, "")
                if value is None or str(value).strip() == "":
                    empty_required_values += 1

    result["row_count"] = row_count
    result["empty_required_values"] = empty_required_values

    if row_count == 0:
        result["status"] = "FAIL"
        result["notes"] = "File contains headers but no data rows."
    elif empty_required_values > 0:
        result["status"] = "WARNING"
        result["notes"] = "One or more required fields contain empty values."

    return result


def write_report(results, source_mode):
    REPORTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = REPORTS_DIR / f"pipeline_validation_report_{timestamp}.csv"

    fieldnames = [
        "source_mode",
        "file_name",
        "status",
        "row_count",
        "missing_columns",
        "empty_required_values",
        "notes"
    ]

    with open(report_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for result in results:
            result_with_source = {"source_mode": source_mode}
            result_with_source.update(result)
            writer.writerow(result_with_source)

    return report_path


def print_summary(results, source_mode, report_path):
    failures = [result for result in results if result["status"] == "FAIL"]
    warnings = [result for result in results if result["status"] == "WARNING"]
    passes = [result for result in results if result["status"] == "PASS"]

    print("Pipeline input validation complete.")
    print(f"Source mode: {source_mode}")
    print(f"Files checked: {len(results)}")
    print(f"Passed: {len(passes)}")
    print(f"Warnings: {len(warnings)}")
    print(f"Failures: {len(failures)}")
    print(f"Report: {report_path}")

    if failures:
        print("Final result: BLOCK PIPELINE RUN")
    elif warnings:
        print("Final result: REVIEW BEFORE PIPELINE RUN")
    else:
        print("Final result: SAFE TO RUN PIPELINE")


def main():
    config = load_config()
    input_files, source_mode = get_input_files(config)

    if not input_files:
        print("No CSV files found in data/input or data/sample.")
        print("Add at least one CSV file before running validation.")
        return 1

    results = [validate_file(file_path, config) for file_path in input_files]
    report_path = write_report(results, source_mode)
    print_summary(results, source_mode, report_path)

    failures = [result for result in results if result["status"] == "FAIL"]
    warnings = [result for result in results if result["status"] == "WARNING"]

    if failures:
        return 1

    if warnings:
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
