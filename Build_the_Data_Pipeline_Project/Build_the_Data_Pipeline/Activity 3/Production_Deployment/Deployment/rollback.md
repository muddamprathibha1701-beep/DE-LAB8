# Rollback procedure

1. Stop scheduled triggers or disable the pipeline job.
2. Preserve failed-run logs and output for investigation.
3. Restore the previously approved code artifact and configuration revision.
4. Re-run validation in the test environment.
5. Resume production only after owner approval and a successful health check.
