"""Standalone entry point executed inside the FATE Python environment."""

import json
import platform
import sys
from importlib.metadata import version
from pathlib import Path


def run_party(ctx):
    import pandas as pd
    from fate.arch.dataframe import PandasReader
    from fate.ml.ensemble.algo.secureboost.hetero.guest import HeteroSecureBoostGuest
    from fate.ml.ensemble.algo.secureboost.hetero.host import HeteroSecureBoostHost

    role = "guest" if ctx.is_on_guest else "host"
    request = json.loads(Path("request.json").read_text(encoding="utf-8"))
    table = pd.read_csv(f"{role}.csv")
    table["match_id"] = table["row_id"]
    reader_args = {"sample_id_name": "row_id", "match_id_name": "match_id", "dtype": "float32"}
    if ctx.is_on_guest and request["operation"] == "fit":
        reader_args["label_name"] = "target"
    data = PandasReader(**reader_args).to_frame(ctx, table)
    model_path = Path(f"{role}-model.json")
    model_type = HeteroSecureBoostGuest if ctx.is_on_guest else HeteroSecureBoostHost
    if request["operation"] == "fit":
        parameters = request["parameters"]
        options = {"num_trees": parameters["n_estimators"], "max_depth": parameters["max_depth"]}
        if ctx.is_on_guest:
            options.update(objective="binary:bce", learning_rate=parameters["learning_rate"])
        model = model_type(**options)
        model.fit(ctx, data)
        model_path.write_text(json.dumps(model.get_model(), allow_nan=False), encoding="utf-8")
    else:
        model = model_type()
        model.from_model(json.loads(model_path.read_text(encoding="utf-8")))
        prediction = model.predict(ctx, data)
        if ctx.is_on_guest:
            prediction.as_pd_df().loc[:, ["row_id", "predict_score"]].to_csv("scores.csv", index=False)


def main():
    from fate.arch.launchers.multiprocess_launcher import launch

    if sys.argv[1:] == ["--project-v-probe"]:
        from fate.arch.dataframe import PandasReader
        from fate.ml.ensemble.algo.secureboost.hetero.guest import HeteroSecureBoostGuest
        from fate.ml.ensemble.algo.secureboost.hetero.host import HeteroSecureBoostHost

        if all(callable(item) for item in (PandasReader, HeteroSecureBoostGuest, HeteroSecureBoostHost)):
            print(f"pyfate/{version('pyfate')} Python/{platform.python_version()}")
        return
    launch(run_party)


if __name__ == "__main__":
    main()
