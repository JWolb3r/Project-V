# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34283 | 0.72880 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35180 | 0.73797 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36571 | 0.73784 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43308 | 0.76680 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36364 | 0.74745 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36601 | 0.73750 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32858 | 0.69295 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34014 | 0.70913 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44151 | 0.75544 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42215 | 0.74435 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33507 | 0.69388 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34348 | 0.70930 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44319 | 0.75923 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42336 | 0.74755 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00942 | -0.00722 |
| 2 | backward_elimination | 5 | paired | -0.00942 | -0.00722 |
| 2 | best_party | 5 | paired | -0.00942 | -0.00722 |
| 2 | cost_aware | 5 | paired | -0.00942 | -0.00722 |
| 2 | diversity_selection | 5 | paired | -0.00942 | -0.00722 |
| 2 | dynamic_selection | 5 | paired | -0.03260 | -0.01592 |
| 2 | equal_weights | 5 | paired | -0.02364 | -0.00675 |
| 2 | exhaustive_selection | 5 | paired | -0.00942 | -0.00722 |
| 2 | forward_selection | 5 | paired | -0.00942 | -0.00722 |
| 2 | learned_weights | 5 | paired | -0.00972 | -0.00688 |
| 2 | stacking | 5 | paired | +0.05765 | +0.02208 |
| 2 | threshold | 5 | paired | -0.01179 | +0.00273 |
| 2 | top_k | 5 | paired | -0.00942 | -0.00722 |
| 4 | – | 3 | paired | +0.03183 | -0.00125 |
| 7 | backward_elimination | 3 | paired | +0.03183 | -0.00125 |
| 7 | best_party | 3 | paired | +0.03183 | -0.00125 |
| 7 | cost_aware | 3 | paired | +0.03183 | -0.00125 |
| 7 | diversity_selection | 3 | paired | +0.03183 | -0.00125 |
| 7 | dynamic_selection | 3 | paired | -0.06174 | -0.05265 |
| 7 | equal_weights | 3 | paired | -0.05018 | -0.03647 |
| 7 | exhaustive_selection | 3 | paired | +0.03183 | -0.00125 |
| 7 | forward_selection | 3 | paired | +0.03183 | -0.00125 |
| 7 | learned_weights | 3 | paired | +0.03183 | -0.00125 |
| 7 | stacking | 3 | paired | +0.05119 | +0.00984 |
| 7 | threshold | 3 | paired | +0.03183 | -0.00125 |
| 7 | top_k | 3 | paired | +0.03183 | -0.00125 |
| 8 | backward_elimination | 6 | paired | +0.03731 | +0.00380 |
| 8 | best_party | 6 | paired | +0.03731 | +0.00380 |
| 8 | cost_aware | 6 | paired | +0.03731 | +0.00380 |
| 8 | diversity_selection | 6 | paired | +0.03731 | +0.00380 |
| 8 | dynamic_selection | 6 | paired | -0.05098 | -0.04987 |
| 8 | equal_weights | 6 | paired | -0.04257 | -0.03445 |
| 8 | exhaustive_selection | 6 | paired | +0.03731 | +0.00380 |
| 8 | forward_selection | 6 | paired | +0.03731 | +0.00380 |
| 8 | learned_weights | 6 | paired | +0.03731 | +0.00380 |
| 8 | stacking | 6 | paired | +0.05713 | +0.01549 |
| 8 | threshold | 6 | paired | +0.03731 | +0.00380 |
| 8 | top_k | 6 | paired | +0.03731 | +0.00380 |
| 9 | – | 6 | paired | +0.03731 | +0.00380 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04844 | -0.03948 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01912 | +0.00176 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01980 | -0.00144 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03880 | -0.02589 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00156 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.05533 | +0.01580 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0457 | 1.1019 | – | – | – |
| 2 | – | – | 10.8690 | – | backward_elimination 1.1471, best_party 1.0148, cost_aware 0.9630, diversity_selection 0.9510, dynamic_selection 2.7768, equal_weights 2.9231, exhaustive_selection 1.0019, forward_selection 0.9786, learned_weights 2.9182, stacking 2.9448, threshold 2.0090, top_k 1.0083 | – | – |
| 3 | – | – | 5.7963 | 1.2086 | – | – | – |
| 4 | – | – | 0.0488 | 1.0720 | – | – | – |
| 5 | – | – | 5.5849 | 1.1606 | – | – | – |
| 6 | – | – | 5.4165 | 1.1122 | – | – | – |
| 7 | – | – | 11.4056 | – | backward_elimination 1.1212, best_party 1.0242, cost_aware 1.0074, diversity_selection 0.9452, dynamic_selection 2.7349, equal_weights 2.7530, exhaustive_selection 1.0000, forward_selection 0.9899, learned_weights 2.8321, stacking 2.8921, threshold 1.0553, top_k 0.9811 | – | – |
| 8 | – | – | 10.9011 | – | backward_elimination 1.0116, best_party 1.0111, cost_aware 0.9836, diversity_selection 1.0251, dynamic_selection 2.9914, equal_weights 2.7901, exhaustive_selection 0.9693, forward_selection 0.9865, learned_weights 2.9617, stacking 3.0251, threshold 0.9984, top_k 1.0219 | – | – |
| 9 | – | – | 0.0466 | 1.0433 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
