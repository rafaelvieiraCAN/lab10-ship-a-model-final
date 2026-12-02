from pathlib import Path

import json


def create_model_card(
    version,
    registry_root="registry",
):
    folder = (
        Path(registry_root)
        / version
    )

    metadata_path = (
        folder / "metadata.json"
    )

    with open(
        metadata_path,
        encoding="utf-8",
    ) as file:
        metadata = json.load(file)

    config = metadata["config"]

    metrics = metadata["metrics"]

    card = f"""
# Model Card

## Intended use

Predict whether a bike-share station
will run empty during the next hour.

Not intended for real-world safety,
financial or emergency decisions.

---

## Model

Version: {metadata["version"]}

Model type: {config["model"]}

Created: {metadata["created"]}

---

## Data

Dataset:
Lakeshore Bike Share synthetic station-hour records.

Training data fingerprint:
{metadata["data_id"]}

Split:
60% train
20% validation
20% test

---

## Results

Accuracy:
{metrics["accuracy"]:.3f}

Precision:
{metrics["precision"]:.3f}

Recall:
{metrics["recall"]:.3f}

F1:
{metrics["f1"]:.3f}

Baseline F1:
0.000

The final model was selected
using validation metrics.

The test set should be evaluated
only once after model selection.

---

## Limits

The model has only seen
synthetic station-hour data.

The model has not seen:

- real bike-share systems
- new cities
- unusual weather events
- operational changes

Predictions may not generalize
outside the training conditions.
"""

    card_path = (
        folder / "MODEL_CARD.md"
    )

    card_path.write_text(
        card,
        encoding="utf-8",
    )

    return card_path