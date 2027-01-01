# Configuration

YAML values define environment name, source/output/log/reject paths, and accepted age/score ranges. Environment variables can override paths:
- `PIPELINE_INPUT_PATH`
- `PIPELINE_OUTPUT_PATH`
- `PIPELINE_LOG_PATH`

Do not commit passwords, tokens, or private keys. Store secrets in a managed secret store in a real deployment.
