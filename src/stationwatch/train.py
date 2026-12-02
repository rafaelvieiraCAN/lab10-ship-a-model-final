from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
)

from stationwatch.config import Config
from stationwatch.data import split_data


def calculate_metrics(y_true, y_pred):
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred),
        "recall": recall_score(y_true, y_pred),
        "f1": f1_score(y_true, y_pred),
    }


def build_model(config: Config):
    if config.model == "logreg":
        return LogisticRegression(
            C=config.c,
            max_iter=2000,
            random_state=config.seed,
        )

    if config.model == "forest":
        return RandomForestClassifier(
            n_estimators=config.n_estimators,
            random_state=config.seed,
        )

    raise ValueError(f"Unknown model: {config.model}")


def train_model(config: Config):
    (
        x_train,
        x_val,
        x_test,
        y_train,
        y_val,
        y_test,
        data_id,
    ) = split_data(config.seed)

    model = build_model(config)

    model.fit(x_train, y_train)

    predictions = model.predict(x_val)

    metrics = calculate_metrics(y_val, predictions)

    return model, metrics, data_id


def run_baseline(seed=7):
    (
        x_train,
        x_val,
        x_test,
        y_train,
        y_val,
        y_test,
        data_id,
    ) = split_data(seed)

    baseline = DummyClassifier(
        strategy="most_frequent"
    )

    baseline.fit(x_train, y_train)

    predictions = baseline.predict(x_val)

    metrics = calculate_metrics(
        y_val,
        predictions,
    )

    return metrics