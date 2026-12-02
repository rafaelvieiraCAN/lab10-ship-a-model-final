import hashlib

import numpy as np
from sklearn.model_selection import train_test_split

from bike_data import FEATURES, TARGET, make_station_hours


def fingerprint(array):
    array = np.ascontiguousarray(array)

    digest = hashlib.sha256()

    digest.update(str(array.shape).encode())
    digest.update(array.tobytes())

    return digest.hexdigest()[:16]


def load_data():
    return make_station_hours()


def split_data(seed):
    df = load_data()

    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_temp, y_train, y_temp = train_test_split(
        X,
        y,
        test_size=0.40,
        stratify=y,
        random_state=seed,
    )

    X_val, X_test, y_val, y_test = train_test_split(
        X_temp,
        y_temp,
        test_size=0.50,
        stratify=y_temp,
        random_state=seed,
    )

    data_id = fingerprint(X_train.to_numpy())

    return (
        X_train,
        X_val,
        X_test,
        y_train,
        y_val,
        y_test,
        data_id,
    )
