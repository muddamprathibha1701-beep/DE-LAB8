import argparse
from pathlib import Path
from pipeline import run_pipeline

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run data pipeline in test or production mode")
    parser.add_argument("--env", choices=["test", "production"], required=True)
    args = parser.parse_args()
    project_root = Path(__file__).resolve().parents[3]
    result = run_pipeline(project_root, args.env)
    print(result)
