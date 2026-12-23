# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89851 | 0.90675 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89346 | 0.90175 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90014 | 0.90834 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89346 | 0.90175 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 2 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 4 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 5 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90205 | 0.91041 |
| 6 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89791 | 0.90602 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89895 | 0.90716 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89713 | 0.90529 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89812 | 0.90633 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89713 | 0.90529 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89472 | 0.90293 |
| 8 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89802 | 0.90687 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89925 | 0.90761 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89743 | 0.90579 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89674 | 0.90503 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89743 | 0.90579 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89263 | 0.90083 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00493 | +0.00486 |
| 1 | best_party | 2 | paired | +0.00493 | +0.00486 |
| 1 | cost_aware | 2 | paired | +0.00493 | +0.00486 |
| 1 | diversity_selection | 2 | paired | +0.00493 | +0.00486 |
| 1 | dynamic_selection | 2 | paired | +0.00552 | +0.00559 |
| 1 | equal_weights | 2 | paired | +0.00047 | +0.00058 |
| 1 | exhaustive_selection | 2 | paired | +0.00493 | +0.00486 |
| 1 | forward_selection | 2 | paired | +0.00493 | +0.00486 |
| 1 | learned_weights | 2 | paired | +0.00493 | +0.00486 |
| 1 | stacking | 2 | paired | +0.00716 | +0.00718 |
| 1 | threshold | 2 | paired | +0.00047 | +0.00058 |
| 1 | top_k | 2 | paired | +0.00493 | +0.00486 |
| 5 | – | 4 | paired | +0.00924 | +0.00940 |
| 6 | – | 2 | paired | +0.00493 | +0.00486 |
| 7 | backward_elimination | 4 | paired | +0.00191 | +0.00192 |
| 7 | best_party | 4 | paired | +0.00191 | +0.00192 |
| 7 | cost_aware | 4 | paired | +0.00191 | +0.00192 |
| 7 | diversity_selection | 4 | paired | +0.00191 | +0.00192 |
| 7 | dynamic_selection | 4 | paired | +0.00614 | +0.00615 |
| 7 | equal_weights | 4 | paired | +0.00432 | +0.00428 |
| 7 | exhaustive_selection | 4 | paired | +0.00191 | +0.00192 |
| 7 | forward_selection | 4 | paired | +0.00191 | +0.00192 |
| 7 | learned_weights | 4 | paired | +0.00191 | +0.00192 |
| 7 | stacking | 4 | paired | +0.00531 | +0.00532 |
| 7 | threshold | 4 | paired | +0.00432 | +0.00428 |
| 7 | top_k | 4 | paired | +0.00191 | +0.00192 |
| 8 | – | 3 | paired | +0.00562 | +0.00633 |
| 9 | backward_elimination | 3 | paired | +0.00023 | +0.00029 |
| 9 | best_party | 3 | paired | +0.00023 | +0.00029 |
| 9 | cost_aware | 3 | paired | +0.00023 | +0.00029 |
| 9 | diversity_selection | 3 | paired | +0.00023 | +0.00029 |
| 9 | dynamic_selection | 3 | paired | +0.00685 | +0.00708 |
| 9 | equal_weights | 3 | paired | +0.00503 | +0.00525 |
| 9 | exhaustive_selection | 3 | paired | +0.00023 | +0.00029 |
| 9 | forward_selection | 3 | paired | +0.00023 | +0.00029 |
| 9 | learned_weights | 3 | paired | +0.00023 | +0.00029 |
| 9 | stacking | 3 | paired | +0.00434 | +0.00449 |
| 9 | threshold | 3 | paired | +0.00503 | +0.00525 |
| 9 | top_k | 3 | paired | +0.00023 | +0.00029 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00560 | +0.00566 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00327 | +0.00337 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00659 | +0.00686 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00327 | +0.00337 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00617 | +0.00627 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00236 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.7386 | – | backward_elimination 2.0962, best_party 2.6543, cost_aware 2.3564, diversity_selection 2.3043, dynamic_selection 4.2882, equal_weights 4.6231, exhaustive_selection 2.1327, forward_selection 2.1837, learned_weights 4.6471, stacking 5.1450, threshold 4.5053, top_k 2.1281 | 26247168 | – |
| 2 | – | – | 12.0619 | 3.6047 | – | – | – |
| 3 | – | – | 9.7266 | 3.5897 | – | – | – |
| 4 | – | – | 12.0575 | 3.8654 | – | – | – |
| 5 | – | – | 0.1127 | 2.5556 | – | 4714496 | – |
| 6 | – | – | 0.1324 | 3.4303 | – | 5332992 | – |
| 7 | – | – | 14.9930 | – | backward_elimination 2.0788, best_party 2.1681, cost_aware 2.1678, diversity_selection 2.0583, dynamic_selection 4.3617, equal_weights 4.0045, exhaustive_selection 2.0364, forward_selection 2.0185, learned_weights 4.1152, stacking 4.2681, threshold 3.9867, top_k 2.0450 | 26841088 | – |
| 8 | – | – | 0.1336 | 3.5851 | – | 4022272 | – |
| 9 | – | – | 15.3380 | – | backward_elimination 2.0505, best_party 2.2201, cost_aware 2.0700, diversity_selection 2.0002, dynamic_selection 4.1000, equal_weights 4.0867, exhaustive_selection 2.1316, forward_selection 1.9083, learned_weights 3.6256, stacking 3.6516, threshold 3.2625, top_k 1.6468 | 25853952 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
