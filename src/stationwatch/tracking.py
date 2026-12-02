import json
import subprocess
import time
import uuid
from pathlib import Path


def git_commit():
    try:
        return (
            subprocess.check_output(
                ["git", "rev-parse", "--short", "HEAD"],
                text=True,
            )
            .strip()
        )
    except Exception:
        return "unknown"


class RunLog:
    def __init__(self, folder="runs"):
        self.path = Path(folder) / "runs.jsonl"
        self.path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

    def record(
        self,
        params,
        metrics,
        data_id,
    ):
        entry = {
            "run_id": uuid.uuid4().hex[:8],
            "time": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "git_commit": git_commit(),
            "data_id": data_id,
            "params": params,
            "metrics": metrics,
        }

        with self.path.open(
            "a",
            encoding="utf-8",
        ) as file:
            file.write(
                json.dumps(entry) + "\n"
            )

        return entry