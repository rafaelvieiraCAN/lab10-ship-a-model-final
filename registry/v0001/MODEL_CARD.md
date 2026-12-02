
# Model Card

## Intended use

Predict whether a bike-share station
will run empty during the next hour.

Not intended for real-world safety,
financial or emergency decisions.

---

## Model

Version: v0001

Model type: logreg

Created: 2026-12-02T11:23:19.264463

---

## Data

Dataset:
Lakeshore Bike Share synthetic station-hour records.

Training data fingerprint:
862b8888f0c93086

Split:
60% train
20% validation
20% test

---

## Results

Accuracy:
0.848

Precision:
0.731

Recall:
0.629

F1:
0.676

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
