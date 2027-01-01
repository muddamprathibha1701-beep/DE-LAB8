# Build the Data Pipeline

A production-oriented CSV pipeline with separate **test** and **production** environments, configuration-driven execution, data-quality validation, structured logs, automated tests, and deployment instructions.

## Activities
- **Activity 1 – Environments:** separate test/production configuration and promotion procedure.
- **Activity 2 – Production Pipeline:** reusable ingestion, transformation, validation, and output code.
- **Activity 3 – Production Deployment:** deployment package, runbook, configuration, and log locations.

## Quick start
```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python Activity\ 2/Production_Pipeline/src/run_pipeline.py --env test
```
On Windows PowerShell, quote paths containing spaces as shown in the command. To run the production profile locally:
```bash
python "Activity 2/Production_Pipeline/src/run_pipeline.py" --env production
```
The production profile is a local demonstration profile; an actual production deployment requires an approved runtime, secrets, access controls, monitoring, and operational sign-off.

## Expected data flow
Raw CSV → schema checks → normalization → validation → clean CSV + run summary + logs.

## Important
Do not treat a successful local production-profile run as deployment to a live production platform. Follow Activity 3 deployment instructions and capture real environment screenshots.
