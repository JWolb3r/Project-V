# trainers/sklearn.py – Anbindung an die Modellpipeline

[Python-Quellcode](../../src/project_v/trainers/sklearn.py) · [Erweiterte Verfahren](advanced_preprocessing.README.md)

## Was und warum?

Der Adapter verbindet die Preprocessing-Schritte mit den Modellfamilien. Dadurch müssen Runner und HPO nicht für jede neue Transformation geändert werden. Der gleiche Adapter wird beim Fit der zentralen Referenz und bei zentralen Kandidatenfits verwendet.

## Wie?

make_estimator erzeugt LR, kalibrierte LinearSVC, Random Forest, MLP, GaussianNB, kNN oder den XGBoost-Adapter. make_pipeline_for_model erstellt StandardScaler für alte Profile ohne explizites Preprocessing oder ColumnPreparation für konfigurierte Profile. Neu: advanced_steps ergänzt danach Top-k, PCA und ggf. den ResampledClassifier um das eigentliche Modell.

_fit prüft eindeutige und gleich geordnete Sample-IDs; ConvergenceWarning wird als Fitfehler behandelt. fit_model trainiert die gesamte Pipeline. predict_scores verwendet predict_proba und ordnet Wahrscheinlichkeiten anhand der deklarierten Klassen. save_model/load_model speichern und laden die vollständige Pipeline mit joblib, damit auch die gelernte Vorverarbeitung erhalten bleibt. Nur vertrauenswürdige joblib-Dateien laden.

fit_preparation und local_preparation bedienen weiterhin Lars' partitionierten Pfad. Aktive neue Optionen werden dort ausdrücklich abgelehnt; globale PCA oder Top-k dürfen nicht versehentlich als lokale Verarbeitung interpretiert werden. Die intern kalibrierte lineare SVM ist bei Resampling gesperrt. Die übrigen Modellfamilien sind nicht durchgängig mit allen neuen Optionen experimentell abgenommen.
