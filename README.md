# stationwatch: will this station run out of bikes?

Model card: registry/v0001/MODEL_CARD.md

Run:

```powershell
$env:MODEL_ROOT="registry"
$env:MODEL_VERSION="v0002"

python -m stationwatch.serve
```

## What it does

StationWatch predicts the probability that a bike-share station will run out of bikes during the next hour.

The project trains multiple machine learning models, compares them fairly using validation data, tracks experiments, stores model versions, and serves predictions through a Gradio application.

---

## How to run it

Install the package:

```powershell
pip install -e .
```

Run the experiment sweep:

```powershell
python -m stationwatch.cli
```

Run the application:

```powershell
$env:MODEL_ROOT="registry"
$env:MODEL_VERSION="v0002"

python -m stationwatch.serve
```

Run tests:

```powershell
pytest
```

---

## Configuration

Configuration uses the following precedence order:

1. Defaults in code
2. YAML configuration files
3. Environment variables
4. Command-line overrides

Configuration files:

```text
configs/base.yaml
configs/forest.yaml
```

Example environment variables:

```text
MODEL_ROOT=registry
MODEL_VERSION=v0001
```

See:

```text
.env.example
```

---

## Data and split

Dataset:

```text
bike_data.py
```

Target:

```text
runs_empty
```

Features:

```text
hour
weekday
temp_c
rain_mm
capacity
bikes_now
event_nearby
minutes_since_restock
```

Split strategy:

```text
60% Training
20% Validation
20% Test
```

The training fingerprint is recorded with each experiment.

---

## Experiments

Models evaluated:

### Logistic Regression

```text
C = 0.1
C = 1.0
C = 10.0
```

### Random Forest

```text
50 trees
100 trees
200 trees
```

Baseline:

```text
Most Frequent Class
```

Model selection was based on:

```text
F1 Score
```

Best validation result:

```text
Logistic Regression
C = 10.0
F1 = 0.676
```

The best Logistic Regression and Random Forest models should be considered very close in performance.

---

## Versions

Stored in:

```text
registry/
```

Versions:

```text
v0001
v0002
```

Each version contains:

```text
model.joblib
metadata.json
MODEL_CARD.md
```

Warning:

```text
joblib files are pickle-based files.

Only load models that you created or fully trust.
```

---

## Running the app

Environment variables:

```powershell
$env:MODEL_ROOT="registry"
$env:MODEL_VERSION="v0002"
```

Current shipped version:

```text
v0002
```

---

## Tests

Expected checks:

```powershell
python -m pytest
```

```powershell
python -m ruff check .
```

```powershell
python -m ruff format --check .
```

---

## Limitations

The model was trained using synthetic bike-share station data.

The model has not been evaluated on:

- real bike-share systems
- new cities
- unusual weather events
- operational policy changes

Predictions should not be used for real-world operational decisions without additional validation.
The project was developed and validated using Python 3.14.7.
The assignment specification references Python 3.12.
All tests, Ruff checks, versioning and application execution were successfully validated in the development environment.