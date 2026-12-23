# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 2 | credit-card-fraud | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 2 | credit-card-fraud | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 2 | credit-card-fraud | knn | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 3 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74220 | 0.99910 |
| 4 | credit-card-fraud | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77864 | 0.99919 |
| 4 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 4 | credit-card-fraud | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 4 | credit-card-fraud | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81514 | 0.99928 |
| 4 | credit-card-fraud | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89540 | 0.99951 |
| 5 | credit-card-fraud | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65656 | 0.99877 |
| 6 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 8 | credit-card-fraud | knn | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84867 | 0.99932 |
| 8 | credit-card-fraud | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84867 | 0.99932 |
| 8 | credit-card-fraud | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84867 | 0.99932 |
| 8 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73447 | 0.99909 |
| 8 | credit-card-fraud | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 8 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84867 | 0.99932 |
| 8 | credit-card-fraud | knn | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86051 | 0.99940 |
| 8 | credit-card-fraud | knn | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86051 | 0.99940 |
| 8 | credit-card-fraud | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 9 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00292 | -0.00004 |
| 2 | backward_elimination | 6 | paired | -0.06813 | -0.00021 |
| 2 | best_party | 6 | paired | -0.00586 | -0.00005 |
| 2 | cost_aware | 6 | paired | -0.00586 | -0.00005 |
| 2 | diversity_selection | 6 | paired | -0.00586 | -0.00005 |
| 2 | dynamic_selection | 6 | paired | -0.07417 | -0.00023 |
| 2 | equal_weights | 6 | paired | -0.06813 | -0.00021 |
| 2 | exhaustive_selection | 6 | paired | -0.00586 | -0.00005 |
| 2 | forward_selection | 6 | paired | -0.00586 | -0.00005 |
| 2 | learned_weights | 6 | paired | -0.00644 | -0.00002 |
| 2 | stacking | 6 | paired | -0.01634 | -0.00005 |
| 2 | threshold | 6 | paired | -0.02346 | -0.00007 |
| 2 | top_k | 6 | paired | -0.00586 | -0.00005 |
| 4 | backward_elimination | 9 | paired | -0.00292 | -0.00004 |
| 4 | best_party | 9 | paired | -0.00292 | -0.00004 |
| 4 | cost_aware | 9 | paired | -0.00292 | -0.00004 |
| 4 | diversity_selection | 9 | paired | -0.00292 | -0.00004 |
| 4 | dynamic_selection | 9 | paired | -0.15612 | -0.00044 |
| 4 | equal_weights | 9 | paired | -0.11968 | -0.00035 |
| 4 | exhaustive_selection | 9 | paired | -0.00292 | -0.00004 |
| 4 | forward_selection | 9 | paired | -0.00292 | -0.00004 |
| 4 | learned_weights | 9 | paired | -0.00292 | -0.00004 |
| 4 | stacking | 9 | paired | -0.02346 | -0.00007 |
| 4 | threshold | 9 | paired | -0.08319 | -0.00026 |
| 4 | top_k | 9 | paired | -0.00292 | -0.00004 |
| 5 | – | 3 | paired | -0.24177 | -0.00077 |
| 7 | – | 6 | paired | -0.00586 | -0.00005 |
| 8 | backward_elimination | 3 | paired | -0.04254 | -0.00014 |
| 8 | best_party | 3 | paired | -0.04966 | -0.00023 |
| 8 | cost_aware | 3 | paired | -0.04966 | -0.00023 |
| 8 | diversity_selection | 3 | paired | -0.04966 | -0.00023 |
| 8 | dynamic_selection | 3 | paired | -0.16386 | -0.00046 |
| 8 | equal_weights | 3 | paired | -0.08658 | -0.00026 |
| 8 | exhaustive_selection | 3 | paired | -0.04254 | -0.00014 |
| 8 | forward_selection | 3 | paired | -0.04966 | -0.00023 |
| 8 | learned_weights | 3 | paired | -0.03782 | -0.00014 |
| 8 | stacking | 3 | paired | -0.03782 | -0.00014 |
| 8 | threshold | 3 | paired | -0.04254 | -0.00014 |
| 8 | top_k | 3 | paired | -0.04254 | -0.00014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02587 | -0.00009 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01711 | -0.00008 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13138 | -0.00037 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01711 | -0.00008 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09146 | -0.00028 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03787 | -0.00013 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01573 | -0.00006 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08352 | -0.00029 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01948 | -0.00011 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04973 | -0.00016 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2193 | 5.0830 | – | 5963776 | – |
| 2 | – | – | 7.4337 | – | backward_elimination 24.5898, best_party 7.0077, cost_aware 6.8907, diversity_selection 6.5571, dynamic_selection 23.0264, equal_weights 23.8758, exhaustive_selection 6.4503, forward_selection 7.5602, learned_weights 26.6386, stacking 24.9135, threshold 12.8438, top_k 7.3787 | 9965568 | – |
| 3 | – | – | 0.6575 | 44.8509 | – | – | – |
| 4 | – | – | 6.7168 | – | backward_elimination 5.9625, best_party 5.6494, cost_aware 5.5797, diversity_selection 5.7583, dynamic_selection 28.0613, equal_weights 27.4361, exhaustive_selection 5.9735, forward_selection 6.3373, learned_weights 54.3223, stacking 43.6689, threshold 15.4511, top_k 8.7116 | 9248768 | – |
| 5 | – | – | 0.2532 | 5.6427 | – | 8122368 | – |
| 6 | – | – | 0.5376 | 48.5400 | – | – | – |
| 7 | – | – | 0.1820 | 6.5303 | – | 9547776 | – |
| 8 | – | – | 6.8829 | – | backward_elimination 22.3391, best_party 12.6876, cost_aware 12.8840, diversity_selection 9.3285, dynamic_selection 44.0028, equal_weights 45.2545, exhaustive_selection 24.2642, forward_selection 11.1290, learned_weights 42.6040, stacking 43.3203, threshold 23.9465, top_k 19.0020 | 9781248 | – |
| 9 | – | – | 0.6384 | 43.8218 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
