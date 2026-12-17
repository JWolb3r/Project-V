# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89272 | 0.90145 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88960 | 0.89800 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88960 | 0.89800 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88960 | 0.89800 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89216 | 0.90042 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89371 | 0.90201 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89216 | 0.90042 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88960 | 0.89800 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88960 | 0.89800 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88945 | 0.89787 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89280 | 0.90119 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89216 | 0.90042 |
| 2 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88960 | 0.89800 |
| 3 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89923 | 0.90775 |
| 4 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88960 | 0.89800 |
| 5 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 6 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 7 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89247 | 0.90082 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88670 | 0.89534 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88670 | 0.89534 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89247 | 0.90082 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89432 | 0.90274 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89247 | 0.90082 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89247 | 0.90082 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89247 | 0.90082 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.88670 | 0.89534 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89470 | 0.90312 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89247 | 0.90082 |
| 8 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89247 | 0.90082 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89533 | 0.90351 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89533 | 0.90351 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89533 | 0.90351 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89390 | 0.90223 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89583 | 0.90418 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89390 | 0.90223 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89533 | 0.90351 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89533 | 0.90351 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89947 | 0.90793 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89830 | 0.90671 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89390 | 0.90223 |
| 9 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.89533 | 0.90351 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.00032 | +0.00091 |
| 2 | backward_elimination | 5 | paired | -0.00338 | -0.00316 |
| 2 | best_party | 5 | paired | -0.00338 | -0.00316 |
| 2 | cost_aware | 5 | paired | -0.00338 | -0.00316 |
| 2 | diversity_selection | 5 | paired | -0.00082 | -0.00075 |
| 2 | dynamic_selection | 5 | paired | +0.00073 | +0.00085 |
| 2 | equal_weights | 5 | paired | -0.00082 | -0.00075 |
| 2 | exhaustive_selection | 5 | paired | -0.00338 | -0.00316 |
| 2 | forward_selection | 5 | paired | -0.00338 | -0.00316 |
| 2 | learned_weights | 5 | paired | -0.00353 | -0.00329 |
| 2 | stacking | 5 | paired | -0.00019 | +0.00002 |
| 2 | threshold | 5 | paired | -0.00082 | -0.00075 |
| 2 | top_k | 5 | paired | -0.00338 | -0.00316 |
| 3 | – | 7 | paired | +0.00642 | +0.00674 |
| 4 | – | 5 | paired | -0.00338 | -0.00316 |
| 8 | backward_elimination | 6 | paired | +0.00007 | +0.00028 |
| 8 | best_party | 6 | paired | -0.00570 | -0.00520 |
| 8 | cost_aware | 6 | paired | -0.00570 | -0.00520 |
| 8 | diversity_selection | 6 | paired | +0.00007 | +0.00028 |
| 8 | dynamic_selection | 6 | paired | +0.00192 | +0.00220 |
| 8 | equal_weights | 6 | paired | +0.00007 | +0.00028 |
| 8 | exhaustive_selection | 6 | paired | +0.00007 | +0.00028 |
| 8 | forward_selection | 6 | paired | +0.00007 | +0.00028 |
| 8 | learned_weights | 6 | paired | -0.00570 | -0.00520 |
| 8 | stacking | 6 | paired | +0.00230 | +0.00258 |
| 8 | threshold | 6 | paired | +0.00007 | +0.00028 |
| 8 | top_k | 6 | paired | +0.00007 | +0.00028 |
| 9 | backward_elimination | 7 | paired | +0.00252 | +0.00250 |
| 9 | best_party | 7 | paired | +0.00252 | +0.00250 |
| 9 | cost_aware | 7 | paired | +0.00252 | +0.00250 |
| 9 | diversity_selection | 7 | paired | +0.00109 | +0.00122 |
| 9 | dynamic_selection | 7 | paired | +0.00302 | +0.00317 |
| 9 | equal_weights | 7 | paired | +0.00109 | +0.00122 |
| 9 | exhaustive_selection | 7 | paired | +0.00252 | +0.00250 |
| 9 | forward_selection | 7 | paired | +0.00252 | +0.00250 |
| 9 | learned_weights | 7 | paired | +0.00666 | +0.00692 |
| 9 | stacking | 7 | paired | +0.00549 | +0.00570 |
| 9 | threshold | 7 | paired | +0.00109 | +0.00122 |
| 9 | top_k | 7 | paired | +0.00252 | +0.00250 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00219 | -0.00195 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00011 | +0.00025 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00026 | -0.00013 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00112 | +0.00150 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00086 | -0.00052 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00189 | +0.00207 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00026 | -0.00013 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00011 | +0.00025 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00219 | -0.00195 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00011 | +0.00025 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00254 | +0.00277 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00026 | -0.00013 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00026 | -0.00013 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1402 | 4.1248 | – | 3813376 | – |
| 2 | – | – | 16.1307 | – | backward_elimination 1.7448, best_party 1.9208, cost_aware 1.9044, diversity_selection 4.0723, dynamic_selection 4.2689, equal_weights 4.0984, exhaustive_selection 1.6592, forward_selection 1.8233, learned_weights 3.6621, stacking 3.7692, threshold 4.1808, top_k 1.6771 | 25432064 | – |
| 3 | – | – | 0.1102 | 2.0481 | – | 4026368 | – |
| 4 | – | – | 0.1547 | 2.4062 | – | 4427776 | – |
| 5 | – | – | 11.1900 | 3.1815 | – | – | – |
| 6 | – | – | 10.6641 | 2.9590 | – | – | – |
| 7 | – | – | 9.4762 | 3.0118 | – | – | – |
| 8 | – | – | 14.5524 | – | backward_elimination 4.0882, best_party 1.6361, cost_aware 1.6202, diversity_selection 3.6320, dynamic_selection 4.0188, equal_weights 3.5325, exhaustive_selection 3.5650, forward_selection 3.5766, learned_weights 3.4529, stacking 3.5270, threshold 3.5660, top_k 3.6766 | 24772608 | – |
| 9 | – | – | 15.5733 | – | backward_elimination 2.0122, best_party 1.9194, cost_aware 1.9317, diversity_selection 3.4277, dynamic_selection 3.6180, equal_weights 3.5288, exhaustive_selection 1.9553, forward_selection 2.2029, learned_weights 3.5060, stacking 3.3869, threshold 3.1835, top_k 1.7047 | 24805376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
