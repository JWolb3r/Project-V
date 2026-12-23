# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.90589 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88713 | 0.89640 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88713 | 0.89640 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89262 | 0.90224 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88939 | 0.89868 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89636 | 0.90589 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88108 | 0.89021 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88108 | 0.89021 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88769 | 0.89694 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89383 | 0.90320 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88619 | 0.89531 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88713 | 0.89640 |
| 2 | unsw-nb15-binary | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87213 | 0.88213 |
| 3 | unsw-nb15-binary | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88040 | 0.89142 |
| 4 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87476 | 0.88399 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87213 | 0.88213 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87476 | 0.88399 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88147 | 0.89100 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87969 | 0.88952 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87697 | 0.88679 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87476 | 0.88399 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87476 | 0.88399 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87367 | 0.88335 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87253 | 0.88172 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87356 | 0.88324 |
| 5 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87476 | 0.88399 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85510 | 0.86423 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82033 | 0.82981 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82033 | 0.82981 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85510 | 0.86423 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87951 | 0.88987 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85151 | 0.86093 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85510 | 0.86423 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85510 | 0.86423 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84179 | 0.85171 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.88363 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87995 | 0.89025 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87653 | 0.88622 |
| 7 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 8 | unsw-nb15-binary | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82033 | 0.82981 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.02332 | +0.02444 |
| 1 | best_party | 9 | paired | +0.01410 | +0.01495 |
| 1 | cost_aware | 9 | paired | +0.01410 | +0.01495 |
| 1 | diversity_selection | 9 | paired | +0.01959 | +0.02079 |
| 1 | dynamic_selection | 9 | paired | +0.01636 | +0.01723 |
| 1 | equal_weights | 9 | paired | +0.02332 | +0.02444 |
| 1 | exhaustive_selection | 9 | paired | +0.00805 | +0.00877 |
| 1 | forward_selection | 9 | paired | +0.00805 | +0.00877 |
| 1 | learned_weights | 9 | paired | +0.01466 | +0.01550 |
| 1 | stacking | 9 | paired | +0.02080 | +0.02175 |
| 1 | threshold | 9 | paired | +0.01315 | +0.01386 |
| 1 | top_k | 9 | paired | +0.01410 | +0.01495 |
| 2 | – | 7 | paired | -0.00481 | -0.00336 |
| 3 | – | 9 | paired | +0.00737 | +0.00997 |
| 5 | backward_elimination | 7 | paired | -0.00218 | -0.00151 |
| 5 | best_party | 7 | paired | -0.00481 | -0.00336 |
| 5 | cost_aware | 7 | paired | -0.00218 | -0.00151 |
| 5 | diversity_selection | 7 | paired | +0.00453 | +0.00551 |
| 5 | dynamic_selection | 7 | paired | +0.00275 | +0.00403 |
| 5 | equal_weights | 7 | paired | +0.00003 | +0.00130 |
| 5 | exhaustive_selection | 7 | paired | -0.00218 | -0.00151 |
| 5 | forward_selection | 7 | paired | -0.00218 | -0.00151 |
| 5 | learned_weights | 7 | paired | -0.00327 | -0.00214 |
| 5 | stacking | 7 | paired | -0.00441 | -0.00377 |
| 5 | threshold | 7 | paired | -0.00338 | -0.00225 |
| 5 | top_k | 7 | paired | -0.00218 | -0.00151 |
| 6 | backward_elimination | 4 | paired | -0.02432 | -0.02377 |
| 6 | best_party | 4 | paired | -0.05908 | -0.05820 |
| 6 | cost_aware | 4 | paired | -0.05908 | -0.05820 |
| 6 | diversity_selection | 4 | paired | -0.02432 | -0.02377 |
| 6 | dynamic_selection | 4 | paired | +0.00009 | +0.00186 |
| 6 | equal_weights | 4 | paired | -0.02791 | -0.02707 |
| 6 | exhaustive_selection | 4 | paired | -0.02432 | -0.02377 |
| 6 | forward_selection | 4 | paired | -0.02432 | -0.02377 |
| 6 | learned_weights | 4 | paired | -0.03762 | -0.03629 |
| 6 | stacking | 4 | paired | -0.00552 | -0.00437 |
| 6 | threshold | 4 | paired | +0.00054 | +0.00225 |
| 6 | top_k | 4 | paired | -0.00289 | -0.00179 |
| 8 | – | 4 | paired | -0.05908 | -0.05820 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00362 | +0.00454 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00615 | -0.00550 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00007 | +0.00084 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00301 | +0.00389 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01572 | -0.01492 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01884 | -0.01720 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00875 | -0.00765 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00640 | +0.00771 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01660 | -0.01554 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00152 | -0.00044 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00615 | -0.00550 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00344 | +0.00462 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00106 | -0.00028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 369.3898 | – | backward_elimination 3.6219, best_party 1.2105, cost_aware 1.3891, diversity_selection 2.3867, dynamic_selection 3.5285, equal_weights 3.1071, exhaustive_selection 1.8231, forward_selection 1.8867, learned_weights 4.0843, stacking 4.4343, threshold 2.7871, top_k 1.2933 | 26238976 | – |
| 2 | – | – | 0.0639 | 0.9770 | – | 2207744 | – |
| 3 | – | – | 0.0527 | 0.6408 | – | 4038656 | – |
| 4 | – | – | 177.1786 | 2.4117 | – | – | – |
| 5 | – | – | 513.1211 | – | backward_elimination 1.6018, best_party 0.7728, cost_aware 1.0556, diversity_selection 1.7261, dynamic_selection 3.4415, equal_weights 4.7801, exhaustive_selection 1.3370, forward_selection 0.6184, learned_weights 4.0973, stacking 4.9357, threshold 2.9083, top_k 1.1973 | 23396352 | – |
| 6 | – | – | 425.8698 | – | backward_elimination 1.7172, best_party 0.3699, cost_aware 0.5602, diversity_selection 1.7712, dynamic_selection 5.0229, equal_weights 3.8468, exhaustive_selection 1.3450, forward_selection 1.3879, learned_weights 4.0432, stacking 4.0463, threshold 3.4307, top_k 1.8978 | 24621056 | – |
| 7 | – | – | 166.4433 | 1.8345 | – | – | – |
| 8 | – | – | 0.0568 | 0.8010 | – | 2744320 | – |
| 9 | – | – | 160.1815 | 2.3509 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
