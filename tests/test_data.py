from stationwatch.data import split_data


def test_split_sizes():
    (
        x_train,
        x_val,
        x_test,
        y_train,
        y_val,
        y_test,
        data_id,
    ) = split_data(7)

    assert len(x_train) == 3600
    assert len(x_val) == 1200
    assert len(x_test) == 1200


def test_fingerprint_reproducible():
    first = split_data(7)[-1]
    second = split_data(7)[-1]

    assert first == second


def test_fingerprint_changes_with_seed():
    first = split_data(7)[-1]
    second = split_data(8)[-1]

    assert first != second
