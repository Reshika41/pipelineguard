
import json
import os
from typing import Dict, Any, List

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "sample_runs.json")
LOGS_DIR = os.path.join(BASE_DIR, "data", "sample_logs")


def get_pipeline_status(pipeline_name: str) -> Dict[str, Any]:
    """Return recent synthetic runs for a pipeline."""
    try:
        with open(DATA_PATH, "r") as f:
            runs: List[Dict[str, Any]] = json.load(f)
    except FileNotFoundError:
        return {"error": "sample_runs.json not found"}

    filtered = [r for r in runs if r.get("pipeline") == pipeline_name]
    return {"pipeline": pipeline_name, "runs": filtered[-5:]}


def get_pipeline_logs(run_id: str) -> Dict[str, Any]:
    """Return synthetic logs for a given run id."""
    log_path = os.path.join(LOGS_DIR, f"{run_id}.log")
    if not os.path.exists(log_path):
        return {"error": f"log file not found for run_id={run_id}"}
    with open(log_path, "r") as f:
        content = f.read()
    return {"run_id": run_id, "log": content}
