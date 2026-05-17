# Pipeline Validation Checklist

Use this checklist before running a recurring reporting pipeline.

## Input Checks

1. Confirm input files are present.
2. Confirm files use the expected CSV format.
3. Confirm required columns exist.
4. Confirm required fields are not empty.
5. Confirm the validation report was generated.
6. Review warning or failure rows before continuing.

## Output Checks

1. Confirm the pipeline generated expected output files.
2. Confirm output row counts are reasonable.
3. Confirm summary tables are not empty.
4. Confirm unusual changes are reviewed.
5. Record any issue in the change log.

## Security Rules

Do not store raw confidential datasets, credentials, personal records, API keys, or private reports in this repository.
