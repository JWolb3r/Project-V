# Central logistic regression on synthetic data

The [profile](profile.toml) trains a central logistic regression on 80 records in [synthetic.csv](synthetic.csv). It exercises the same planning, execution and persistence path intended for the vertical comparisons. The scientific pilot is specified in the [implementation plan](../../docs/IMPLEMENTIERUNGSPLAN.md).

## Run the development profile

Run the following commands from the repository root (`Project-V`) in PowerShell with the project virtual environment activated. The development lock records the versions used on Windows x64 with Python 3.12.0.

```powershell
python -m pip install -r requirements-dev.lock
python -m pip install --no-build-isolation -e .
python -m project_v plan --profile examples/development/profile.toml --out outputs/development/manifest.json
$run = python -m project_v list --manifest outputs/development/manifest.json --family logistic --repeat 42
$runId = ($run -split "\s+")[0]
python -m project_v run --manifest outputs/development/manifest.json --run-id $runId --data-root examples/development --output outputs/development
python -m unittest discover -s tests -v
```

The profile fixes the file digest, feature names, class order, seed and LR parameters. CSV IDs are strings and retain leading zeros. This adapter accepts finite numeric features. Seed 42 produces 48 fit, 16 selection and 16 test IDs. The runner saves three inner folds within fit for subsequent work. This fixed-parameter run fits the standard scaler and the L2-regularized model using only the 48 fit records. Class decisions use the first maximum probability in profile class order.

## Inspect a result

`run` prints its attempt directory under `outputs/development/runs/<run_id>/<attempt_id>/`. It contains the resolved configuration, split IDs, fitted pipeline, class probabilities per test ID, metrics and phase timings. A successful attempt has a `complete.json` with the SHA-256 digest of each result file. A failed phase records its reason in `events.jsonl`. Repeated execution creates a separate attempt and reuses the validated split. Source changes or numerical environment changes require planning a new manifest.

To replay a saved model in a fresh Python process, set `attempt` to the directory printed by `run` and execute this snippet from the repository.

```python
from pathlib import Path

import numpy as np
import pandas as pd

from project_v.artifacts import read_json
from project_v.config import load_profile
from project_v.datasets import load_dataset
from project_v.trainers.sklearn import load_model, predict_scores

attempt = Path("outputs/development/runs/<run_id>/<attempt_id>")
example = Path("examples/development")
profile = load_profile(example / "profile.toml")
dataset = load_dataset(profile.dataset, example)
ids = read_json(attempt / "split.json")["parts"]["test"]
model, classes = load_model(attempt / "model.joblib")
scores = predict_scores(model, dataset.X.loc[ids], classes)
saved = pd.read_csv(attempt / "predictions.csv", dtype={"sample_id": str}).set_index("sample_id")
np.testing.assert_allclose(scores, saved.loc[ids, ["score_" + c for c in classes]], rtol=0, atol=1e-12)
```
