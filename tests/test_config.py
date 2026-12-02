import pytest

from stationwatch.config import Config


def test_valid_config():
    cfg = Config().validate()

    assert cfg.model == "logreg"


def test_invalid_model():
    with pytest.raises(ValueError):
        Config(model="svm").validate()


def test_invalid_c():
    with pytest.raises(ValueError):
        Config(c=-1).validate()


@pytest.mark.parametrize(
    "threshold",
    [-1, 0, 1, 2],
)
def test_invalid_threshold(threshold):
    with pytest.raises(ValueError):
        Config(
            warning_threshold=threshold
        ).validate()