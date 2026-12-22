# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50501 | 0.76687 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49340 | 0.76291 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49340 | 0.76291 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50501 | 0.76687 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.45461 | 0.74495 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48818 | 0.76459 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50501 | 0.76687 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50501 | 0.76687 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50263 | 0.76416 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47337 | 0.77016 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50501 | 0.76687 |
| 1 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50501 | 0.76687 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51495 | 0.76891 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46954 | 0.75058 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47421 | 0.76067 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49410 | 0.75562 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46153 | 0.77139 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49436 | 0.75855 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49680 | 0.75539 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50941 | 0.76355 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49362 | 0.75388 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49362 | 0.75388 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49362 | 0.75388 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50573 | 0.75844 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.45338 | 0.75044 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48676 | 0.75942 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49362 | 0.75388 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49362 | 0.75388 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49603 | 0.75426 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46655 | 0.76698 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50573 | 0.75844 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49362 | 0.75388 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01016 | +0.00480 |
| 1 | best_party | 9 | paired | -0.02177 | +0.00085 |
| 1 | cost_aware | 9 | paired | -0.02177 | +0.00085 |
| 1 | diversity_selection | 9 | paired | -0.01016 | +0.00480 |
| 1 | dynamic_selection | 9 | paired | -0.06056 | -0.01711 |
| 1 | equal_weights | 9 | paired | -0.02699 | +0.00253 |
| 1 | exhaustive_selection | 9 | paired | -0.01016 | +0.00480 |
| 1 | forward_selection | 9 | paired | -0.01016 | +0.00480 |
| 1 | learned_weights | 9 | paired | -0.01254 | +0.00209 |
| 1 | stacking | 9 | paired | -0.04180 | +0.00810 |
| 1 | threshold | 9 | paired | -0.01016 | +0.00480 |
| 1 | top_k | 9 | paired | -0.01016 | +0.00480 |
| 2 | – | 9 | paired | -0.00022 | +0.00685 |
| 3 | backward_elimination | 8 | paired | -0.02455 | -0.00587 |
| 3 | best_party | 8 | paired | -0.02455 | -0.00587 |
| 3 | cost_aware | 8 | paired | -0.02455 | -0.00587 |
| 3 | diversity_selection | 8 | paired | -0.02455 | -0.00587 |
| 3 | dynamic_selection | 8 | paired | -0.05181 | -0.01068 |
| 3 | equal_weights | 8 | paired | -0.04714 | -0.00059 |
| 3 | exhaustive_selection | 8 | paired | -0.02455 | -0.00587 |
| 3 | forward_selection | 8 | paired | -0.02455 | -0.00587 |
| 3 | learned_weights | 8 | paired | -0.02726 | -0.00563 |
| 3 | stacking | 8 | paired | -0.05982 | +0.01013 |
| 3 | threshold | 8 | paired | -0.02699 | -0.00271 |
| 3 | top_k | 8 | paired | -0.02455 | -0.00587 |
| 4 | – | 8 | paired | -0.02455 | -0.00587 |
| 6 | – | 5 | paired | -0.01111 | +0.00265 |
| 7 | backward_elimination | 5 | paired | -0.02690 | -0.00702 |
| 7 | best_party | 5 | paired | -0.02690 | -0.00702 |
| 7 | cost_aware | 5 | paired | -0.02690 | -0.00702 |
| 7 | diversity_selection | 5 | paired | -0.01480 | -0.00246 |
| 7 | dynamic_selection | 5 | paired | -0.06714 | -0.01046 |
| 7 | equal_weights | 5 | paired | -0.03377 | -0.00148 |
| 7 | exhaustive_selection | 5 | paired | -0.02690 | -0.00702 |
| 7 | forward_selection | 5 | paired | -0.02690 | -0.00702 |
| 7 | learned_weights | 5 | paired | -0.02450 | -0.00664 |
| 7 | stacking | 5 | paired | -0.05397 | +0.00608 |
| 7 | threshold | 5 | paired | -0.01480 | -0.00246 |
| 7 | top_k | 5 | paired | -0.02690 | -0.00702 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02441 | -0.00402 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01732 | -0.00012 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05187 | +0.00810 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02054 | -0.00270 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01650 | -0.00118 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02054 | -0.00270 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01196 | +0.00121 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02054 | -0.00270 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05984 | -0.01275 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02441 | -0.00402 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02143 | -0.00339 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03597 | +0.00015 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02054 | -0.00270 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.6137 | – | backward_elimination 3.6124, best_party 1.7280, cost_aware 1.6353, diversity_selection 3.4065, dynamic_selection 5.3208, equal_weights 5.1659, exhaustive_selection 3.4842, forward_selection 3.5292, learned_weights 5.0849, stacking 4.9778, threshold 3.3751, top_k 3.4565 | – | – |
| 2 | – | – | 0.0207 | 2.0066 | – | – | – |
| 3 | – | – | 21.8477 | – | backward_elimination 1.7570, best_party 1.7260, cost_aware 1.7462, diversity_selection 1.7233, dynamic_selection 5.0398, equal_weights 4.9610, exhaustive_selection 1.7686, forward_selection 1.7497, learned_weights 5.0486, stacking 5.0232, threshold 3.3757, top_k 1.7419 | – | – |
| 4 | – | – | 0.0225 | 1.9093 | – | – | – |
| 5 | – | – | 19.9399 | 1.9931 | – | – | – |
| 6 | – | – | 0.0209 | 1.7333 | – | – | – |
| 7 | – | – | 22.4017 | – | backward_elimination 1.8338, best_party 1.8214, cost_aware 1.8219, diversity_selection 3.5277, dynamic_selection 5.1857, equal_weights 5.0429, exhaustive_selection 1.8261, forward_selection 1.8525, learned_weights 5.1990, stacking 5.2097, threshold 3.4370, top_k 1.7739 | – | – |
| 8 | – | – | 19.9594 | 2.1425 | – | – | – |
| 9 | – | – | 19.0221 | 1.9894 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
