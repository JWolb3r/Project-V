# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32723 | 0.56315 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32723 | 0.56315 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32723 | 0.56315 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32723 | 0.56315 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25326 | 0.54992 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25374 | 0.54992 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32723 | 0.56315 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32723 | 0.56315 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30875 | 0.56290 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37983 | 0.58146 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29937 | 0.55965 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32723 | 0.56315 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24788 | 0.54405 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25145 | 0.54899 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24996 | 0.54820 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30615 | 0.56589 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38490 | 0.58343 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32842 | 0.56776 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28531 | 0.54698 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24575 | 0.54394 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24437 | 0.54335 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31510 | 0.56415 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38397 | 0.58206 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32676 | 0.56528 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28696 | 0.55244 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.03983 | -0.01441 |
| 1 | best_party | 3 | paired | -0.03983 | -0.01441 |
| 1 | cost_aware | 3 | paired | -0.03983 | -0.01441 |
| 1 | diversity_selection | 3 | paired | -0.03983 | -0.01441 |
| 1 | dynamic_selection | 3 | paired | -0.11380 | -0.02764 |
| 1 | equal_weights | 3 | paired | -0.11332 | -0.02764 |
| 1 | exhaustive_selection | 3 | paired | -0.03983 | -0.01441 |
| 1 | forward_selection | 3 | paired | -0.03983 | -0.01441 |
| 1 | learned_weights | 3 | paired | -0.05831 | -0.01466 |
| 1 | stacking | 3 | paired | +0.01277 | +0.00390 |
| 1 | threshold | 3 | paired | -0.06769 | -0.01792 |
| 1 | top_k | 3 | paired | -0.03983 | -0.01441 |
| 2 | – | 3 | paired | -0.11918 | -0.03351 |
| 4 | backward_elimination | 9 | paired | -0.03448 | -0.01365 |
| 4 | best_party | 9 | paired | -0.03448 | -0.01365 |
| 4 | cost_aware | 9 | paired | -0.03448 | -0.01365 |
| 4 | diversity_selection | 9 | paired | -0.03448 | -0.01365 |
| 4 | dynamic_selection | 9 | paired | -0.11145 | -0.03242 |
| 4 | equal_weights | 9 | paired | -0.11295 | -0.03320 |
| 4 | exhaustive_selection | 9 | paired | -0.03448 | -0.01365 |
| 4 | forward_selection | 9 | paired | -0.03448 | -0.01365 |
| 4 | learned_weights | 9 | paired | -0.05675 | -0.01552 |
| 4 | stacking | 9 | paired | +0.02199 | +0.00202 |
| 4 | threshold | 9 | paired | -0.03448 | -0.01365 |
| 4 | top_k | 9 | paired | -0.03448 | -0.01365 |
| 5 | – | 8 | paired | -0.08121 | -0.03323 |
| 6 | backward_elimination | 8 | paired | -0.03976 | -0.01492 |
| 6 | best_party | 8 | paired | -0.03976 | -0.01492 |
| 6 | cost_aware | 8 | paired | -0.03976 | -0.01492 |
| 6 | diversity_selection | 8 | paired | -0.03976 | -0.01492 |
| 6 | dynamic_selection | 8 | paired | -0.12077 | -0.03626 |
| 6 | equal_weights | 8 | paired | -0.12215 | -0.03685 |
| 6 | exhaustive_selection | 8 | paired | -0.03976 | -0.01492 |
| 6 | forward_selection | 8 | paired | -0.03976 | -0.01492 |
| 6 | learned_weights | 8 | paired | -0.05142 | -0.01605 |
| 6 | stacking | 8 | paired | +0.01744 | +0.00186 |
| 6 | threshold | 8 | paired | -0.03976 | -0.01492 |
| 6 | top_k | 8 | paired | -0.03976 | -0.01492 |
| 7 | – | 9 | paired | -0.07595 | -0.02897 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09211 | -0.03190 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03803 | -0.01433 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03803 | -0.01433 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03803 | -0.01433 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03803 | -0.01433 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03803 | -0.01433 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03803 | -0.01433 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03803 | -0.01433 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11534 | -0.03210 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01740 | +0.00259 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05550 | -0.01541 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04731 | -0.01550 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11614 | -0.03256 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.5737 | – | backward_elimination 0.1631, best_party 0.1583, cost_aware 0.1593, diversity_selection 0.1394, dynamic_selection 0.8049, equal_weights 0.8104, exhaustive_selection 0.1551, forward_selection 0.1405, learned_weights 0.7776, stacking 0.6986, threshold 0.2712, top_k 0.1315 | – | – |
| 2 | – | – | 0.0098 | 0.1355 | – | – | – |
| 3 | – | – | 17.3362 | 0.2976 | – | – | – |
| 4 | – | – | 19.6765 | – | backward_elimination 0.1605, best_party 0.1487, cost_aware 0.1493, diversity_selection 0.1501, dynamic_selection 0.7292, equal_weights 0.7132, exhaustive_selection 0.1502, forward_selection 0.1541, learned_weights 0.7041, stacking 0.7301, threshold 0.1646, top_k 0.1755 | – | – |
| 5 | – | – | 0.0106 | 0.1300 | – | – | – |
| 6 | – | – | 12.0183 | – | backward_elimination 0.1744, best_party 0.1651, cost_aware 0.1640, diversity_selection 0.1698, dynamic_selection 0.8309, equal_weights 0.8027, exhaustive_selection 0.1645, forward_selection 0.1633, learned_weights 0.7897, stacking 0.7736, threshold 0.1624, top_k 0.1575 | – | – |
| 7 | – | – | 0.0144 | 0.1877 | – | – | – |
| 8 | – | – | 15.1825 | 0.1933 | – | – | – |
| 9 | – | – | 18.8625 | 0.2713 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
