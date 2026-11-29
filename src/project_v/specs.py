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
class PreparedDatasetSpec(DatasetSpec):
    preprocessing: dict


@dataclass(frozen=True)
class CsvDatasetSpec(PreparedDatasetSpec):
    csv: dict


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
class RandomPartitionSpec:
    parties: int
    label_holder: int
    unit: str
    strategy: str = "RANDOM"
    information_distribution: str = "UNCONTROLLED"


@dataclass(frozen=True)
class OptimizedPartitionSpec(RandomPartitionSpec):
    target_weights: tuple[float, ...] = ()
    semantic_groups: dict | None = None
    hybrid_weights: dict | None = None


@dataclass(frozen=True)
class TrainerSpec:
    family: str
    arm: str
    C: float | tuple[float, ...]
    max_iter: int


@dataclass(frozen=True)
class LocalTrainerSpec(TrainerSpec):
    party: int


@dataclass(frozen=True)
class CentralEstimatorSpec:
    family: str
    arm: str
    parameters: dict


@dataclass(frozen=True)
class LocalEstimatorSpec(CentralEstimatorSpec):
    party: int


@dataclass(frozen=True)
class SearchEstimatorSpec(CentralEstimatorSpec):
    candidates: tuple[dict, ...]


@dataclass(frozen=True)
class LocalSearchEstimatorSpec(SearchEstimatorSpec):
    party: int


def uses_search(trainer):
    return isinstance(trainer, SearchEstimatorSpec) or isinstance(getattr(trainer, "C", None), tuple)


def party_trainer(trainer, party, holder):
    arm = "label_holder_local" if party == holder else "party_local"
    if isinstance(trainer, SearchEstimatorSpec):
        return LocalSearchEstimatorSpec(trainer.family, arm, trainer.parameters, trainer.candidates, party)
    if isinstance(trainer, CentralEstimatorSpec):
        return LocalEstimatorSpec(trainer.family, arm, trainer.parameters, party)
    return LocalTrainerSpec(trainer.family, arm, trainer.C, trainer.max_iter, party)


@dataclass(frozen=True)
class ExperimentProfile:
    dataset: DatasetSpec
    split: SplitSpec
    trainer: TrainerSpec | CentralEstimatorSpec
    repeats: tuple[int, ...]
    additional_arms: tuple[str, ...] = ()
    partitions: tuple[RandomPartitionSpec, ...] = ()
    excluded_partitions: tuple[str, ...] = ()


@dataclass(frozen=True)
class RunSpec:
    dataset: DatasetSpec
    split: SplitSpec
    trainer: TrainerSpec | CentralEstimatorSpec
    repeat: int
    partition: PartitionSpec | RandomPartitionSpec = PartitionSpec()
