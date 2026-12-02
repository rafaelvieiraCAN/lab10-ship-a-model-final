import hashlib
import json
from datetime import datetime
from pathlib import Path

import joblib


def file_hash(path):
    digest = hashlib.sha256()

    with open(path, "rb") as file:
        digest.update(file.read())

    return digest.hexdigest()


def next_version(root="registry"):
    root = Path(root)

    root.mkdir(exist_ok=True)

    versions = sorted(
        [p.name for p in root.iterdir() if p.is_dir() and p.name.startswith("v")]
    )

    if not versions:
        return "v0001"

    latest = versions[-1]

    number = int(latest[1:])

    return f"v{number + 1:04d}"


def save_version(
    model,
    config,
    metrics,
    data_id,
    root="registry",
):
    version = next_version(root)

    folder = Path(root) / version

    folder.mkdir(
        parents=True,
        exist_ok=False,
    )

    model_path = folder / "model.joblib"

    joblib.dump(
        model,
        model_path,
    )

    metadata = {
        "version": version,
        "created": datetime.now().isoformat(),
        "config": config,
        "metrics": metrics,
        "data_id": data_id,
        "model_sha256": file_hash(model_path),
    }

    with open(
        folder / "metadata.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            metadata,
            file,
            indent=2,
        )

    return version


def load_version(
    root="registry",
    version=None,
):
    root = Path(root)

    versions = sorted(
        [p.name for p in root.iterdir() if p.is_dir() and p.name.startswith("v")]
    )

    if not versions:
        raise FileNotFoundError(
            f"No model versions found in {root}"
        )

    if version is None:
        version = versions[-1]

    folder = root / version

    if not folder.exists():
        raise FileNotFoundError(
            f"{version} not found in {root}. "
            f"Available versions: {versions}"
        )

    metadata_path = folder / "metadata.json"

    model_path = folder / "model.joblib"

    with open(
        metadata_path,
        encoding="utf-8",
    ) as file:
        metadata = json.load(file)

    expected_hash = metadata["model_sha256"]

    actual_hash = file_hash(model_path)

    if expected_hash != actual_hash:
        raise ValueError(
            "model hash mismatch"
        )

    model = joblib.load(model_path)

    return model, metadata