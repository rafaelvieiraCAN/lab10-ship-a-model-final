from pathlib import Path

import pandas as pd

from stationwatch.config import Config
from stationwatch.tracking import RunLog
from stationwatch.train import (
    run_baseline,
    train_model,
)


def main():
    log = RunLog()

    results = []

    baseline_metrics = run_baseline()

    results.append(
        {
            "model": "baseline",
            **baseline_metrics,
        }
    )

    experiments = [
        Config(model="logreg", c=0.1),
        Config(model="logreg", c=1.0),
        Config(model="logreg", c=10.0),
        Config(model="forest", n_estimators=50),
        Config(model="forest", n_estimators=100),
        Config(model="forest", n_estimators=200),
    ]

    for cfg in experiments:
        cfg = cfg.validate()

        model, metrics, data_id = train_model(cfg)

        log.record(
            cfg.as_dict(),
            metrics,
            data_id,
        )

        row = {
            "model": cfg.model,
            "seed": cfg.seed,
            "f1": metrics["f1"],
            "accuracy": metrics["accuracy"],
            "precision": metrics["precision"],
            "recall": metrics["recall"],
        }

        if cfg.model == "logreg":
            row["setting"] = cfg.c
        else:
            row["setting"] = cfg.n_estimators

        results.append(row)

    Path("reports").mkdir(
        exist_ok=True
    )

    pd.DataFrame(results).to_csv(
        "reports/results.csv",
        index=False,
    )

    print(
        "Saved reports/results.csv"
    )


if __name__ == "__main__":
    main()