# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 2 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71625 | 0.99903 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77164 | 0.99917 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81801 | 0.99930 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81801 | 0.99930 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78952 | 0.99921 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78952 | 0.99921 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.08261 | -0.00025 |
| 2 | – | 8 | paired | -0.15861 | -0.00044 |
| 3 | backward_elimination | 9 | paired | -0.03590 | -0.00012 |
| 3 | best_party | 9 | paired | -0.03590 | -0.00012 |
| 3 | cost_aware | 9 | paired | -0.03590 | -0.00012 |
| 3 | diversity_selection | 9 | paired | -0.03590 | -0.00012 |
| 3 | dynamic_selection | 9 | paired | -0.10323 | -0.00030 |
| 3 | equal_weights | 9 | paired | -0.11037 | -0.00032 |
| 3 | exhaustive_selection | 9 | paired | -0.03590 | -0.00012 |
| 3 | forward_selection | 9 | paired | -0.03590 | -0.00012 |
| 3 | learned_weights | 9 | paired | -0.03590 | -0.00012 |
| 3 | stacking | 9 | paired | -0.06596 | -0.00021 |
| 3 | threshold | 9 | paired | -0.03590 | -0.00012 |
| 3 | top_k | 9 | paired | -0.03590 | -0.00012 |
| 5 | backward_elimination | 4 | paired | -0.08261 | -0.00025 |
| 5 | best_party | 4 | paired | -0.08261 | -0.00025 |
| 5 | cost_aware | 4 | paired | -0.08261 | -0.00025 |
| 5 | diversity_selection | 4 | paired | -0.08261 | -0.00025 |
| 5 | dynamic_selection | 4 | paired | -0.08261 | -0.00025 |
| 5 | equal_weights | 4 | paired | -0.07599 | -0.00023 |
| 5 | exhaustive_selection | 4 | paired | -0.08261 | -0.00025 |
| 5 | forward_selection | 4 | paired | -0.08261 | -0.00025 |
| 5 | learned_weights | 4 | paired | -0.05686 | -0.00018 |
| 5 | stacking | 4 | paired | -0.05072 | -0.00016 |
| 5 | threshold | 4 | paired | -0.05686 | -0.00018 |
| 5 | top_k | 4 | paired | -0.08261 | -0.00025 |
| 6 | backward_elimination | 8 | paired | -0.01909 | -0.00007 |
| 6 | best_party | 8 | paired | -0.01909 | -0.00007 |
| 6 | cost_aware | 8 | paired | -0.01909 | -0.00007 |
| 6 | diversity_selection | 8 | paired | -0.01909 | -0.00007 |
| 6 | dynamic_selection | 8 | paired | -0.08535 | -0.00026 |
| 6 | equal_weights | 8 | paired | -0.08535 | -0.00026 |
| 6 | exhaustive_selection | 8 | paired | -0.01909 | -0.00007 |
| 6 | forward_selection | 8 | paired | -0.01909 | -0.00007 |
| 6 | learned_weights | 8 | paired | -0.01909 | -0.00007 |
| 6 | stacking | 8 | paired | -0.03020 | -0.00011 |
| 6 | threshold | 8 | paired | -0.01909 | -0.00007 |
| 6 | top_k | 8 | paired | -0.01909 | -0.00007 |
| 7 | – | 9 | paired | -0.03590 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03728 | -0.00012 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09057 | -0.00027 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09039 | -0.00027 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04896 | -0.00016 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03728 | -0.00012 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09237 | -0.00027 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0119 | 0.0810 | – | – | – |
| 2 | – | – | 0.0117 | 0.0806 | – | – | – |
| 3 | – | – | 2.1139 | – | backward_elimination 0.0363, best_party 0.0346, cost_aware 0.0352, diversity_selection 0.0327, dynamic_selection 0.1003, equal_weights 0.0944, exhaustive_selection 0.0330, forward_selection 0.0325, learned_weights 0.0972, stacking 0.0943, threshold 0.0343, top_k 0.0337 | – | – |
| 4 | – | – | 1.2788 | 0.1053 | – | – | – |
| 5 | – | – | 2.1216 | – | backward_elimination 0.0345, best_party 0.0323, cost_aware 0.0348, diversity_selection 0.0342, dynamic_selection 0.1067, equal_weights 0.1210, exhaustive_selection 0.0401, forward_selection 0.0335, learned_weights 0.1104, stacking 0.1325, threshold 0.0742, top_k 0.0386 | – | – |
| 6 | – | – | 2.1121 | – | backward_elimination 0.0365, best_party 0.0336, cost_aware 0.0352, diversity_selection 0.0323, dynamic_selection 0.0989, equal_weights 0.0911, exhaustive_selection 0.0317, forward_selection 0.0316, learned_weights 0.0935, stacking 0.0944, threshold 0.0316, top_k 0.0342 | – | – |
| 7 | – | – | 0.0119 | 0.0782 | – | – | – |
| 8 | – | – | 1.3071 | 0.0973 | – | – | – |
| 9 | – | – | 1.3270 | 0.1038 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
