# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38941 | 0.72337 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40234 | 0.71896 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40234 | 0.71896 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38941 | 0.72337 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35917 | 0.71301 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38941 | 0.72337 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38941 | 0.72337 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38941 | 0.72337 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40054 | 0.72860 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38949 | 0.73777 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38941 | 0.72337 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38941 | 0.72337 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37038 | 0.70312 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36512 | 0.71119 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37038 | 0.70312 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37038 | 0.70312 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36512 | 0.71119 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.33416 | 0.69744 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36512 | 0.71119 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36512 | 0.71119 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36512 | 0.71119 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36468 | 0.71300 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36222 | 0.72195 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36512 | 0.71119 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36512 | 0.71119 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40234 | 0.71896 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38266 | 0.70553 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37911 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37911 | 0.69832 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38266 | 0.70553 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34730 | 0.69219 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38266 | 0.70553 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38266 | 0.70553 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38266 | 0.70553 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38832 | 0.70644 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36736 | 0.71919 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38266 | 0.70553 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38266 | 0.70553 |
| 9 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37396 | 0.69786 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00274 | +0.00454 |
| 1 | best_party | 5 | paired | +0.01567 | +0.00013 |
| 1 | cost_aware | 5 | paired | +0.01567 | +0.00013 |
| 1 | diversity_selection | 5 | paired | +0.00274 | +0.00454 |
| 1 | dynamic_selection | 5 | paired | -0.02750 | -0.00582 |
| 1 | equal_weights | 5 | paired | +0.00274 | +0.00454 |
| 1 | exhaustive_selection | 5 | paired | +0.00274 | +0.00454 |
| 1 | forward_selection | 5 | paired | +0.00274 | +0.00454 |
| 1 | learned_weights | 5 | paired | +0.01387 | +0.00976 |
| 1 | stacking | 5 | paired | +0.00282 | +0.01894 |
| 1 | threshold | 5 | paired | +0.00274 | +0.00454 |
| 1 | top_k | 5 | paired | +0.00274 | +0.00454 |
| 3 | – | 7 | paired | -0.01418 | -0.01515 |
| 4 | backward_elimination | 7 | paired | -0.01944 | -0.00707 |
| 4 | best_party | 7 | paired | -0.01418 | -0.01515 |
| 4 | cost_aware | 7 | paired | -0.01418 | -0.01515 |
| 4 | diversity_selection | 7 | paired | -0.01944 | -0.00707 |
| 4 | dynamic_selection | 7 | paired | -0.05039 | -0.02082 |
| 4 | equal_weights | 7 | paired | -0.01944 | -0.00707 |
| 4 | exhaustive_selection | 7 | paired | -0.01944 | -0.00707 |
| 4 | forward_selection | 7 | paired | -0.01944 | -0.00707 |
| 4 | learned_weights | 7 | paired | -0.01988 | -0.00526 |
| 4 | stacking | 7 | paired | -0.02233 | +0.00369 |
| 4 | threshold | 7 | paired | -0.01944 | -0.00707 |
| 4 | top_k | 7 | paired | -0.01944 | -0.00707 |
| 6 | – | 5 | paired | +0.01567 | +0.00013 |
| 8 | backward_elimination | 2 | paired | -0.00863 | -0.01327 |
| 8 | best_party | 2 | paired | -0.01218 | -0.02047 |
| 8 | cost_aware | 2 | paired | -0.01218 | -0.02047 |
| 8 | diversity_selection | 2 | paired | -0.00863 | -0.01327 |
| 8 | dynamic_selection | 2 | paired | -0.04399 | -0.02661 |
| 8 | equal_weights | 2 | paired | -0.00863 | -0.01327 |
| 8 | exhaustive_selection | 2 | paired | -0.00863 | -0.01327 |
| 8 | forward_selection | 2 | paired | -0.00863 | -0.01327 |
| 8 | learned_weights | 2 | paired | -0.00297 | -0.01236 |
| 8 | stacking | 2 | paired | -0.02393 | +0.00039 |
| 8 | threshold | 2 | paired | -0.00863 | -0.01327 |
| 8 | top_k | 2 | paired | -0.00863 | -0.01327 |
| 9 | – | 2 | paired | -0.01733 | -0.02094 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00527 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00527 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01448 | +0.00767 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00356 | -0.01183 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00528 | -0.01199 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00527 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00299 | -0.00262 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00527 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00527 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00527 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00356 | -0.01183 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04063 | -0.01775 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00844 | -0.00527 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0612 | – | backward_elimination 240.7027, best_party 157.0656, cost_aware 169.3003, diversity_selection 228.4364, dynamic_selection 246.5869, equal_weights 232.3410, exhaustive_selection 244.3058, forward_selection 204.6670, learned_weights 199.4654, stacking 232.0275, threshold 252.3697, top_k 237.8954 | 26329088 | – |
| 2 | – | – | 0.6462 | 209.8158 | – | – | – |
| 3 | – | – | 0.2854 | 174.7366 | – | 3321856 | – |
| 4 | – | – | 1.0742 | – | backward_elimination 227.9604, best_party 170.4276, cost_aware 164.7087, diversity_selection 243.2269, dynamic_selection 249.9324, equal_weights 230.6208, exhaustive_selection 214.6210, forward_selection 246.7426, learned_weights 232.3807, stacking 235.6051, threshold 250.5255, top_k 238.3034 | 24432640 | – |
| 5 | – | – | 0.5063 | 199.4364 | – | – | – |
| 6 | – | – | 0.3047 | 174.4134 | – | 3969024 | – |
| 7 | – | – | 0.6288 | 201.1055 | – | – | – |
| 8 | – | – | 1.1404 | – | backward_elimination 238.5353, best_party 64.0567, cost_aware 69.9488, diversity_selection 257.7212, dynamic_selection 254.8291, equal_weights 251.5748, exhaustive_selection 237.3727, forward_selection 241.3336, learned_weights 243.7730, stacking 242.1322, threshold 236.3693, top_k 235.9831 | 24219648 | – |
| 9 | – | – | 0.2710 | 170.2322 | – | 3481600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
