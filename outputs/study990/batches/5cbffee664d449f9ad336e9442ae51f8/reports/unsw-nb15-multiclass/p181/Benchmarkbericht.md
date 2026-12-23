# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38100 | 0.71948 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39252 | 0.72458 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44470 | 0.74007 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.40207 | 0.75137 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44488 | 0.73797 |
| 3 | unsw-nb15-multiclass | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.36658 | 0.69906 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38257 | 0.72293 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.41183 | 0.73443 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.41183 | 0.73443 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38257 | 0.72293 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35656 | 0.71190 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38257 | 0.72293 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38257 | 0.72293 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38257 | 0.72293 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39251 | 0.72924 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38808 | 0.74375 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38257 | 0.72293 |
| 4 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38257 | 0.72293 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38289 | 0.72552 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.41796 | 0.73384 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47180 | 0.75735 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.41877 | 0.75668 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35371 | 0.68805 |
| 9 | unsw-nb15-multiclass | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48320 | 0.75909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.05359 | +0.01917 |
| 2 | best_party | 1 | paired | +0.05359 | +0.01917 |
| 2 | cost_aware | 1 | paired | +0.05359 | +0.01917 |
| 2 | diversity_selection | 1 | paired | +0.05359 | +0.01917 |
| 2 | dynamic_selection | 1 | paired | -0.01030 | +0.00068 |
| 2 | equal_weights | 1 | paired | +0.00123 | +0.00578 |
| 2 | exhaustive_selection | 1 | paired | +0.05359 | +0.01917 |
| 2 | forward_selection | 1 | paired | +0.05359 | +0.01917 |
| 2 | learned_weights | 1 | paired | +0.05341 | +0.02127 |
| 2 | stacking | 1 | paired | +0.01078 | +0.03257 |
| 2 | threshold | 1 | paired | +0.05359 | +0.01917 |
| 2 | top_k | 1 | paired | +0.05359 | +0.01917 |
| 3 | – | 5 | paired | -0.02009 | -0.01977 |
| 4 | backward_elimination | 5 | paired | -0.00411 | +0.00410 |
| 4 | best_party | 5 | paired | +0.02516 | +0.01559 |
| 4 | cost_aware | 5 | paired | +0.02516 | +0.01559 |
| 4 | diversity_selection | 5 | paired | -0.00411 | +0.00410 |
| 4 | dynamic_selection | 5 | paired | -0.03011 | -0.00694 |
| 4 | equal_weights | 5 | paired | -0.00411 | +0.00410 |
| 4 | exhaustive_selection | 5 | paired | -0.00411 | +0.00410 |
| 4 | forward_selection | 5 | paired | -0.00411 | +0.00410 |
| 4 | learned_weights | 5 | paired | +0.00584 | +0.01041 |
| 4 | stacking | 5 | paired | +0.00141 | +0.02491 |
| 4 | threshold | 5 | paired | -0.00411 | +0.00410 |
| 4 | top_k | 5 | paired | -0.00411 | +0.00410 |
| 6 | backward_elimination | 7 | paired | +0.09865 | +0.04083 |
| 6 | best_party | 7 | paired | +0.09865 | +0.04083 |
| 6 | cost_aware | 7 | paired | +0.09865 | +0.04083 |
| 6 | diversity_selection | 7 | paired | +0.09865 | +0.04083 |
| 6 | dynamic_selection | 7 | paired | -0.00167 | +0.00725 |
| 6 | equal_weights | 7 | paired | +0.03341 | +0.01558 |
| 6 | exhaustive_selection | 7 | paired | +0.09865 | +0.04083 |
| 6 | forward_selection | 7 | paired | +0.09865 | +0.04083 |
| 6 | learned_weights | 7 | paired | +0.08725 | +0.03909 |
| 6 | stacking | 7 | paired | +0.03422 | +0.03842 |
| 6 | threshold | 7 | paired | +0.09865 | +0.04083 |
| 6 | top_k | 7 | paired | +0.09865 | +0.04083 |
| 8 | – | 1 | paired | -0.03759 | -0.03075 |
| 9 | – | 7 | paired | +0.09865 | +0.04083 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04938 | +0.02137 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05913 | +0.02520 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04938 | +0.02137 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04938 | +0.02137 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05913 | +0.02520 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01018 | +0.00849 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04938 | +0.02137 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04938 | +0.02137 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04938 | +0.02137 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01366 | -0.00323 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01547 | +0.03197 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04883 | +0.02359 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01402 | +0.00033 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5893 | 216.9763 | – | – | – |
| 2 | – | – | 1.2974 | – | backward_elimination 111.6026, best_party 118.2912, cost_aware 119.7061, diversity_selection 119.6193, dynamic_selection 239.5120, equal_weights 237.3891, exhaustive_selection 112.8192, forward_selection 115.6699, learned_weights 228.5151, stacking 241.3209, threshold 117.4642, top_k 115.3833 | 24408064 | – |
| 3 | – | – | 0.2827 | 118.1615 | – | 3166208 | – |
| 4 | – | – | 1.1825 | – | backward_elimination 232.7024, best_party 122.1125, cost_aware 110.9807, diversity_selection 198.3553, dynamic_selection 174.9598, equal_weights 224.1234, exhaustive_selection 235.7237, forward_selection 237.9324, learned_weights 236.1176, stacking 230.3964, threshold 226.7852, top_k 241.6530 | 26234880 | – |
| 5 | – | – | 0.5502 | 214.7094 | – | – | – |
| 6 | – | – | 1.2654 | – | backward_elimination 113.2558, best_party 121.4418, cost_aware 122.1961, diversity_selection 126.8266, dynamic_selection 219.5238, equal_weights 243.5986, exhaustive_selection 114.5457, forward_selection 109.7328, learned_weights 235.3106, stacking 242.3759, threshold 110.6725, top_k 117.0266 | 24829952 | – |
| 7 | – | – | 0.7594 | 193.5602 | – | – | – |
| 8 | – | – | 0.2507 | 117.5684 | – | 3489792 | – |
| 9 | – | – | 0.3270 | 121.0489 | – | 4587520 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
