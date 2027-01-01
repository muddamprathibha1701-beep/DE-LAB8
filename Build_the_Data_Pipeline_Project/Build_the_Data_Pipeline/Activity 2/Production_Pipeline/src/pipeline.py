from __future__ import annotations
import json
import logging
import os
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
import yaml

REQUIRED = ["record_id", "name", "age", "score", "department", "email"]

def load_config(project_root: Path, environment: str) -> dict:
    config_file = project_root / "Activity 1" / "Environments" / "Test_to_Production" / "Configuration" / f"{environment}.yaml"
    with config_file.open(encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    for key, env_key in {
        "input_path": "PIPELINE_INPUT_PATH",
        "output_path": "PIPELINE_OUTPUT_PATH",
        "log_path": "PIPELINE_LOG_PATH",
    }.items():
        if os.getenv(env_key):
            cfg[key] = os.environ[env_key]
    return cfg

def configure_logger(log_path: Path) -> logging.Logger:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("data_pipeline")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    logger.addHandler(logging.StreamHandler())
    return logger

def transform(raw: pd.DataFrame, cfg: dict) -> tuple[pd.DataFrame, pd.DataFrame]:
    missing = sorted(set(REQUIRED) - set(raw.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df = raw[REQUIRED].copy()
    df["record_id"] = pd.to_numeric(df["record_id"], errors="coerce")
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    for col in ["name", "department", "email"]:
        df[col] = df[col].astype("string").str.strip()
    df["name"] = df["name"].str.title()
    df["department"] = df["department"].str.lower().replace({
        "data science": "Data Science",
        "computer science": "Computer Science",
        "information technology": "Information Technology",
        "it": "Information Technology",
    })
    df["email"] = df["email"].str.lower()
    df["age"] = df["age"].where(df["age"].between(cfg["min_age"], cfg["max_age"]))
    df["score"] = df["score"].where(df["score"].between(cfg["min_score"], cfg["max_score"]))
    email_ok = df["email"].str.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", na=False)
    df.loc[~email_ok, "email"] = pd.NA

    # Invalid identifiers and missing mandatory text are rejected, not guessed.
    reject_mask = df["record_id"].isna() | df["name"].isna() | df["name"].eq("") | df["department"].isna() | df["department"].eq("")
    rejected = df.loc[reject_mask].copy()
    accepted = df.loc[~reject_mask].copy()
    accepted["record_id"] = accepted["record_id"].astype("int64")
    accepted = accepted.drop_duplicates(subset=["record_id"], keep="first")

    # Median imputation for numeric values, computed only from accepted rows.
    for col in ["age", "score"]:
        median = accepted[col].median()
        if pd.isna(median):
            raise ValueError(f"Cannot impute {col}: no valid values available")
        accepted[col] = accepted[col].fillna(median)

    # Email is optional in this demonstration; invalid email remains null and is counted.
    return accepted.reset_index(drop=True), rejected.reset_index(drop=True)

def validate(clean: pd.DataFrame, cfg: dict) -> None:
    missing = sorted(set(REQUIRED) - set(clean.columns))
    if missing:
        raise ValueError(f"Output schema missing columns: {missing}")
    if clean["record_id"].isna().any() or clean["record_id"].duplicated().any():
        raise ValueError("record_id must be present and unique")
    if not clean["age"].between(cfg["min_age"], cfg["max_age"]).all():
        raise ValueError("Age range validation failed")
    if not clean["score"].between(cfg["min_score"], cfg["max_score"]).all():
        raise ValueError("Score range validation failed")
    if clean[["name", "department"]].isna().any().any():
        raise ValueError("Mandatory text validation failed")

def run_pipeline(project_root: Path, environment: str) -> dict:
    cfg = load_config(project_root, environment)
    input_path = project_root / cfg["input_path"]
    output_path = project_root / cfg["output_path"]
    reject_path = project_root / cfg["reject_path"]
    log_path = project_root / cfg["log_path"]
    logger = configure_logger(log_path)
    logger.info("Starting pipeline environment=%s", environment)

    raw = pd.read_csv(input_path)
    cleaned, rejected = transform(raw, cfg)
    validate(cleaned, cfg)
    if cfg.get("fail_on_rejected") and len(rejected):
        raise ValueError(f"Production gate failed: {len(rejected)} rejected records")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    reject_path.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output_path, index=False)
    rejected.to_csv(reject_path, index=False)
    summary = {
        "environment": environment,
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "input_rows": int(len(raw)),
        "output_rows": int(len(cleaned)),
        "rejected_rows": int(len(rejected)),
        "duplicate_ids_removed": int(len(raw) - len(rejected) - len(cleaned)),
        "output_path": str(output_path),
        "validation": "passed",
    }
    summary_path = output_path.with_name("run_summary.json")
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    logger.info("Completed: %s", summary)
    return summary
