# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89453 | 0.90393 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89752 | 0.90656 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89927 | 0.90763 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89752 | 0.90656 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89516 | 0.90350 |
| 2 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89171 | 0.90042 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89741 | 0.90558 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89171 | 0.90042 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89171 | 0.90042 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89741 | 0.90558 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89734 | 0.90603 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89499 | 0.90355 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89741 | 0.90558 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89741 | 0.90558 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89171 | 0.90042 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90031 | 0.90857 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89499 | 0.90355 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89741 | 0.90558 |
| 6 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87967 | 0.88985 |
| 7 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85651 | 0.86661 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89072 | 0.89928 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89008 | 0.89861 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89008 | 0.89861 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89072 | 0.89928 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89316 | 0.90171 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89231 | 0.90090 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89072 | 0.89928 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89072 | 0.89928 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89008 | 0.89861 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89361 | 0.90200 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89231 | 0.90090 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89008 | 0.89861 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00208 | +0.00223 |
| 1 | best_party | 4 | paired | +0.00208 | +0.00223 |
| 1 | cost_aware | 4 | paired | +0.00208 | +0.00223 |
| 1 | diversity_selection | 4 | paired | +0.00208 | +0.00223 |
| 1 | dynamic_selection | 4 | paired | +0.00145 | +0.00266 |
| 1 | equal_weights | 4 | paired | +0.00444 | +0.00530 |
| 1 | exhaustive_selection | 4 | paired | +0.00208 | +0.00223 |
| 1 | forward_selection | 4 | paired | +0.00208 | +0.00223 |
| 1 | learned_weights | 4 | paired | +0.00208 | +0.00223 |
| 1 | stacking | 4 | paired | +0.00619 | +0.00636 |
| 1 | threshold | 4 | paired | +0.00444 | +0.00530 |
| 1 | top_k | 4 | paired | +0.00208 | +0.00223 |
| 2 | – | 3 | paired | -0.00048 | +0.00008 |
| 5 | backward_elimination | 3 | paired | +0.00522 | +0.00524 |
| 5 | best_party | 3 | paired | -0.00048 | +0.00008 |
| 5 | cost_aware | 3 | paired | -0.00048 | +0.00008 |
| 5 | diversity_selection | 3 | paired | +0.00522 | +0.00524 |
| 5 | dynamic_selection | 3 | paired | +0.00515 | +0.00570 |
| 5 | equal_weights | 3 | paired | +0.00280 | +0.00322 |
| 5 | exhaustive_selection | 3 | paired | +0.00522 | +0.00524 |
| 5 | forward_selection | 3 | paired | +0.00522 | +0.00524 |
| 5 | learned_weights | 3 | paired | -0.00048 | +0.00008 |
| 5 | stacking | 3 | paired | +0.00811 | +0.00824 |
| 5 | threshold | 3 | paired | +0.00280 | +0.00322 |
| 5 | top_k | 3 | paired | +0.00522 | +0.00524 |
| 6 | – | 4 | paired | -0.01341 | -0.01141 |
| 7 | – | 9 | paired | -0.03644 | -0.03454 |
| 8 | backward_elimination | 9 | paired | -0.00224 | -0.00188 |
| 8 | best_party | 9 | paired | -0.00288 | -0.00254 |
| 8 | cost_aware | 9 | paired | -0.00288 | -0.00254 |
| 8 | diversity_selection | 9 | paired | -0.00224 | -0.00188 |
| 8 | dynamic_selection | 9 | paired | +0.00020 | +0.00055 |
| 8 | equal_weights | 9 | paired | -0.00065 | -0.00026 |
| 8 | exhaustive_selection | 9 | paired | -0.00224 | -0.00188 |
| 8 | forward_selection | 9 | paired | -0.00224 | -0.00188 |
| 8 | learned_weights | 9 | paired | -0.00288 | -0.00254 |
| 8 | stacking | 9 | paired | +0.00065 | +0.00084 |
| 8 | threshold | 9 | paired | -0.00065 | -0.00026 |
| 8 | top_k | 9 | paired | -0.00288 | -0.00254 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00227 | +0.00297 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01678 | -0.01529 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00147 | +0.00164 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00169 | +0.00186 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00043 | -0.00008 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00220 | +0.00275 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00043 | -0.00008 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00043 | -0.00008 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00220 | +0.00275 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00169 | +0.00186 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00169 | +0.00186 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00499 | +0.00515 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00169 | +0.00186 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.1203 | – | backward_elimination 0.6726, best_party 0.6246, cost_aware 0.6627, diversity_selection 0.7261, dynamic_selection 2.0156, equal_weights 1.9682, exhaustive_selection 0.6497, forward_selection 0.6684, learned_weights 2.1962, stacking 2.2141, threshold 2.2654, top_k 0.7055 | – | – |
| 2 | – | – | 0.0191 | 0.7453 | – | – | – |
| 3 | – | – | 9.7732 | 2.1331 | – | – | – |
| 4 | – | – | 3.4329 | 0.8801 | – | – | – |
| 5 | – | – | 6.5140 | – | backward_elimination 1.5438, best_party 0.7476, cost_aware 0.7642, diversity_selection 1.4198, dynamic_selection 2.0523, equal_weights 1.9390, exhaustive_selection 1.3164, forward_selection 1.4097, learned_weights 1.9430, stacking 1.9402, threshold 2.0205, top_k 1.3431 | – | – |
| 6 | – | – | 0.0195 | 0.7632 | – | – | – |
| 7 | – | – | 0.0174 | 0.6529 | – | – | – |
| 8 | – | – | 6.7533 | – | backward_elimination 1.4305, best_party 0.7719, cost_aware 0.7591, diversity_selection 1.3770, dynamic_selection 2.0971, equal_weights 1.9791, exhaustive_selection 1.3493, forward_selection 1.3622, learned_weights 2.0190, stacking 2.0804, threshold 2.1451, top_k 0.7710 | – | – |
| 9 | – | – | 3.4743 | 0.7844 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
