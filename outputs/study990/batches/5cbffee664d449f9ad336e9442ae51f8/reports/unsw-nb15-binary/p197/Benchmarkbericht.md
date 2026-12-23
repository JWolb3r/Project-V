# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85229 | 0.86271 |
| 2 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86038 | 0.87022 |
| 3 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88141 | 0.88972 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86038 | 0.87022 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88141 | 0.88972 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88667 | 0.89536 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89614 | 0.90494 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88667 | 0.89536 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88141 | 0.88972 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88141 | 0.88972 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88927 | 0.89779 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89527 | 0.90402 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88667 | 0.89536 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88141 | 0.88972 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85440 | 0.86337 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87549 | 0.88473 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87549 | 0.88473 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85440 | 0.86337 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88237 | 0.89167 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88211 | 0.89130 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85440 | 0.86337 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85440 | 0.86337 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87977 | 0.88893 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88953 | 0.89861 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88211 | 0.89130 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85440 | 0.86337 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82996 | 0.84137 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86792 | 0.87657 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86548 | 0.87478 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86548 | 0.87478 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87553 | 0.88448 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88169 | 0.89112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87553 | 0.88448 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86792 | 0.87657 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86792 | 0.87657 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86981 | 0.87892 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88164 | 0.89088 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87553 | 0.88448 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86792 | 0.87657 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01281 | -0.01150 |
| 2 | – | 9 | paired | -0.00551 | -0.00477 |
| 4 | backward_elimination | 9 | paired | +0.01552 | +0.01473 |
| 4 | best_party | 9 | paired | -0.00551 | -0.00477 |
| 4 | cost_aware | 9 | paired | +0.01552 | +0.01473 |
| 4 | diversity_selection | 9 | paired | +0.02078 | +0.02037 |
| 4 | dynamic_selection | 9 | paired | +0.03025 | +0.02995 |
| 4 | equal_weights | 9 | paired | +0.02078 | +0.02037 |
| 4 | exhaustive_selection | 9 | paired | +0.01552 | +0.01473 |
| 4 | forward_selection | 9 | paired | +0.01552 | +0.01473 |
| 4 | learned_weights | 9 | paired | +0.02338 | +0.02280 |
| 4 | stacking | 9 | paired | +0.02938 | +0.02903 |
| 4 | threshold | 9 | paired | +0.02078 | +0.02037 |
| 4 | top_k | 9 | paired | +0.01552 | +0.01473 |
| 5 | backward_elimination | 6 | paired | -0.01126 | -0.01141 |
| 5 | best_party | 6 | paired | +0.00983 | +0.00995 |
| 5 | cost_aware | 6 | paired | +0.00983 | +0.00995 |
| 5 | diversity_selection | 6 | paired | -0.01126 | -0.01141 |
| 5 | dynamic_selection | 6 | paired | +0.01671 | +0.01689 |
| 5 | equal_weights | 6 | paired | +0.01645 | +0.01653 |
| 5 | exhaustive_selection | 6 | paired | -0.01126 | -0.01141 |
| 5 | forward_selection | 6 | paired | -0.01126 | -0.01141 |
| 5 | learned_weights | 6 | paired | +0.01412 | +0.01415 |
| 5 | stacking | 6 | paired | +0.02387 | +0.02383 |
| 5 | threshold | 6 | paired | +0.01645 | +0.01653 |
| 5 | top_k | 6 | paired | -0.01126 | -0.01141 |
| 7 | – | 6 | paired | -0.03569 | -0.03341 |
| 8 | backward_elimination | 3 | paired | +0.00282 | +0.00236 |
| 8 | best_party | 3 | paired | +0.00038 | +0.00057 |
| 8 | cost_aware | 3 | paired | +0.00038 | +0.00057 |
| 8 | diversity_selection | 3 | paired | +0.01043 | +0.01027 |
| 8 | dynamic_selection | 3 | paired | +0.01659 | +0.01691 |
| 8 | equal_weights | 3 | paired | +0.01043 | +0.01027 |
| 8 | exhaustive_selection | 3 | paired | +0.00282 | +0.00236 |
| 8 | forward_selection | 3 | paired | +0.00282 | +0.00236 |
| 8 | learned_weights | 3 | paired | +0.00471 | +0.00471 |
| 8 | stacking | 3 | paired | +0.01654 | +0.01666 |
| 8 | threshold | 3 | paired | +0.01043 | +0.01027 |
| 8 | top_k | 3 | paired | +0.00282 | +0.00236 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01588 | +0.01572 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00190 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01588 | +0.01572 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00665 | +0.00641 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02119 | +0.02125 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00190 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00190 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01801 | -0.01656 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00157 | +0.00192 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02326 | +0.02318 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01407 | +0.01389 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00858 | +0.00842 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00236 | +0.00190 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0976 | 84.4332 | – | 4038656 | – |
| 2 | – | – | 0.1361 | 95.5450 | – | 4141056 | – |
| 3 | – | – | 0.5391 | 194.7407 | – | – | – |
| 4 | – | – | 1.0954 | – | backward_elimination 189.8886, best_party 92.8862, cost_aware 192.9320, diversity_selection 275.0420, dynamic_selection 270.3483, equal_weights 272.7829, exhaustive_selection 192.3253, forward_selection 179.8338, learned_weights 270.9384, stacking 279.9791, threshold 256.9046, top_k 180.5836 | 24633344 | – |
| 5 | – | – | 1.1244 | – | backward_elimination 174.7177, best_party 84.9511, cost_aware 85.8701, diversity_selection 161.0638, dynamic_selection 242.4177, equal_weights 270.9759, exhaustive_selection 193.0429, forward_selection 179.6498, learned_weights 281.0593, stacking 259.8574, threshold 274.1904, top_k 188.1274 | 26259456 | – |
| 6 | – | – | 0.3891 | 200.0168 | – | – | – |
| 7 | – | – | 0.1292 | 83.4815 | – | 3321856 | – |
| 8 | – | – | 0.9017 | – | backward_elimination 172.8384, best_party 87.2224, cost_aware 81.1308, diversity_selection 253.7297, dynamic_selection 263.5845, equal_weights 273.7895, exhaustive_selection 202.8288, forward_selection 179.3423, learned_weights 284.1268, stacking 275.5938, threshold 271.7131, top_k 186.7767 | 24088576 | – |
| 9 | – | – | 0.5682 | 201.4869 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
