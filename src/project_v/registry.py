"""Capabilities of the fixed-parameter classification trainers."""

from importlib import import_module


PAIRED_ARMS = ("vertical_transfer", "vertical_hpo")
VERTICAL_ARMS = ("vertical_plaintext", *PAIRED_ARMS)

TRAINERS = {
    "logistic": ("project_v.trainers.sklearn", ("central", "label_holder_local", "party_local", *VERTICAL_ARMS)),
}


def validate_arms(family, arms):
    if not isinstance(family, str) or family not in TRAINERS:
        raise ValueError(f"Unsupported trainer family: {family}")
    for arm in arms:
        if arm not in TRAINERS[family][1]:
            raise ValueError(f"Unsupported {family} trainer arm: {arm}")


def adapter_for(family):
    return import_module(TRAINERS[family][0])
