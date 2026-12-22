# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41154 | 0.59502 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54444 | 0.71194 |
| 3 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48929 | 0.65215 |
| 3 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54444 | 0.71194 |
| 3 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54444 | 0.71194 |
| 3 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55253 | 0.71582 |
| 3 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54444 | 0.71194 |
| 3 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54444 | 0.71194 |
| 3 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54444 | 0.71194 |
| 3 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51047 | 0.68326 |
| 3 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65134 | 0.74830 |
| 3 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.48929 | 0.65215 |
| 3 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54444 | 0.71194 |
| 4 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55403 | 0.71889 |
| 4 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51894 | 0.64989 |
| 4 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54183 | 0.70322 |
| 4 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55403 | 0.71889 |
| 4 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55740 | 0.72035 |
| 4 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55403 | 0.71889 |
| 4 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55403 | 0.71889 |
| 4 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55403 | 0.71889 |
| 4 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54351 | 0.69845 |
| 4 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65586 | 0.74814 |
| 4 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51894 | 0.64989 |
| 4 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55403 | 0.71889 |
| 5 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.41564 | 0.60359 |
| 6 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.36617 | 0.56246 |
| 7 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 8 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55952 | 0.70241 |
| 8 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47099 | 0.61870 |
| 8 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55952 | 0.70241 |
| 8 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55952 | 0.70241 |
| 8 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56371 | 0.72051 |
| 8 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55513 | 0.71671 |
| 8 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55952 | 0.70241 |
| 8 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55952 | 0.70241 |
| 8 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56116 | 0.71170 |
| 8 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65902 | 0.74822 |
| 8 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55952 | 0.70241 |
| 8 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55952 | 0.70241 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.25274 | -0.15716 |
| 3 | backward_elimination | 9 | paired | -0.11787 | -0.04274 |
| 3 | best_party | 9 | paired | -0.17302 | -0.10254 |
| 3 | cost_aware | 9 | paired | -0.11787 | -0.04274 |
| 3 | diversity_selection | 9 | paired | -0.11787 | -0.04274 |
| 3 | dynamic_selection | 9 | paired | -0.10978 | -0.03887 |
| 3 | equal_weights | 9 | paired | -0.11787 | -0.04274 |
| 3 | exhaustive_selection | 9 | paired | -0.11787 | -0.04274 |
| 3 | forward_selection | 9 | paired | -0.11787 | -0.04274 |
| 3 | learned_weights | 9 | paired | -0.15184 | -0.07143 |
| 3 | stacking | 9 | paired | -0.01098 | -0.00638 |
| 3 | threshold | 9 | paired | -0.17302 | -0.10254 |
| 3 | top_k | 9 | paired | -0.11787 | -0.04274 |
| 4 | backward_elimination | 2 | paired | -0.11025 | -0.03329 |
| 4 | best_party | 2 | paired | -0.14534 | -0.10229 |
| 4 | cost_aware | 2 | paired | -0.12245 | -0.04897 |
| 4 | diversity_selection | 2 | paired | -0.11025 | -0.03329 |
| 4 | dynamic_selection | 2 | paired | -0.10688 | -0.03184 |
| 4 | equal_weights | 2 | paired | -0.11025 | -0.03329 |
| 4 | exhaustive_selection | 2 | paired | -0.11025 | -0.03329 |
| 4 | forward_selection | 2 | paired | -0.11025 | -0.03329 |
| 4 | learned_weights | 2 | paired | -0.12077 | -0.05373 |
| 4 | stacking | 2 | paired | -0.00842 | -0.00404 |
| 4 | threshold | 2 | paired | -0.14534 | -0.10229 |
| 4 | top_k | 2 | paired | -0.11025 | -0.03329 |
| 5 | – | 7 | paired | -0.25521 | -0.15393 |
| 6 | – | 9 | paired | -0.29614 | -0.19223 |
| 8 | backward_elimination | 7 | paired | -0.11133 | -0.05511 |
| 8 | best_party | 7 | paired | -0.19987 | -0.13882 |
| 8 | cost_aware | 7 | paired | -0.11133 | -0.05511 |
| 8 | diversity_selection | 7 | paired | -0.11133 | -0.05511 |
| 8 | dynamic_selection | 7 | paired | -0.10714 | -0.03701 |
| 8 | equal_weights | 7 | paired | -0.11572 | -0.04080 |
| 8 | exhaustive_selection | 7 | paired | -0.11133 | -0.05511 |
| 8 | forward_selection | 7 | paired | -0.11133 | -0.05511 |
| 8 | learned_weights | 7 | paired | -0.10969 | -0.04581 |
| 8 | stacking | 7 | paired | -0.01183 | -0.00929 |
| 8 | threshold | 7 | paired | -0.11133 | -0.05511 |
| 8 | top_k | 7 | paired | -0.11133 | -0.05511 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01041 | -0.00657 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.26803 | -0.16777 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11722 | -0.04894 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.10794 | -0.03590 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.14323 | -0.08665 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11462 | -0.03895 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17274 | -0.11455 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.12743 | -0.05699 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0287 | – | – | – |
| 2 | – | – | 16.8257 | 0.0391 | – | – | – |
| 3 | – | – | 7.4474 | – | backward_elimination 0.0509, best_party 0.0175, cost_aware 0.0511, diversity_selection 0.0499, dynamic_selection 0.0508, equal_weights 0.0632, exhaustive_selection 0.0492, forward_selection 0.0527, learned_weights 0.0526, stacking 0.0503, threshold 0.0187, top_k 0.0522 | – | – |
| 4 | – | – | 9.6717 | – | backward_elimination 0.0570, best_party 0.0181, cost_aware 0.0350, diversity_selection 0.0519, dynamic_selection 0.0529, equal_weights 0.0502, exhaustive_selection 0.0513, forward_selection 0.0487, learned_weights 0.0481, stacking 0.0496, threshold 0.0169, top_k 0.0479 | – | – |
| 5 | – | – | 0.0051 | 0.0264 | – | – | – |
| 6 | – | – | 0.0058 | 0.0293 | – | – | – |
| 7 | – | – | 12.7094 | 0.0418 | – | – | – |
| 8 | – | – | 7.2771 | – | backward_elimination 0.0331, best_party 0.0167, cost_aware 0.0363, diversity_selection 0.0325, dynamic_selection 0.0506, equal_weights 0.0485, exhaustive_selection 0.0326, forward_selection 0.0326, learned_weights 0.0496, stacking 0.0495, threshold 0.0334, top_k 0.0325 | – | – |
| 9 | – | – | 14.6810 | 0.0430 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
