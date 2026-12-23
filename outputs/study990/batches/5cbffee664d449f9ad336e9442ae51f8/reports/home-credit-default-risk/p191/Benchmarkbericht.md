# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49220 | 0.91324 |
| 3 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50961 | 0.91287 |
| 3 | home-credit-default-risk | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50961 | 0.91287 |
| 3 | home-credit-default-risk | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50961 | 0.91287 |
| 3 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50961 | 0.91287 |
| 3 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50961 | 0.91287 |
| 3 | home-credit-default-risk | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50961 | 0.91287 |
| 3 | home-credit-default-risk | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48015 | 0.91919 |
| 3 | home-credit-default-risk | knn | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 3 | home-credit-default-risk | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50961 | 0.91287 |
| 4 | home-credit-default-risk | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48993 | 0.91331 |
| 5 | home-credit-default-risk | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49065 | 0.91374 |
| 6 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50078 | 0.91280 |
| 6 | home-credit-default-risk | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50078 | 0.91280 |
| 6 | home-credit-default-risk | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50078 | 0.91280 |
| 6 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50078 | 0.91280 |
| 6 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47912 | 0.91909 |
| 6 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50078 | 0.91280 |
| 6 | home-credit-default-risk | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50078 | 0.91280 |
| 6 | home-credit-default-risk | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47912 | 0.91909 |
| 6 | home-credit-default-risk | knn | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47912 | 0.91909 |
| 6 | home-credit-default-risk | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50078 | 0.91280 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |
| 9 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50450 | 0.91404 |
| 9 | home-credit-default-risk | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50450 | 0.91404 |
| 9 | home-credit-default-risk | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50450 | 0.91404 |
| 9 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50450 | 0.91404 |
| 9 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47996 | 0.91924 |
| 9 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50450 | 0.91404 |
| 9 | home-credit-default-risk | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50450 | 0.91404 |
| 9 | home-credit-default-risk | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47994 | 0.91916 |
| 9 | home-credit-default-risk | knn | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47996 | 0.91924 |
| 9 | home-credit-default-risk | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50450 | 0.91404 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.00869 | -0.00010 |
| 3 | backward_elimination | 7 | paired | +0.00871 | -0.00047 |
| 3 | best_party | 7 | paired | +0.00871 | -0.00047 |
| 3 | cost_aware | 7 | paired | +0.00871 | -0.00047 |
| 3 | diversity_selection | 7 | paired | +0.00871 | -0.00047 |
| 3 | dynamic_selection | 7 | paired | -0.02173 | +0.00593 |
| 3 | equal_weights | 7 | paired | -0.02073 | +0.00593 |
| 3 | exhaustive_selection | 7 | paired | +0.00871 | -0.00047 |
| 3 | forward_selection | 7 | paired | +0.00871 | -0.00047 |
| 3 | learned_weights | 7 | paired | -0.02075 | +0.00585 |
| 3 | stacking | 7 | paired | -0.02172 | +0.00595 |
| 3 | threshold | 7 | paired | -0.02073 | +0.00593 |
| 3 | top_k | 7 | paired | +0.00871 | -0.00047 |
| 4 | – | 1 | paired | -0.00834 | +0.00010 |
| 5 | – | 8 | paired | -0.00877 | +0.00029 |
| 6 | backward_elimination | 8 | paired | +0.00136 | -0.00065 |
| 6 | best_party | 8 | paired | +0.00136 | -0.00065 |
| 6 | cost_aware | 8 | paired | +0.00136 | -0.00065 |
| 6 | diversity_selection | 8 | paired | +0.00136 | -0.00065 |
| 6 | dynamic_selection | 8 | paired | -0.02045 | +0.00582 |
| 6 | equal_weights | 8 | paired | -0.02030 | +0.00564 |
| 6 | exhaustive_selection | 8 | paired | +0.00136 | -0.00065 |
| 6 | forward_selection | 8 | paired | +0.00136 | -0.00065 |
| 6 | learned_weights | 8 | paired | -0.02030 | +0.00564 |
| 6 | stacking | 8 | paired | -0.02025 | +0.00584 |
| 6 | threshold | 8 | paired | -0.02030 | +0.00564 |
| 6 | top_k | 8 | paired | +0.00136 | -0.00065 |
| 9 | backward_elimination | 1 | paired | +0.00623 | +0.00083 |
| 9 | best_party | 1 | paired | +0.00623 | +0.00083 |
| 9 | cost_aware | 1 | paired | +0.00623 | +0.00083 |
| 9 | diversity_selection | 1 | paired | +0.00623 | +0.00083 |
| 9 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 9 | equal_weights | 1 | paired | -0.01831 | +0.00603 |
| 9 | exhaustive_selection | 1 | paired | +0.00623 | +0.00083 |
| 9 | forward_selection | 1 | paired | +0.00623 | +0.00083 |
| 9 | learned_weights | 1 | paired | -0.01833 | +0.00595 |
| 9 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 9 | threshold | 1 | paired | -0.01831 | +0.00603 |
| 9 | top_k | 1 | paired | +0.00623 | +0.00083 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00543 | -0.00010 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01978 | +0.00587 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00860 | +0.00010 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00543 | -0.00010 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01978 | +0.00587 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00543 | -0.00010 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00543 | -0.00010 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01979 | +0.00582 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02042 | +0.00595 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00543 | -0.00010 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02049 | +0.00594 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00543 | -0.00010 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00543 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.1447 | 251.0933 | – | – | – |
| 2 | – | – | 0.5633 | 107.4069 | – | 7385088 | – |
| 3 | – | – | 4.8954 | – | backward_elimination 111.5357, best_party 104.4927, cost_aware 103.7549, diversity_selection 107.1760, dynamic_selection 323.4732, equal_weights 315.9332, exhaustive_selection 105.6724, forward_selection 109.1736, learned_weights 321.3542, stacking 309.7818, threshold 327.4422, top_k 99.8765 | 34840576 | – |
| 4 | – | – | 0.6184 | 114.7068 | – | 7315456 | – |
| 5 | – | – | 0.7626 | 109.0007 | – | 7561216 | – |
| 6 | – | – | 4.9315 | – | backward_elimination 109.2290, best_party 98.3365, cost_aware 108.7877, diversity_selection 104.5049, dynamic_selection 320.5812, equal_weights 305.3671, exhaustive_selection 104.7830, forward_selection 101.8936, learned_weights 318.0291, stacking 327.7007, threshold 315.7327, top_k 99.2541 | 25948160 | – |
| 7 | – | – | 5.6639 | 264.7058 | – | – | – |
| 8 | – | – | 4.3475 | 262.5723 | – | – | – |
| 9 | – | – | 5.0928 | – | backward_elimination 105.7014, best_party 108.1903, cost_aware 105.8680, diversity_selection 114.8260, dynamic_selection 333.5298, equal_weights 331.4400, exhaustive_selection 108.9958, forward_selection 107.7933, learned_weights 307.7399, stacking 311.6540, threshold 324.0405, top_k 104.5174 | 34267136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
