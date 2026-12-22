# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 2 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 2 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 2 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 2 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47181 | 0.88322 |
| 2 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49152 | 0.88510 |
| 2 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 2 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 2 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52041 | 0.88754 |
| 2 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61515 | 0.89251 |
| 2 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58967 | 0.89362 |
| 2 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 3 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61014 | 0.89141 |
| 4 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 6 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60068 | 0.89163 |
| 6 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60068 | 0.89163 |
| 6 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60068 | 0.89163 |
| 6 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60068 | 0.89163 |
| 6 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46991 | 0.88311 |
| 6 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47945 | 0.88400 |
| 6 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60068 | 0.89163 |
| 6 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60068 | 0.89163 |
| 6 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48873 | 0.88477 |
| 6 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60589 | 0.89097 |
| 6 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58503 | 0.89163 |
| 6 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60068 | 0.89163 |
| 7 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 7 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 7 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 7 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 7 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48868 | 0.88466 |
| 7 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51532 | 0.88709 |
| 7 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 7 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 7 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51954 | 0.88743 |
| 7 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61577 | 0.89218 |
| 7 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59235 | 0.89130 |
| 7 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60922 | 0.89152 |
| 8 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58891 | 0.89030 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.00972 | -0.00321 |
| 2 | best_party | 9 | paired | -0.00972 | -0.00321 |
| 2 | cost_aware | 9 | paired | -0.00972 | -0.00321 |
| 2 | diversity_selection | 9 | paired | -0.00972 | -0.00321 |
| 2 | dynamic_selection | 9 | paired | -0.14805 | -0.01139 |
| 2 | equal_weights | 9 | paired | -0.12834 | -0.00951 |
| 2 | exhaustive_selection | 9 | paired | -0.00972 | -0.00321 |
| 2 | forward_selection | 9 | paired | -0.00972 | -0.00321 |
| 2 | learned_weights | 9 | paired | -0.09945 | -0.00708 |
| 2 | stacking | 9 | paired | -0.00471 | -0.00210 |
| 2 | threshold | 9 | paired | -0.03019 | -0.00100 |
| 2 | top_k | 9 | paired | -0.00972 | -0.00321 |
| 3 | – | 9 | paired | -0.00972 | -0.00321 |
| 4 | – | 5 | paired | +0.00873 | +0.00100 |
| 6 | backward_elimination | 1 | paired | -0.00721 | -0.00055 |
| 6 | best_party | 1 | paired | -0.00721 | -0.00055 |
| 6 | cost_aware | 1 | paired | -0.00721 | -0.00055 |
| 6 | diversity_selection | 1 | paired | -0.00721 | -0.00055 |
| 6 | dynamic_selection | 1 | paired | -0.13798 | -0.00907 |
| 6 | equal_weights | 1 | paired | -0.12845 | -0.00818 |
| 6 | exhaustive_selection | 1 | paired | -0.00721 | -0.00055 |
| 6 | forward_selection | 1 | paired | -0.00721 | -0.00055 |
| 6 | learned_weights | 1 | paired | -0.11916 | -0.00741 |
| 6 | stacking | 1 | paired | -0.00200 | -0.00122 |
| 6 | threshold | 1 | paired | -0.02286 | -0.00055 |
| 6 | top_k | 1 | paired | -0.00721 | -0.00055 |
| 7 | backward_elimination | 5 | paired | +0.00873 | +0.00100 |
| 7 | best_party | 5 | paired | +0.00873 | +0.00100 |
| 7 | cost_aware | 5 | paired | +0.00873 | +0.00100 |
| 7 | diversity_selection | 5 | paired | +0.00873 | +0.00100 |
| 7 | dynamic_selection | 5 | paired | -0.11181 | -0.00586 |
| 7 | equal_weights | 5 | paired | -0.08517 | -0.00343 |
| 7 | exhaustive_selection | 5 | paired | +0.00873 | +0.00100 |
| 7 | forward_selection | 5 | paired | +0.00873 | +0.00100 |
| 7 | learned_weights | 5 | paired | -0.08095 | -0.00310 |
| 7 | stacking | 5 | paired | +0.01528 | +0.00166 |
| 7 | threshold | 5 | paired | -0.00814 | +0.00077 |
| 7 | top_k | 5 | paired | +0.00873 | +0.00100 |
| 8 | – | 1 | paired | -0.01898 | -0.00188 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13261 | -0.00877 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00273 | -0.00092 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00665 | -0.00136 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00273 | -0.00092 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00273 | -0.00092 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00273 | -0.00092 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.09985 | -0.00586 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00273 | -0.00092 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11399 | -0.00704 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02039 | -0.00026 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00286 | -0.00055 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00273 | -0.00092 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00273 | -0.00092 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0396 | 0.0632 | – | – | – |
| 2 | – | – | 2.7621 | – | backward_elimination 0.0310, best_party 0.0300, cost_aware 0.0300, diversity_selection 0.0291, dynamic_selection 0.2445, equal_weights 0.2440, exhaustive_selection 0.0303, forward_selection 0.0296, learned_weights 0.2494, stacking 0.2457, threshold 0.0756, top_k 0.0293 | – | – |
| 3 | – | – | 0.0114 | 0.0344 | – | – | – |
| 4 | – | – | 0.0118 | 0.0403 | – | – | – |
| 5 | – | – | 1.0788 | 0.0659 | – | – | – |
| 6 | – | – | 2.7172 | – | backward_elimination 0.0363, best_party 0.0353, cost_aware 0.0346, diversity_selection 0.0350, dynamic_selection 0.2391, equal_weights 0.2438, exhaustive_selection 0.0368, forward_selection 0.0368, learned_weights 0.2432, stacking 0.2344, threshold 0.0818, top_k 0.0355 | – | – |
| 7 | – | – | 2.6333 | – | backward_elimination 0.0354, best_party 0.0365, cost_aware 0.0362, diversity_selection 0.0360, dynamic_selection 0.2431, equal_weights 0.2516, exhaustive_selection 0.0361, forward_selection 0.0366, learned_weights 0.2326, stacking 0.2335, threshold 0.0937, top_k 0.0360 | – | – |
| 8 | – | – | 0.0196 | 0.0530 | – | – | – |
| 9 | – | – | 1.0694 | 0.0669 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
