# Runbook Template

## Purpose

This runbook documents how to validate CSV inputs before running a recurring reporting workflow.

## Standard Procedure

1. Place CSV input files in data/input.
2. Run python scripts\validate_pipeline_inputs.py.
3. Open the generated validation report.
4. Continue only if the result is safe or reviewed.
5. Record failures, warnings, or fixes in the change log.

## Failure Handling

If validation fails:

1. Review the missing column or empty value warning.
2. Correct the source file or request a corrected file.
3. Run validation again.
4. Do not run the reporting pipeline until blocking failures are resolved.

## Warning Handling

If validation returns warnings:

1. Review the warning rows.
2. Confirm whether missing values are acceptable.
3. Record the review decision.
4. Continue only after manual review.

## Maintenance

Update config/pipeline_validation_config.json when required input columns change.
