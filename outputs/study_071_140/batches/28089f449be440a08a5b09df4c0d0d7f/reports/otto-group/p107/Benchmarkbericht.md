# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55403 | 0.71889 |
| 1 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51894 | 0.64989 |
| 1 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54183 | 0.70322 |
| 1 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55403 | 0.71889 |
| 1 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55740 | 0.72035 |
| 1 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55403 | 0.71889 |
| 1 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55403 | 0.71889 |
| 1 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55403 | 0.71889 |
| 1 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54351 | 0.69845 |
| 1 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65586 | 0.74814 |
| 1 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51894 | 0.64989 |
| 1 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55403 | 0.71889 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36617 | 0.56246 |
| 4 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 5 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55952 | 0.70241 |
| 5 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47099 | 0.61870 |
| 5 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55952 | 0.70241 |
| 5 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55952 | 0.70241 |
| 5 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56371 | 0.72051 |
| 5 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55513 | 0.71671 |
| 5 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55952 | 0.70241 |
| 5 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55952 | 0.70241 |
| 5 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56116 | 0.71170 |
| 5 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65902 | 0.74822 |
| 5 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55952 | 0.70241 |
| 5 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55952 | 0.70241 |
| 6 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54444 | 0.71194 |
| 6 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48929 | 0.65215 |
| 6 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54444 | 0.71194 |
| 6 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54444 | 0.71194 |
| 6 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55253 | 0.71582 |
| 6 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54444 | 0.71194 |
| 6 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54444 | 0.71194 |
| 6 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54444 | 0.71194 |
| 6 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51047 | 0.68326 |
| 6 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65134 | 0.74830 |
| 6 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48929 | 0.65215 |
| 6 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54444 | 0.71194 |
| 7 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41564 | 0.60359 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.41154 | 0.59502 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.11025 | -0.03329 |
| 1 | best_party | 2 | paired | -0.14534 | -0.10229 |
| 1 | cost_aware | 2 | paired | -0.12245 | -0.04897 |
| 1 | diversity_selection | 2 | paired | -0.11025 | -0.03329 |
| 1 | dynamic_selection | 2 | paired | -0.10688 | -0.03184 |
| 1 | equal_weights | 2 | paired | -0.11025 | -0.03329 |
| 1 | exhaustive_selection | 2 | paired | -0.11025 | -0.03329 |
| 1 | forward_selection | 2 | paired | -0.11025 | -0.03329 |
| 1 | learned_weights | 2 | paired | -0.12077 | -0.05373 |
| 1 | stacking | 2 | paired | -0.00842 | -0.00404 |
| 1 | threshold | 2 | paired | -0.14534 | -0.10229 |
| 1 | top_k | 2 | paired | -0.11025 | -0.03329 |
| 3 | – | 8 | paired | -0.29614 | -0.19223 |
| 5 | backward_elimination | 4 | paired | -0.11133 | -0.05511 |
| 5 | best_party | 4 | paired | -0.19987 | -0.13882 |
| 5 | cost_aware | 4 | paired | -0.11133 | -0.05511 |
| 5 | diversity_selection | 4 | paired | -0.11133 | -0.05511 |
| 5 | dynamic_selection | 4 | paired | -0.10714 | -0.03701 |
| 5 | equal_weights | 4 | paired | -0.11572 | -0.04080 |
| 5 | exhaustive_selection | 4 | paired | -0.11133 | -0.05511 |
| 5 | forward_selection | 4 | paired | -0.11133 | -0.05511 |
| 5 | learned_weights | 4 | paired | -0.10969 | -0.04581 |
| 5 | stacking | 4 | paired | -0.01183 | -0.00929 |
| 5 | threshold | 4 | paired | -0.11133 | -0.05511 |
| 5 | top_k | 4 | paired | -0.11133 | -0.05511 |
| 6 | backward_elimination | 8 | paired | -0.11787 | -0.04274 |
| 6 | best_party | 8 | paired | -0.17302 | -0.10254 |
| 6 | cost_aware | 8 | paired | -0.11787 | -0.04274 |
| 6 | diversity_selection | 8 | paired | -0.11787 | -0.04274 |
| 6 | dynamic_selection | 8 | paired | -0.10978 | -0.03887 |
| 6 | equal_weights | 8 | paired | -0.11787 | -0.04274 |
| 6 | exhaustive_selection | 8 | paired | -0.11787 | -0.04274 |
| 6 | forward_selection | 8 | paired | -0.11787 | -0.04274 |
| 6 | learned_weights | 8 | paired | -0.15184 | -0.07143 |
| 6 | stacking | 8 | paired | -0.01098 | -0.00638 |
| 6 | threshold | 8 | paired | -0.17302 | -0.10254 |
| 6 | top_k | 8 | paired | -0.11787 | -0.04274 |
| 7 | – | 4 | paired | -0.25521 | -0.15393 |
| 9 | – | 2 | paired | -0.25274 | -0.15716 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.14323 | -0.08665 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01041 | -0.00657 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11462 | -0.03895 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12743 | -0.05699 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.26803 | -0.16777 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11722 | -0.04894 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.10794 | -0.03590 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11315 | -0.04371 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17274 | -0.11455 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.5417 | – | backward_elimination 0.0507, best_party 0.0166, cost_aware 0.0330, diversity_selection 0.0486, dynamic_selection 0.0507, equal_weights 0.0636, exhaustive_selection 0.0480, forward_selection 0.0479, learned_weights 0.0503, stacking 0.0502, threshold 0.0177, top_k 0.0508 | – | – |
| 2 | – | – | 17.1895 | 0.0424 | – | – | – |
| 3 | – | – | 0.0057 | 0.0285 | – | – | – |
| 4 | – | – | 12.7349 | 0.0444 | – | – | – |
| 5 | – | – | 7.1962 | – | backward_elimination 0.0370, best_party 0.0174, cost_aware 0.0421, diversity_selection 0.0362, dynamic_selection 0.0770, equal_weights 0.0537, exhaustive_selection 0.0352, forward_selection 0.0352, learned_weights 0.0522, stacking 0.0507, threshold 0.0332, top_k 0.0337 | – | – |
| 6 | – | – | 7.4657 | – | backward_elimination 0.0495, best_party 0.0170, cost_aware 0.0487, diversity_selection 0.0482, dynamic_selection 0.0506, equal_weights 0.0479, exhaustive_selection 0.0475, forward_selection 0.0477, learned_weights 0.0476, stacking 0.0575, threshold 0.0179, top_k 0.0484 | – | – |
| 7 | – | – | 0.0052 | 0.0261 | – | – | – |
| 8 | – | – | 14.8259 | 0.0506 | – | – | – |
| 9 | – | – | 0.0060 | 0.0279 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
