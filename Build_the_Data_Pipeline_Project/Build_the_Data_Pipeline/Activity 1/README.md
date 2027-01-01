# Activity 1 – Test and Production Environments

This activity defines isolated test and production profiles. The same code is used in both; only the configuration changes.

## Environment separation
- Test: small fixture dataset, writes only to the test output folder, strict validation, safe for repeated runs.
- Production: configured input/output paths, structured logs, validation before publishing, and no destructive overwrite of the source.

## Promotion process
1. Develop changes and run unit tests.
2. Run the pipeline with `--env test`.
3. Review test logs, row counts, and validation results.
4. Review the configuration diff and obtain approval.
5. Deploy the same code artifact to the production runtime.
6. Set production paths and secrets through environment variables/secret manager.
7. Run a controlled production execution and verify output and logs.
8. Roll back to the previous artifact/configuration if checks fail.

## Screenshots
Capture actual terminal output or environment configuration screens. No screenshot evidence is fabricated in this repository.
