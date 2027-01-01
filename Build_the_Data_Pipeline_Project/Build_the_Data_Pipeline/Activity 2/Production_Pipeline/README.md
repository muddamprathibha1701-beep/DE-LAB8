# Production Pipeline

Run:
```bash
python "Activity 2/Production_Pipeline/src/run_pipeline.py" --env test
python "Activity 2/Production_Pipeline/src/run_pipeline.py" --env production
```
Run unit tests from the repository root:
```bash
python -m unittest discover -s tests -v
```
The pipeline writes cleaned records, rejected records, a JSON run summary, and an execution log. The production profile fails the run if rejected records are found; this is an intentionally conservative release gate for this sample.
