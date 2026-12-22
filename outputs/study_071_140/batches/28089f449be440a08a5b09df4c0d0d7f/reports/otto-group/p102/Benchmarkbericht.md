# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55605 | 0.71816 |
| 2 | otto-group | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51199 | 0.65772 |
| 2 | otto-group | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54958 | 0.70718 |
| 2 | otto-group | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55605 | 0.71816 |
| 2 | otto-group | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56368 | 0.72188 |
| 2 | otto-group | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55605 | 0.71816 |
| 2 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55605 | 0.71816 |
| 2 | otto-group | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55605 | 0.71816 |
| 2 | otto-group | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53537 | 0.68916 |
| 2 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64853 | 0.74548 |
| 2 | otto-group | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51199 | 0.65772 |
| 2 | otto-group | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55605 | 0.71816 |
| 3 | otto-group | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54408 | 0.71324 |
| 3 | otto-group | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42839 | 0.61296 |
| 3 | otto-group | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54408 | 0.71324 |
| 3 | otto-group | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54408 | 0.71324 |
| 3 | otto-group | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55191 | 0.71639 |
| 3 | otto-group | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54408 | 0.71324 |
| 3 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54408 | 0.71324 |
| 3 | otto-group | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54408 | 0.71324 |
| 3 | otto-group | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53014 | 0.70831 |
| 3 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64321 | 0.74321 |
| 3 | otto-group | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48589 | 0.66993 |
| 3 | otto-group | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54408 | 0.71324 |
| 4 | otto-group | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.44518 | 0.61837 |
| 5 | otto-group | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55227 | 0.71534 |
| 5 | otto-group | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48261 | 0.60157 |
| 5 | otto-group | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53486 | 0.68811 |
| 5 | otto-group | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55227 | 0.71534 |
| 5 | otto-group | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55989 | 0.71873 |
| 5 | otto-group | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55227 | 0.71534 |
| 5 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55227 | 0.71534 |
| 5 | otto-group | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55227 | 0.71534 |
| 5 | otto-group | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55006 | 0.71235 |
| 5 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.75040 |
| 5 | otto-group | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53486 | 0.68811 |
| 5 | otto-group | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55227 | 0.71534 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42775 | 0.61183 |
| 8 | otto-group | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40358 | 0.59373 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.11480 | -0.03935 |
| 2 | best_party | 6 | paired | -0.15886 | -0.09979 |
| 2 | cost_aware | 6 | paired | -0.12127 | -0.05034 |
| 2 | diversity_selection | 6 | paired | -0.11480 | -0.03935 |
| 2 | dynamic_selection | 6 | paired | -0.10717 | -0.03563 |
| 2 | equal_weights | 6 | paired | -0.11480 | -0.03935 |
| 2 | exhaustive_selection | 6 | paired | -0.11480 | -0.03935 |
| 2 | forward_selection | 6 | paired | -0.11480 | -0.03935 |
| 2 | learned_weights | 6 | paired | -0.13548 | -0.06836 |
| 2 | stacking | 6 | paired | -0.02232 | -0.01204 |
| 2 | threshold | 6 | paired | -0.15886 | -0.09979 |
| 2 | top_k | 6 | paired | -0.11480 | -0.03935 |
| 3 | backward_elimination | 9 | paired | -0.11823 | -0.04145 |
| 3 | best_party | 9 | paired | -0.23392 | -0.14173 |
| 3 | cost_aware | 9 | paired | -0.11823 | -0.04145 |
| 3 | diversity_selection | 9 | paired | -0.11823 | -0.04145 |
| 3 | dynamic_selection | 9 | paired | -0.11040 | -0.03830 |
| 3 | equal_weights | 9 | paired | -0.11823 | -0.04145 |
| 3 | exhaustive_selection | 9 | paired | -0.11823 | -0.04145 |
| 3 | forward_selection | 9 | paired | -0.11823 | -0.04145 |
| 3 | learned_weights | 9 | paired | -0.13218 | -0.04638 |
| 3 | stacking | 9 | paired | -0.01911 | -0.01147 |
| 3 | threshold | 9 | paired | -0.17643 | -0.08476 |
| 3 | top_k | 9 | paired | -0.11823 | -0.04145 |
| 4 | – | 6 | paired | -0.22567 | -0.13914 |
| 5 | backward_elimination | 1 | paired | -0.11201 | -0.03685 |
| 5 | best_party | 1 | paired | -0.18168 | -0.15061 |
| 5 | cost_aware | 1 | paired | -0.12942 | -0.06408 |
| 5 | diversity_selection | 1 | paired | -0.11201 | -0.03685 |
| 5 | dynamic_selection | 1 | paired | -0.10439 | -0.03345 |
| 5 | equal_weights | 1 | paired | -0.11201 | -0.03685 |
| 5 | exhaustive_selection | 1 | paired | -0.11201 | -0.03685 |
| 5 | forward_selection | 1 | paired | -0.11201 | -0.03685 |
| 5 | learned_weights | 1 | paired | -0.11423 | -0.03984 |
| 5 | stacking | 1 | paired | +0.00135 | -0.00178 |
| 5 | threshold | 1 | paired | -0.12942 | -0.06408 |
| 5 | top_k | 1 | paired | -0.11201 | -0.03685 |
| 7 | – | 9 | paired | -0.23457 | -0.14286 |
| 8 | – | 1 | paired | -0.26070 | -0.15845 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24031 | -0.14682 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12729 | -0.05152 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10732 | -0.03580 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15490 | -0.08288 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19149 | -0.13071 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01336 | -0.00843 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12298 | -0.05196 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.9143 | 0.0432 | – | – | – |
| 2 | – | – | 7.0726 | – | backward_elimination 0.0513, best_party 0.0167, cost_aware 0.0320, diversity_selection 0.0484, dynamic_selection 0.0630, equal_weights 0.0475, exhaustive_selection 0.0480, forward_selection 0.0473, learned_weights 0.0480, stacking 0.0486, threshold 0.0167, top_k 0.0482 | – | – |
| 3 | – | – | 7.4662 | – | backward_elimination 0.0488, best_party 0.0168, cost_aware 0.0493, diversity_selection 0.0488, dynamic_selection 0.0515, equal_weights 0.0488, exhaustive_selection 0.0482, forward_selection 0.0488, learned_weights 0.0639, stacking 0.0481, threshold 0.0323, top_k 0.0469 | – | – |
| 4 | – | – | 0.0048 | 0.0264 | – | – | – |
| 5 | – | – | 8.0764 | – | backward_elimination 0.0466, best_party 0.0160, cost_aware 0.0322, diversity_selection 0.0475, dynamic_selection 0.0491, equal_weights 0.0471, exhaustive_selection 0.0461, forward_selection 0.0460, learned_weights 0.0453, stacking 0.0499, threshold 0.0324, top_k 0.0465 | – | – |
| 6 | – | – | 12.3540 | 0.0427 | – | – | – |
| 7 | – | – | 0.0059 | 0.0283 | – | – | – |
| 8 | – | – | 0.0062 | 0.0292 | – | – | – |
| 9 | – | – | 13.6288 | 0.0428 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
