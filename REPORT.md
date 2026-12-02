# StationWatch Hand-Over Report

Version shipped: v0002

Application startup command:

```powershell
$env:MODEL_ROOT="registry"
$env:MODEL_VERSION="v0002"

python -m stationwatch.serve
```

## Model Selection

The project evaluated a most-frequent baseline, three Logistic Regression models and three Random Forest models.

The baseline produced an F1 score of 0.000 because it always predicted the majority class and failed to identify stations that would run empty.

Model selection was based on F1 score because the dataset is imbalanced and predicting every station as "not empty" produces misleading accuracy while missing all positive events.

The highest validation F1 score was produced by Logistic Regression with C = 10.0:

```text
F1 = 0.676
```

The Logistic Regression models with C = 1.0 and C = 10.0 should be considered effectively tied because their results differ by only a very small amount.

## Results

Selected model:

```text
Logistic Regression
C = 10.0
```

Validation metrics:

```text
Accuracy  = 0.848
Precision = 0.731
Recall    = 0.629
F1        = 0.676
```

Baseline:

```text
F1 = 0.000
```

This comparison demonstrates why accuracy alone would be misleading for this problem.

## Reproducibility and Traceability

The project records:

- configuration parameters
- validation metrics
- Git commit identifiers
- dataset fingerprints
- model hashes
- model metadata

Experiment tracking is stored in:

```text
runs/runs.jsonl
```

Versioned models are stored in:

```text
registry/
```

Each version contains:

```text
model.joblib
metadata.json
MODEL_CARD.md
```

Model integrity is checked using SHA256 hashes before loading.

## Limitations

The model was trained exclusively on synthetic bike-share data.

It has not been evaluated on:

- real bike-share systems
- different cities
- unusual weather events
- operational policy changes

Predictions should therefore be treated as experimental and should not be used directly for operational decision-making without further validation.