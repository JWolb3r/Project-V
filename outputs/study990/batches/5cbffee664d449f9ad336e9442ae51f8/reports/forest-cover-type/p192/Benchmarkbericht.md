# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71734 | 0.79669 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68813 | 0.75983 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71734 | 0.79669 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71734 | 0.79669 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70657 | 0.79857 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67588 | 0.79007 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71734 | 0.79669 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71734 | 0.79669 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71892 | 0.79203 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.76003 | 0.81398 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68813 | 0.75983 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71734 | 0.79669 |
| 4 | forest-cover-type | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53616 | 0.68396 |
| 5 | forest-cover-type | knn | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72402 | 0.81847 |
| 5 | forest-cover-type | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80371 |
| 5 | forest-cover-type | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80371 |
| 5 | forest-cover-type | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72402 | 0.81847 |
| 5 | forest-cover-type | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72275 | 0.82382 |
| 5 | forest-cover-type | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69183 | 0.80685 |
| 5 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72402 | 0.81847 |
| 5 | forest-cover-type | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72402 | 0.81847 |
| 5 | forest-cover-type | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71784 | 0.80791 |
| 5 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77451 | 0.83748 |
| 5 | forest-cover-type | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80371 |
| 5 | forest-cover-type | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72402 | 0.81847 |
| 6 | forest-cover-type | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70707 | 0.80371 |
| 7 | forest-cover-type | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50270 | 0.64131 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |
| 9 | forest-cover-type | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |
| 9 | forest-cover-type | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |
| 9 | forest-cover-type | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |
| 9 | forest-cover-type | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74229 | 0.83675 |
| 9 | forest-cover-type | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68734 | 0.81118 |
| 9 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |
| 9 | forest-cover-type | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |
| 9 | forest-cover-type | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74758 | 0.82926 |
| 9 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77702 | 0.84471 |
| 9 | forest-cover-type | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |
| 9 | forest-cover-type | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.74385 | 0.82770 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.14723 | -0.12353 |
| 3 | best_party | 2 | paired | -0.17643 | -0.16038 |
| 3 | cost_aware | 2 | paired | -0.14723 | -0.12353 |
| 3 | diversity_selection | 2 | paired | -0.14723 | -0.12353 |
| 3 | dynamic_selection | 2 | paired | -0.15800 | -0.12165 |
| 3 | equal_weights | 2 | paired | -0.18869 | -0.13014 |
| 3 | exhaustive_selection | 2 | paired | -0.14723 | -0.12353 |
| 3 | forward_selection | 2 | paired | -0.14723 | -0.12353 |
| 3 | learned_weights | 2 | paired | -0.14565 | -0.12819 |
| 3 | stacking | 2 | paired | -0.10454 | -0.10624 |
| 3 | threshold | 2 | paired | -0.17643 | -0.16038 |
| 3 | top_k | 2 | paired | -0.14723 | -0.12353 |
| 4 | – | 2 | paired | -0.32841 | -0.23626 |
| 5 | backward_elimination | 8 | paired | -0.14230 | -0.10224 |
| 5 | best_party | 8 | paired | -0.15926 | -0.11701 |
| 5 | cost_aware | 8 | paired | -0.15926 | -0.11701 |
| 5 | diversity_selection | 8 | paired | -0.14230 | -0.10224 |
| 5 | dynamic_selection | 8 | paired | -0.14358 | -0.09690 |
| 5 | equal_weights | 8 | paired | -0.17449 | -0.11387 |
| 5 | exhaustive_selection | 8 | paired | -0.14230 | -0.10224 |
| 5 | forward_selection | 8 | paired | -0.14230 | -0.10224 |
| 5 | learned_weights | 8 | paired | -0.14848 | -0.11281 |
| 5 | stacking | 8 | paired | -0.09181 | -0.08323 |
| 5 | threshold | 8 | paired | -0.15926 | -0.11701 |
| 5 | top_k | 8 | paired | -0.14230 | -0.10224 |
| 6 | – | 8 | paired | -0.15926 | -0.11701 |
| 7 | – | 1 | paired | -0.36192 | -0.28077 |
| 9 | backward_elimination | 1 | paired | -0.12078 | -0.09438 |
| 9 | best_party | 1 | paired | -0.12078 | -0.09438 |
| 9 | cost_aware | 1 | paired | -0.12078 | -0.09438 |
| 9 | diversity_selection | 1 | paired | -0.12078 | -0.09438 |
| 9 | dynamic_selection | 1 | paired | -0.12234 | -0.08532 |
| 9 | equal_weights | 1 | paired | -0.17729 | -0.11089 |
| 9 | exhaustive_selection | 1 | paired | -0.12078 | -0.09438 |
| 9 | forward_selection | 1 | paired | -0.12078 | -0.09438 |
| 9 | learned_weights | 1 | paired | -0.11705 | -0.09282 |
| 9 | stacking | 1 | paired | -0.08761 | -0.07736 |
| 9 | threshold | 1 | paired | -0.12078 | -0.09438 |
| 9 | top_k | 1 | paired | -0.12078 | -0.09438 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13706 | -0.11127 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15216 | -0.12392 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14242 | -0.11164 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14130 | -0.10129 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15216 | -0.12392 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18016 | -0.11830 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09466 | -0.08894 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28320 | -0.21135 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.8934 | 280.6429 | – | – | – |
| 2 | – | – | 1.4860 | 221.4686 | – | – | – |
| 3 | – | – | 2.5931 | – | backward_elimination 362.2034, best_party 173.4756, cost_aware 383.5881, diversity_selection 393.5823, dynamic_selection 578.9710, equal_weights 579.6465, exhaustive_selection 388.7078, forward_selection 390.0409, learned_weights 589.3219, stacking 574.3783, threshold 207.3379, top_k 374.3906 | 20733952 | – |
| 4 | – | – | 0.2505 | 138.3322 | – | 13619200 | – |
| 5 | – | – | 2.7333 | – | backward_elimination 364.1682, best_party 183.3337, cost_aware 193.8933, diversity_selection 390.7817, dynamic_selection 578.1707, equal_weights 576.1535, exhaustive_selection 386.8563, forward_selection 388.6239, learned_weights 593.1340, stacking 578.4168, threshold 199.8820, top_k 382.7202 | 18698240 | – |
| 6 | – | – | 0.2464 | 139.4270 | – | 15781888 | – |
| 7 | – | – | 0.3903 | 143.2351 | – | 15011840 | – |
| 8 | – | – | 1.7047 | 254.5346 | – | – | – |
| 9 | – | – | 2.4627 | – | backward_elimination 190.5875, best_party 191.2819, cost_aware 193.7830, diversity_selection 196.3178, dynamic_selection 510.2100, equal_weights 601.2095, exhaustive_selection 195.1272, forward_selection 195.2048, learned_weights 586.2618, stacking 579.1347, threshold 197.0695, top_k 200.0935 | 20357120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
