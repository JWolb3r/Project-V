# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 2 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 3 | credit-card-fraud | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89085 | 0.99949 |
| 4 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.74978 | 0.99912 |
| 5 | credit-card-fraud | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.74978 | 0.99912 |
| 5 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 5 | credit-card-fraud | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 5 | credit-card-fraud | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 8 | credit-card-fraud | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88697 | 0.99951 |
| 8 | credit-card-fraud | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 8 | credit-card-fraud | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88004 | 0.99949 |
| 8 | credit-card-fraud | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86571 | 0.99942 |
| 9 | credit-card-fraud | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64745 | 0.99891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.00747 | -0.00005 |
| 2 | best_party | 4 | paired | -0.00747 | -0.00005 |
| 2 | cost_aware | 4 | paired | -0.00747 | -0.00005 |
| 2 | diversity_selection | 4 | paired | -0.00747 | -0.00005 |
| 2 | dynamic_selection | 4 | paired | -0.01829 | -0.00005 |
| 2 | equal_weights | 4 | paired | -0.01829 | -0.00005 |
| 2 | exhaustive_selection | 4 | paired | -0.00747 | -0.00005 |
| 2 | forward_selection | 4 | paired | -0.00747 | -0.00005 |
| 2 | learned_weights | 4 | paired | -0.00747 | -0.00005 |
| 2 | stacking | 4 | paired | -0.02346 | -0.00007 |
| 2 | threshold | 4 | paired | -0.01829 | -0.00005 |
| 2 | top_k | 4 | paired | -0.00747 | -0.00005 |
| 3 | – | 4 | paired | -0.00747 | -0.00005 |
| 5 | backward_elimination | 1 | paired | +0.00156 | +0.00000 |
| 5 | best_party | 1 | paired | +0.00156 | +0.00000 |
| 5 | cost_aware | 1 | paired | +0.00156 | +0.00000 |
| 5 | diversity_selection | 1 | paired | +0.00156 | +0.00000 |
| 5 | dynamic_selection | 1 | paired | -0.14854 | -0.00042 |
| 5 | equal_weights | 1 | paired | -0.14854 | -0.00042 |
| 5 | exhaustive_selection | 1 | paired | +0.00156 | +0.00000 |
| 5 | forward_selection | 1 | paired | +0.00156 | +0.00000 |
| 5 | learned_weights | 1 | paired | +0.00156 | +0.00000 |
| 5 | stacking | 1 | paired | -0.03261 | -0.00012 |
| 5 | threshold | 1 | paired | +0.00156 | +0.00000 |
| 5 | top_k | 1 | paired | +0.00156 | +0.00000 |
| 7 | – | 6 | paired | -0.03261 | -0.00012 |
| 8 | backward_elimination | 6 | paired | -0.03261 | -0.00012 |
| 8 | best_party | 6 | paired | -0.03261 | -0.00012 |
| 8 | cost_aware | 6 | paired | -0.03261 | -0.00012 |
| 8 | diversity_selection | 6 | paired | -0.03261 | -0.00012 |
| 8 | dynamic_selection | 6 | paired | -0.01829 | -0.00005 |
| 8 | equal_weights | 6 | paired | -0.01829 | -0.00005 |
| 8 | exhaustive_selection | 6 | paired | -0.03261 | -0.00012 |
| 8 | forward_selection | 6 | paired | -0.03261 | -0.00012 |
| 8 | learned_weights | 6 | paired | -0.01135 | -0.00004 |
| 8 | stacking | 6 | paired | -0.04502 | -0.00014 |
| 8 | threshold | 6 | paired | -0.01829 | -0.00005 |
| 8 | top_k | 6 | paired | -0.03261 | -0.00012 |
| 9 | – | 1 | paired | -0.25087 | -0.00063 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06170 | -0.00018 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03370 | -0.00011 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01167 | -0.00004 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01284 | -0.00006 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00575 | -0.00003 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09699 | -0.00027 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06170 | -0.00018 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5803 | 51.1637 | – | – | – |
| 2 | – | – | 6.1877 | – | backward_elimination 192.8135, best_party 241.1519, cost_aware 244.9885, diversity_selection 245.6062, dynamic_selection 360.0617, equal_weights 375.2750, exhaustive_selection 237.4643, forward_selection 251.3312, learned_weights 377.9086, stacking 373.1820, threshold 384.8473, top_k 240.1230 | 10182656 | – |
| 3 | – | – | 0.5323 | 208.6589 | – | 9535488 | – |
| 4 | – | – | 0.6549 | 54.0906 | – | – | – |
| 5 | – | – | 6.6593 | – | backward_elimination 98.4947, best_party 97.3236, cost_aware 90.5978, diversity_selection 115.7123, dynamic_selection 323.6909, equal_weights 317.5645, exhaustive_selection 122.9999, forward_selection 130.4481, learned_weights 332.5903, stacking 322.2606, threshold 121.4101, top_k 121.8887 | 9949184 | – |
| 6 | – | – | 0.6700 | 45.9399 | – | – | – |
| 7 | – | – | 0.4513 | 144.5108 | – | 9351168 | – |
| 8 | – | – | 5.9861 | – | backward_elimination 154.9514, best_party 161.4990, cost_aware 157.6587, diversity_selection 162.5721, dynamic_selection 377.7986, equal_weights 382.9478, exhaustive_selection 168.4781, forward_selection 157.7987, learned_weights 424.0462, stacking 412.6397, threshold 447.1655, top_k 194.9661 | 9850880 | – |
| 9 | – | – | 0.3991 | 170.1795 | – | 6660096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
