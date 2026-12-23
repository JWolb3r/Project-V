# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88734 | 0.89616 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85807 | 0.86770 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88734 | 0.89616 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88734 | 0.89616 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89415 | 0.90359 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88764 | 0.89685 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88734 | 0.89616 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88734 | 0.89616 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88763 | 0.89650 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89018 | 0.89879 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88764 | 0.89685 |
| 1 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88734 | 0.89616 |
| 2 | unsw-nb15-binary | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88316 | 0.89175 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.89872 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88316 | 0.89175 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88316 | 0.89175 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.89872 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89953 | 0.90854 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89554 | 0.90420 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.89872 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.89872 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88342 | 0.89200 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90422 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89554 | 0.90420 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89041 | 0.89872 |
| 6 | unsw-nb15-binary | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85807 | 0.86770 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.89757 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88460 | 0.89357 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.89757 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.89757 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89871 | 0.90825 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90631 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.89757 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.89757 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88923 | 0.89747 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89518 | 0.90346 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90631 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.89757 |
| 8 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |
| 9 | unsw-nb15-binary | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88600 | 0.89683 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00485 | -0.00417 |
| 1 | best_party | 3 | paired | -0.03412 | -0.03264 |
| 1 | cost_aware | 3 | paired | -0.00485 | -0.00417 |
| 1 | diversity_selection | 3 | paired | -0.00485 | -0.00417 |
| 1 | dynamic_selection | 3 | paired | +0.00196 | +0.00326 |
| 1 | equal_weights | 3 | paired | -0.00455 | -0.00348 |
| 1 | exhaustive_selection | 3 | paired | -0.00485 | -0.00417 |
| 1 | forward_selection | 3 | paired | -0.00485 | -0.00417 |
| 1 | learned_weights | 3 | paired | -0.00456 | -0.00383 |
| 1 | stacking | 3 | paired | -0.00202 | -0.00155 |
| 1 | threshold | 3 | paired | -0.00455 | -0.00348 |
| 1 | top_k | 3 | paired | -0.00485 | -0.00417 |
| 2 | – | 8 | paired | -0.00980 | -0.00940 |
| 5 | backward_elimination | 8 | paired | -0.00254 | -0.00243 |
| 5 | best_party | 8 | paired | -0.00980 | -0.00940 |
| 5 | cost_aware | 8 | paired | -0.00980 | -0.00940 |
| 5 | diversity_selection | 8 | paired | -0.00254 | -0.00243 |
| 5 | dynamic_selection | 8 | paired | +0.00657 | +0.00739 |
| 5 | equal_weights | 8 | paired | +0.00259 | +0.00305 |
| 5 | exhaustive_selection | 8 | paired | -0.00254 | -0.00243 |
| 5 | forward_selection | 8 | paired | -0.00254 | -0.00243 |
| 5 | learned_weights | 8 | paired | -0.00953 | -0.00915 |
| 5 | stacking | 8 | paired | +0.00284 | +0.00306 |
| 5 | threshold | 8 | paired | +0.00259 | +0.00305 |
| 5 | top_k | 8 | paired | -0.00254 | -0.00243 |
| 6 | – | 3 | paired | -0.03412 | -0.03264 |
| 7 | backward_elimination | 4 | paired | -0.00389 | -0.00370 |
| 7 | best_party | 4 | paired | -0.00848 | -0.00770 |
| 7 | cost_aware | 4 | paired | -0.00389 | -0.00370 |
| 7 | diversity_selection | 4 | paired | -0.00389 | -0.00370 |
| 7 | dynamic_selection | 4 | paired | +0.00563 | +0.00699 |
| 7 | equal_weights | 4 | paired | +0.00375 | +0.00504 |
| 7 | exhaustive_selection | 4 | paired | -0.00389 | -0.00370 |
| 7 | forward_selection | 4 | paired | -0.00389 | -0.00370 |
| 7 | learned_weights | 4 | paired | -0.00385 | -0.00379 |
| 7 | stacking | 4 | paired | +0.00211 | +0.00219 |
| 7 | threshold | 4 | paired | +0.00375 | +0.00504 |
| 7 | top_k | 4 | paired | -0.00389 | -0.00370 |
| 9 | – | 4 | paired | -0.00708 | -0.00444 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00618 | -0.00576 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00472 | +0.00588 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00598 | -0.00559 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | +0.00154 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00376 | -0.00343 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00376 | -0.00343 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00059 | +0.00154 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01700 | -0.01549 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00098 | +0.00123 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00376 | -0.00343 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00376 | -0.00343 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01747 | -0.01658 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00376 | -0.00343 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.7490 | – | backward_elimination 1.4431, best_party 0.6891, cost_aware 1.3675, diversity_selection 1.3470, dynamic_selection 3.5344, equal_weights 3.4149, exhaustive_selection 1.3858, forward_selection 1.4110, learned_weights 3.3108, stacking 3.3457, threshold 3.2449, top_k 1.3528 | – | – |
| 2 | – | – | 0.0303 | 0.7285 | – | – | – |
| 3 | – | – | 3.7913 | 0.9087 | – | – | – |
| 4 | – | – | 3.8259 | 0.9222 | – | – | – |
| 5 | – | – | 12.2361 | – | backward_elimination 1.1818, best_party 0.6201, cost_aware 0.6441, diversity_selection 1.1805, dynamic_selection 3.2670, equal_weights 3.1416, exhaustive_selection 1.1721, forward_selection 1.1892, learned_weights 3.2483, stacking 3.1770, threshold 3.2956, top_k 1.2122 | – | – |
| 6 | – | – | 0.0301 | 0.7423 | – | – | – |
| 7 | – | – | 12.3149 | – | backward_elimination 1.3980, best_party 0.7221, cost_aware 1.3650, diversity_selection 1.3781, dynamic_selection 3.3938, equal_weights 3.3527, exhaustive_selection 1.3924, forward_selection 1.3719, learned_weights 3.4514, stacking 3.2646, threshold 3.3219, top_k 1.3487 | – | – |
| 8 | – | – | 3.8571 | 0.9040 | – | – | – |
| 9 | – | – | 0.0227 | 0.6049 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
