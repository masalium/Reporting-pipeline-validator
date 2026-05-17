# Reporting Pipeline Validator

A lightweight Python tool for validating recurring CSV reporting inputs before running an analysis or reporting pipeline.

The project is designed as a practical operations support layer for data workflows. It checks whether input files have the expected structure, identifies missing required values, generates a validation report, and returns exit codes that can be used to decide whether the next pipeline step should run.

## Why this project exists

Recurring reporting pipelines often depend on CSV files that change over time. Column names may change, required fields may be empty, or files may be incomplete. If those issues are not caught early, the reporting script can produce unreliable outputs.

This tool adds a preflight validation step before the main reporting pipeline runs.

The goal is simple:

1. Validate the input files.
2. Generate a clear report.
3. Stop unsafe pipeline runs.
4. Make recurring reporting workflows easier to maintain.

## Features

- Validates required CSV columns.
- Checks required fields for missing values.
- Uses a JSON config file for validation rules.
- Generates timestamped validation reports.
- Returns exit codes for pipeline gating.
- Includes sample files for pass, warning, and failure cases.
- Includes operational documentation templates.

## Project structure

```text
scripts/
  validate_pipeline_inputs.py

config/
  pipeline_validation_config.json

data/
  input/
    .gitkeep
  sample/
    sample_valid_input.csv
    sample_missing_column.csv
    sample_warning_input.csv

docs/
  pipeline-validation-checklist.md
  runbook-template.md
  change-log-template.csv

README.md
.gitignore
run-validation.bat
```

## Requirements

- Python 3.10 or newer
- No external Python packages required

The validator uses only the Python standard library.

## How to run

From the project root:

```powershell
python scripts\validate_pipeline_inputs.py
```

Or on Windows, double click:

```text
run-validation.bat
```

## How it works

The script checks the `data/input` folder first.

If CSV files exist there, it validates those files.

If `data/input` is empty, it uses the sample files in `data/sample`.

This makes the project easy to test without adding private or production data.

## Validation config

Validation rules are stored in:

```text
config/pipeline_validation_config.json
```

Example:

```json
{
  "required_columns": [
    "Date",
    "Region",
    "Department",
    "Event Category",
    "Event Type"
  ],
  "non_empty_columns": [
    "Date",
    "Region",
    "Department",
    "Event Category",
    "Event Type"
  ],
  "allowed_file_extensions": [".csv"]
}
```

To adapt the tool for another reporting workflow, update the required columns in this config file.

## Exit codes

The script returns exit codes so it can be used as a pipeline gate.

| Exit code | Meaning |
|---|---|
| 0 | Validation passed. Safe to run the next pipeline step. |
| 1 | Validation failed. Block the pipeline run. |
| 2 | Validation produced warnings. Review before continuing. |

## Example pipeline gate

```powershell
python scripts\validate_pipeline_inputs.py

if ($LASTEXITCODE -eq 0) {
    Write-Host "Validation passed. Safe to run reporting pipeline."
}
elseif ($LASTEXITCODE -eq 2) {
    Write-Host "Validation warning. Review the report before continuing."
}
else {
    Write-Host "Validation failed. Pipeline blocked."
}
```

## Sample files

The repository includes three sample CSV files:

```text
sample_valid_input.csv
sample_missing_column.csv
sample_warning_input.csv
```

These files demonstrate the three main validation outcomes:

| File | Expected result |
|---|---|
| `sample_valid_input.csv` | Pass |
| `sample_missing_column.csv` | Failure |
| `sample_warning_input.csv` | Warning |

Because the sample folder includes one failure case, the default demo run should end with:

```text
Final result: BLOCK PIPELINE RUN
```

That is expected behavior.

## Generated reports

Validation reports are written to:

```text
reports/
```

The reports folder is ignored by Git because generated files should not be committed.

Each report includes:

- Source mode
- File name
- Validation status
- Row count
- Missing columns
- Empty required values
- Notes

## Operational documentation

The `docs` folder includes templates for operational use:

```text
pipeline-validation-checklist.md
runbook-template.md
change-log-template.csv
```

These files support repeatable validation, troubleshooting, review, and maintenance.

## Safety rules

This public repository is designed to contain only generic code, sample data, and documentation templates.

Do not commit:

- Real input datasets
- Generated reports
- Private operational records
- Access files
- Environment files
- Internal notes

The `.gitignore` file is configured to keep local input files and generated reports out of the repository.

## Use cases

This tool is useful for:

- Recurring CSV reporting workflows
- Data quality checks before analysis
- Lightweight production support workflows
- Application support and operations documentation
- Small reporting pipelines that need repeatable validation before execution

## Status

This is a small, practical validation tool. It is intentionally simple, readable, and easy to adapt.
