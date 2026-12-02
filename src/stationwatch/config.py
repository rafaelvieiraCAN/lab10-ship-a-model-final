from dataclasses import asdict, dataclass


VALID_MODELS = ("logreg", "forest")


@dataclass(frozen=True)
class Config:
    seed: int = 7
    model: str = "logreg"
    c: float = 1.0
    n_estimators: int = 100
    warning_threshold: float = 0.50
    runs_dir: str = "runs"
    registry_dir: str = "registry"

    def validate(self):
        if self.model not in VALID_MODELS:
            raise ValueError(
                f"model must be one of {VALID_MODELS}, got {self.model}"
            )

        if self.c <= 0:
            raise ValueError(
                f"c must be positive, got {self.c}"
            )

        if self.n_estimators <= 0:
            raise ValueError(
                f"n_estimators must be positive, got {self.n_estimators}"
            )

        if not 0 < self.warning_threshold < 1:
            raise ValueError(
                "warning_threshold must be between 0 and 1"
            )

        return self

    def as_dict(self):
        return asdict(self)