# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72402 | 0.81847 |
| 2 | forest-cover-type | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80371 |
| 2 | forest-cover-type | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80371 |
| 2 | forest-cover-type | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72402 | 0.81847 |
| 2 | forest-cover-type | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72275 | 0.82382 |
| 2 | forest-cover-type | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69183 | 0.80685 |
| 2 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72402 | 0.81847 |
| 2 | forest-cover-type | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72402 | 0.81847 |
| 2 | forest-cover-type | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71784 | 0.80791 |
| 2 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77451 | 0.83748 |
| 2 | forest-cover-type | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80371 |
| 2 | forest-cover-type | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72402 | 0.81847 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71734 | 0.79669 |
| 4 | forest-cover-type | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68813 | 0.75983 |
| 4 | forest-cover-type | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71734 | 0.79669 |
| 4 | forest-cover-type | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71734 | 0.79669 |
| 4 | forest-cover-type | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70657 | 0.79857 |
| 4 | forest-cover-type | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67588 | 0.79007 |
| 4 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71734 | 0.79669 |
| 4 | forest-cover-type | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71734 | 0.79669 |
| 4 | forest-cover-type | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71892 | 0.79203 |
| 4 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76003 | 0.81398 |
| 4 | forest-cover-type | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68813 | 0.75983 |
| 4 | forest-cover-type | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71734 | 0.79669 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80371 |
| 6 | forest-cover-type | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50270 | 0.64131 |
| 7 | forest-cover-type | knn | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 7 | forest-cover-type | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 7 | forest-cover-type | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 7 | forest-cover-type | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 7 | forest-cover-type | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74229 | 0.83675 |
| 7 | forest-cover-type | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68734 | 0.81118 |
| 7 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 7 | forest-cover-type | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 7 | forest-cover-type | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74758 | 0.82926 |
| 7 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77702 | 0.84471 |
| 7 | forest-cover-type | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 7 | forest-cover-type | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74385 | 0.82770 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53616 | 0.68396 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.14230 | -0.10224 |
| 2 | best_party | 8 | paired | -0.15926 | -0.11701 |
| 2 | cost_aware | 8 | paired | -0.15926 | -0.11701 |
| 2 | diversity_selection | 8 | paired | -0.14230 | -0.10224 |
| 2 | dynamic_selection | 8 | paired | -0.14358 | -0.09690 |
| 2 | equal_weights | 8 | paired | -0.17449 | -0.11387 |
| 2 | exhaustive_selection | 8 | paired | -0.14230 | -0.10224 |
| 2 | forward_selection | 8 | paired | -0.14230 | -0.10224 |
| 2 | learned_weights | 8 | paired | -0.14848 | -0.11281 |
| 2 | stacking | 8 | paired | -0.09181 | -0.08323 |
| 2 | threshold | 8 | paired | -0.15926 | -0.11701 |
| 2 | top_k | 8 | paired | -0.14230 | -0.10224 |
| 4 | backward_elimination | 3 | paired | -0.14723 | -0.12353 |
| 4 | best_party | 3 | paired | -0.17643 | -0.16038 |
| 4 | cost_aware | 3 | paired | -0.14723 | -0.12353 |
| 4 | diversity_selection | 3 | paired | -0.14723 | -0.12353 |
| 4 | dynamic_selection | 3 | paired | -0.15800 | -0.12165 |
| 4 | equal_weights | 3 | paired | -0.18869 | -0.13014 |
| 4 | exhaustive_selection | 3 | paired | -0.14723 | -0.12353 |
| 4 | forward_selection | 3 | paired | -0.14723 | -0.12353 |
| 4 | learned_weights | 3 | paired | -0.14565 | -0.12819 |
| 4 | stacking | 3 | paired | -0.10454 | -0.10624 |
| 4 | threshold | 3 | paired | -0.17643 | -0.16038 |
| 4 | top_k | 3 | paired | -0.14723 | -0.12353 |
| 5 | – | 8 | paired | -0.15926 | -0.11701 |
| 6 | – | 1 | paired | -0.36192 | -0.28077 |
| 7 | backward_elimination | 1 | paired | -0.12078 | -0.09438 |
| 7 | best_party | 1 | paired | -0.12078 | -0.09438 |
| 7 | cost_aware | 1 | paired | -0.12078 | -0.09438 |
| 7 | diversity_selection | 1 | paired | -0.12078 | -0.09438 |
| 7 | dynamic_selection | 1 | paired | -0.12234 | -0.08532 |
| 7 | equal_weights | 1 | paired | -0.17729 | -0.11089 |
| 7 | exhaustive_selection | 1 | paired | -0.12078 | -0.09438 |
| 7 | forward_selection | 1 | paired | -0.12078 | -0.09438 |
| 7 | learned_weights | 1 | paired | -0.11705 | -0.09282 |
| 7 | stacking | 1 | paired | -0.08761 | -0.07736 |
| 7 | threshold | 1 | paired | -0.12078 | -0.09438 |
| 7 | top_k | 1 | paired | -0.12078 | -0.09438 |
| 9 | – | 3 | paired | -0.32841 | -0.23626 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15216 | -0.12392 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15216 | -0.12392 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09466 | -0.08894 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13706 | -0.11127 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.28320 | -0.21135 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14242 | -0.11164 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14130 | -0.10129 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13677 | -0.10672 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18016 | -0.11830 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6499 | 291.9808 | – | – | – |
| 2 | – | – | 2.6437 | – | backward_elimination 381.5275, best_party 181.8679, cost_aware 196.0815, diversity_selection 373.4221, dynamic_selection 560.7019, equal_weights 568.5727, exhaustive_selection 373.5563, forward_selection 360.6965, learned_weights 562.5825, stacking 556.8142, threshold 177.6330, top_k 364.8560 | 17870848 | – |
| 3 | – | – | 1.4857 | 220.3770 | – | – | – |
| 4 | – | – | 2.5686 | – | backward_elimination 385.7408, best_party 177.5151, cost_aware 373.3529, diversity_selection 387.1316, dynamic_selection 577.3326, equal_weights 570.1543, exhaustive_selection 372.1692, forward_selection 377.9960, learned_weights 551.8482, stacking 558.2154, threshold 196.5666, top_k 372.1287 | 20615168 | – |
| 5 | – | – | 0.2429 | 136.9960 | – | 14344192 | – |
| 6 | – | – | 0.2282 | 179.7796 | – | 15142912 | – |
| 7 | – | – | 2.5444 | – | backward_elimination 171.8351, best_party 194.6457, cost_aware 194.7714, diversity_selection 177.7518, dynamic_selection 573.6909, equal_weights 470.5577, exhaustive_selection 181.4327, forward_selection 179.1654, learned_weights 575.7044, stacking 564.0429, threshold 174.0693, top_k 179.3177 | 18153472 | – |
| 8 | – | – | 1.6058 | 231.2557 | – | – | – |
| 9 | – | – | 0.2547 | 136.8560 | – | 16347136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
