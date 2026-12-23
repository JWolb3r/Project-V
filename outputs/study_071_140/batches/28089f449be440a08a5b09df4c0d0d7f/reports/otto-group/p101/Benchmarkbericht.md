# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40358 | 0.59373 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55605 | 0.71816 |
| 3 | otto-group | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51199 | 0.65772 |
| 3 | otto-group | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54958 | 0.70718 |
| 3 | otto-group | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55605 | 0.71816 |
| 3 | otto-group | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56368 | 0.72188 |
| 3 | otto-group | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55605 | 0.71816 |
| 3 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55605 | 0.71816 |
| 3 | otto-group | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55605 | 0.71816 |
| 3 | otto-group | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53537 | 0.68916 |
| 3 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64853 | 0.74548 |
| 3 | otto-group | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51199 | 0.65772 |
| 3 | otto-group | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55605 | 0.71816 |
| 4 | otto-group | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.44518 | 0.61837 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42775 | 0.61183 |
| 7 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 8 | otto-group | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54408 | 0.71324 |
| 8 | otto-group | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42839 | 0.61296 |
| 8 | otto-group | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54408 | 0.71324 |
| 8 | otto-group | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54408 | 0.71324 |
| 8 | otto-group | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55191 | 0.71639 |
| 8 | otto-group | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54408 | 0.71324 |
| 8 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54408 | 0.71324 |
| 8 | otto-group | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54408 | 0.71324 |
| 8 | otto-group | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53014 | 0.70831 |
| 8 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64321 | 0.74321 |
| 8 | otto-group | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48589 | 0.66993 |
| 8 | otto-group | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54408 | 0.71324 |
| 9 | otto-group | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55227 | 0.71534 |
| 9 | otto-group | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48261 | 0.60157 |
| 9 | otto-group | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53486 | 0.68811 |
| 9 | otto-group | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55227 | 0.71534 |
| 9 | otto-group | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55989 | 0.71873 |
| 9 | otto-group | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55227 | 0.71534 |
| 9 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55227 | 0.71534 |
| 9 | otto-group | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55227 | 0.71534 |
| 9 | otto-group | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55006 | 0.71235 |
| 9 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66563 | 0.75040 |
| 9 | otto-group | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53486 | 0.68811 |
| 9 | otto-group | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55227 | 0.71534 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.26070 | -0.15845 |
| 3 | backward_elimination | 5 | paired | -0.11480 | -0.03935 |
| 3 | best_party | 5 | paired | -0.15886 | -0.09979 |
| 3 | cost_aware | 5 | paired | -0.12127 | -0.05034 |
| 3 | diversity_selection | 5 | paired | -0.11480 | -0.03935 |
| 3 | dynamic_selection | 5 | paired | -0.10717 | -0.03563 |
| 3 | equal_weights | 5 | paired | -0.11480 | -0.03935 |
| 3 | exhaustive_selection | 5 | paired | -0.11480 | -0.03935 |
| 3 | forward_selection | 5 | paired | -0.11480 | -0.03935 |
| 3 | learned_weights | 5 | paired | -0.13548 | -0.06836 |
| 3 | stacking | 5 | paired | -0.02232 | -0.01204 |
| 3 | threshold | 5 | paired | -0.15886 | -0.09979 |
| 3 | top_k | 5 | paired | -0.11480 | -0.03935 |
| 4 | – | 5 | paired | -0.22567 | -0.13914 |
| 6 | – | 7 | paired | -0.23457 | -0.14286 |
| 8 | backward_elimination | 7 | paired | -0.11823 | -0.04145 |
| 8 | best_party | 7 | paired | -0.23392 | -0.14173 |
| 8 | cost_aware | 7 | paired | -0.11823 | -0.04145 |
| 8 | diversity_selection | 7 | paired | -0.11823 | -0.04145 |
| 8 | dynamic_selection | 7 | paired | -0.11040 | -0.03830 |
| 8 | equal_weights | 7 | paired | -0.11823 | -0.04145 |
| 8 | exhaustive_selection | 7 | paired | -0.11823 | -0.04145 |
| 8 | forward_selection | 7 | paired | -0.11823 | -0.04145 |
| 8 | learned_weights | 7 | paired | -0.13218 | -0.04638 |
| 8 | stacking | 7 | paired | -0.01911 | -0.01147 |
| 8 | threshold | 7 | paired | -0.17643 | -0.08476 |
| 8 | top_k | 7 | paired | -0.11823 | -0.04145 |
| 9 | backward_elimination | 2 | paired | -0.11201 | -0.03685 |
| 9 | best_party | 2 | paired | -0.18168 | -0.15061 |
| 9 | cost_aware | 2 | paired | -0.12942 | -0.06408 |
| 9 | diversity_selection | 2 | paired | -0.11201 | -0.03685 |
| 9 | dynamic_selection | 2 | paired | -0.10439 | -0.03345 |
| 9 | equal_weights | 2 | paired | -0.11201 | -0.03685 |
| 9 | exhaustive_selection | 2 | paired | -0.11201 | -0.03685 |
| 9 | forward_selection | 2 | paired | -0.11201 | -0.03685 |
| 9 | learned_weights | 2 | paired | -0.11423 | -0.03984 |
| 9 | stacking | 2 | paired | +0.00135 | -0.00178 |
| 9 | threshold | 2 | paired | -0.12942 | -0.06408 |
| 9 | top_k | 2 | paired | -0.11201 | -0.03685 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12729 | -0.05152 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01336 | -0.00843 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12298 | -0.05196 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.24031 | -0.14682 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11501 | -0.03922 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19149 | -0.13071 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15490 | -0.08288 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10732 | -0.03580 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0058 | 0.0270 | – | – | – |
| 2 | – | – | 16.5797 | 0.0541 | – | – | – |
| 3 | – | – | 6.8449 | – | backward_elimination 0.0499, best_party 0.0161, cost_aware 0.0314, diversity_selection 0.0521, dynamic_selection 0.0503, equal_weights 0.0635, exhaustive_selection 0.0483, forward_selection 0.0492, learned_weights 0.0466, stacking 0.0490, threshold 0.0166, top_k 0.0473 | – | – |
| 4 | – | – | 0.0054 | 0.0267 | – | – | – |
| 5 | – | – | 12.5057 | 0.0429 | – | – | – |
| 6 | – | – | 0.0054 | 0.0278 | – | – | – |
| 7 | – | – | 13.5985 | 0.0443 | – | – | – |
| 8 | – | – | 7.5368 | – | backward_elimination 0.0495, best_party 0.0164, cost_aware 0.0482, diversity_selection 0.0484, dynamic_selection 0.0492, equal_weights 0.0490, exhaustive_selection 0.0485, forward_selection 0.0485, learned_weights 0.0638, stacking 0.0490, threshold 0.0329, top_k 0.0483 | – | – |
| 9 | – | – | 7.7696 | – | backward_elimination 0.0506, best_party 0.0157, cost_aware 0.0329, diversity_selection 0.0474, dynamic_selection 0.0502, equal_weights 0.0483, exhaustive_selection 0.0475, forward_selection 0.0469, learned_weights 0.0463, stacking 0.0480, threshold 0.0317, top_k 0.0464 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
