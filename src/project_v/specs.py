from dataclasses import dataclass


@dataclass(frozen=True)
class DatasetSpec:
    id: str
    version: str
    filename: str
    sha256: str
    id_column: str
    target: str
    features: tuple[str, ...]
    classes: tuple[str, ...]


@dataclass(frozen=True)
class SplitSpec:
    strategy: str
    selection_fraction: float
    test_fraction: float
    inner_folds: int


@dataclass(frozen=True)
class PartitionSpec:
    parties: int = 1
    strategy: str = "identity"


@dataclass(frozen=True)
class TrainerSpec:
    family: str
    arm: str
    C: float
    max_iter: int


@dataclass(frozen=True)
class ExperimentProfile:
    dataset: DatasetSpec
    split: SplitSpec
    trainer: TrainerSpec
    repeats: tuple[int, ...]


@dataclass(frozen=True)
class RunSpec:
    dataset: DatasetSpec
    split: SplitSpec
    trainer: TrainerSpec
    repeat: int
    partition: PartitionSpec = PartitionSpec()
