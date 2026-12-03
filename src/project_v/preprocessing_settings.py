"""Resolve and validate per-raw-feature preprocessing options."""

import math


NUMERIC_OPTIONS = {
    "numeric_imputation": ("mean", "median", "constant"),
    "numeric_fill": None,
    "scaling": ("standard", "minmax", "robust", "none"),
    "outlier_method": ("none", "iqr"),
    "outlier_iqr_factor": None,
}
CATEGORICAL_OPTIONS = {
    "categorical_imputation": ("most_frequent", "constant"),
    "categorical_fill": None,
    "encoding": ("onehot", "ordinal"),
    "onehot_min_frequency": None,
    "category_order": None,
}


def column_settings(settings, column):
    """Overlay a raw column's options; never mutate the original settings."""
    override = settings.get("columns", {}).get(column, {})
    result = {**settings, **override}
    if "outlier_iqr_factor" in override and "outlier_method" not in override:
        result["outlier_method"] = "iqr"
    method = result.get("outlier_method",
                        "iqr" if "outlier_iqr_factor" in result else "none")
    result["outlier_method"] = method
    if method == "none":
        result.pop("outlier_iqr_factor", None)
    else:
        result.setdefault("outlier_iqr_factor", 1.5)
    result["category_order"] = override.get("category_order",
                                            settings.get("categories", {}).get(column))
    return result


def _positive_factor(value, context):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{context}: expected a positive finite number")


def _validate_outlier(settings, context):
    if "outlier_method" in settings and settings["outlier_method"] not in ("none", "iqr"):
        raise ValueError(f"{context}.outlier_method: expected none or iqr")
    if "outlier_iqr_factor" in settings:
        _positive_factor(settings["outlier_iqr_factor"], f"{context}.outlier_iqr_factor")
        if settings.get("outlier_method") == "none":
            raise ValueError(f"{context}: factor contradicts outlier_method=none")


def _validate_frequency(value, context):
    if type(value) is not int or value < 2:
        raise ValueError(f"{context}: expected integer >= 2")


def _validate_order(order, context):
    if (not isinstance(order, list) or not order or
            not all(isinstance(item, str) and item.strip() for item in order)
            or len(set(order)) != len(order)):
        raise ValueError(f"{context}: expected unique nonempty category strings")


def validate_column_settings(settings, features):
    """Validate global and local combinations, including mixed encoding."""
    _validate_outlier(settings, "preprocessing")
    overrides = settings.get("columns", {})
    if not isinstance(overrides, dict) or set(overrides) - set(features):
        raise ValueError("preprocessing.columns: expected declared raw feature names")
    categorical = set(settings["categorical"])
    categories = settings.get("categories", {})
    if not isinstance(categories, dict) or set(categories) - categorical:
        raise ValueError("preprocessing.categories: expected categorical raw features")
    for column, order in categories.items():
        _validate_order(order, f"preprocessing.categories.{column}")
    if "onehot_min_frequency" in settings:
        _validate_frequency(settings["onehot_min_frequency"], "preprocessing.onehot_min_frequency")
        if settings["encoding"] == "ordinal" and not any(
                column_settings(settings, column)["encoding"] == "onehot" for column in categorical):
            raise ValueError("onehot_min_frequency requires One-Hot encoding")
    for column, override in overrides.items():
        context = f"preprocessing.columns.{column}"
        options = CATEGORICAL_OPTIONS if column in categorical else NUMERIC_OPTIONS
        if not isinstance(override, dict) or set(override) - set(options):
            raise ValueError(f"{context}: unknown or incompatible column option")
        for key, value in override.items():
            choices = options[key]
            if choices is not None and value not in choices:
                raise ValueError(f"{context}.{key}: expected one of {choices}")
        if column in categorical:
            if "categorical_fill" in override and not isinstance(override["categorical_fill"], str):
                raise ValueError(f"{context}.categorical_fill: expected a string")
            if "onehot_min_frequency" in override:
                _validate_frequency(override["onehot_min_frequency"], f"{context}.onehot_min_frequency")
                if column_settings(settings, column)["encoding"] != "onehot":
                    raise ValueError(f"{context}: onehot_min_frequency requires One-Hot encoding")
            if "category_order" in override:
                _validate_order(override["category_order"], f"{context}.category_order")
        else:
            if "numeric_fill" in override:
                value = override["numeric_fill"]
                if type(value) not in (int, float) or not math.isfinite(value):
                    raise ValueError(f"{context}.numeric_fill: expected finite number")
            _validate_outlier(override, context)
    for column in categorical:
        effective = column_settings(settings, column)
        if effective["encoding"] == "ordinal":
            _validate_order(effective["category_order"], f"preprocessing ordinal order for {column}")
        elif effective["category_order"] is not None:
            raise ValueError(f"preprocessing {column}: category order requires ordinal encoding")
