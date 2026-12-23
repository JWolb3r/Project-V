# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 2 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 2 | credit-card-fraud | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85522 | 0.99939 |
| 2 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 2 | credit-card-fraud | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 2 | credit-card-fraud | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85522 | 0.99939 |
| 2 | credit-card-fraud | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 4 | credit-card-fraud | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 4 | credit-card-fraud | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 4 | credit-card-fraud | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 4 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 4 | credit-card-fraud | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 4 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 4 | credit-card-fraud | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 4 | credit-card-fraud | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 4 | credit-card-fraud | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 4 | credit-card-fraud | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88082 | 0.99947 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83040 | 0.99928 |
| 6 | credit-card-fraud | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83040 | 0.99928 |
| 6 | credit-card-fraud | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83040 | 0.99928 |
| 6 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 6 | credit-card-fraud | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83040 | 0.99928 |
| 6 | credit-card-fraud | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 6 | credit-card-fraud | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83040 | 0.99928 |
| 9 | credit-card-fraud | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84694 | 0.99935 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01750 | -0.00007 |
| 2 | backward_elimination | 7 | paired | -0.02051 | -0.00009 |
| 2 | best_party | 7 | paired | -0.02051 | -0.00009 |
| 2 | cost_aware | 7 | paired | -0.02051 | -0.00009 |
| 2 | diversity_selection | 7 | paired | -0.02051 | -0.00009 |
| 2 | dynamic_selection | 7 | paired | -0.06813 | -0.00021 |
| 2 | equal_weights | 7 | paired | -0.04311 | -0.00016 |
| 2 | exhaustive_selection | 7 | paired | -0.02051 | -0.00009 |
| 2 | forward_selection | 7 | paired | -0.02051 | -0.00009 |
| 2 | learned_weights | 7 | paired | -0.01942 | -0.00007 |
| 2 | stacking | 7 | paired | -0.02346 | -0.00007 |
| 2 | threshold | 7 | paired | -0.04311 | -0.00016 |
| 2 | top_k | 7 | paired | -0.02051 | -0.00009 |
| 4 | backward_elimination | 3 | paired | -0.01750 | -0.00007 |
| 4 | best_party | 3 | paired | -0.01750 | -0.00007 |
| 4 | cost_aware | 3 | paired | -0.01750 | -0.00007 |
| 4 | diversity_selection | 3 | paired | -0.01750 | -0.00007 |
| 4 | dynamic_selection | 3 | paired | -0.07417 | -0.00023 |
| 4 | equal_weights | 3 | paired | -0.04254 | -0.00014 |
| 4 | exhaustive_selection | 3 | paired | -0.01750 | -0.00007 |
| 4 | forward_selection | 3 | paired | -0.01750 | -0.00007 |
| 4 | learned_weights | 3 | paired | -0.01634 | -0.00005 |
| 4 | stacking | 3 | paired | -0.01320 | -0.00004 |
| 4 | threshold | 3 | paired | -0.01750 | -0.00007 |
| 4 | top_k | 3 | paired | -0.01750 | -0.00007 |
| 6 | backward_elimination | 5 | paired | -0.00328 | +0.00000 |
| 6 | best_party | 5 | paired | -0.06792 | -0.00026 |
| 6 | cost_aware | 5 | paired | -0.06792 | -0.00026 |
| 6 | diversity_selection | 5 | paired | -0.06792 | -0.00026 |
| 6 | dynamic_selection | 5 | paired | -0.02871 | -0.00009 |
| 6 | equal_weights | 5 | paired | -0.00328 | +0.00000 |
| 6 | exhaustive_selection | 5 | paired | -0.00328 | +0.00000 |
| 6 | forward_selection | 5 | paired | -0.06792 | -0.00026 |
| 6 | learned_weights | 5 | paired | -0.03406 | -0.00011 |
| 6 | stacking | 5 | paired | -0.00328 | +0.00000 |
| 6 | threshold | 5 | paired | -0.00328 | +0.00000 |
| 6 | top_k | 5 | paired | -0.00328 | +0.00000 |
| 8 | – | 5 | paired | -0.06792 | -0.00026 |
| 9 | – | 7 | paired | -0.05138 | -0.00019 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01376 | -0.00005 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02129 | -0.00008 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01376 | -0.00005 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05700 | -0.00018 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02964 | -0.00010 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01331 | -0.00004 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04560 | -0.00018 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02327 | -0.00008 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01376 | -0.00005 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03531 | -0.00014 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2760 | 38.2856 | – | 8146944 | – |
| 2 | – | – | 5.5880 | – | backward_elimination 42.3782, best_party 33.5206, cost_aware 31.9431, diversity_selection 31.2204, dynamic_selection 175.6769, equal_weights 158.7332, exhaustive_selection 19.3581, forward_selection 27.1628, learned_weights 133.7627, stacking 137.9390, threshold 170.7583, top_k 31.7721 | 10022912 | – |
| 3 | – | – | 0.6285 | 44.4798 | – | – | – |
| 4 | – | – | 5.6904 | – | backward_elimination 56.2343, best_party 51.4784, cost_aware 52.6764, diversity_selection 50.6896, dynamic_selection 187.1878, equal_weights 170.1505, exhaustive_selection 57.1509, forward_selection 50.6453, learned_weights 183.1787, stacking 172.3216, threshold 54.2548, top_k 51.1574 | 10211328 | – |
| 5 | – | – | 0.6347 | 43.0721 | – | – | – |
| 6 | – | – | 6.2654 | – | backward_elimination 198.5427, best_party 55.3342, cost_aware 61.5941, diversity_selection 63.2372, dynamic_selection 179.1617, equal_weights 185.7129, exhaustive_selection 194.6707, forward_selection 65.0008, learned_weights 183.0668, stacking 190.0898, threshold 200.2188, top_k 202.0171 | 9625600 | – |
| 7 | – | – | 0.6347 | 44.3981 | – | – | – |
| 8 | – | – | 0.3318 | 49.6571 | – | 9625600 | – |
| 9 | – | – | 0.2723 | 57.3189 | – | 9453568 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
