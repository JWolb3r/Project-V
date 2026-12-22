# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89284 | 0.90115 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85584 | 0.86522 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88946 | 0.89775 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89284 | 0.90115 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89663 | 0.90501 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89278 | 0.90127 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89284 | 0.90115 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89284 | 0.90115 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88243 | 0.89087 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89617 | 0.90430 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88963 | 0.89804 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88870 | 0.89696 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89139 | 0.89953 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88792 | 0.89688 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88880 | 0.89707 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89139 | 0.89953 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89661 | 0.90514 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89398 | 0.90256 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89139 | 0.89953 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89139 | 0.89953 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88694 | 0.89524 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89720 | 0.90548 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89398 | 0.90256 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88880 | 0.89707 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 5 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85228 | 0.86190 |
| 6 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85584 | 0.86522 |
| 7 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83383 | 0.84421 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88507 | 0.89351 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86907 | 0.87862 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86907 | 0.87862 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88910 | 0.89748 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89887 | 0.90755 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89672 | 0.90546 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88507 | 0.89351 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88507 | 0.89351 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87486 | 0.88389 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.90280 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89493 | 0.90358 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88507 | 0.89351 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00012 | +0.00000 |
| 1 | best_party | 9 | paired | -0.03712 | -0.03594 |
| 1 | cost_aware | 9 | paired | -0.00349 | -0.00340 |
| 1 | diversity_selection | 9 | paired | -0.00012 | +0.00000 |
| 1 | dynamic_selection | 9 | paired | +0.00367 | +0.00386 |
| 1 | equal_weights | 9 | paired | -0.00018 | +0.00011 |
| 1 | exhaustive_selection | 9 | paired | -0.00012 | +0.00000 |
| 1 | forward_selection | 9 | paired | -0.00012 | +0.00000 |
| 1 | learned_weights | 9 | paired | -0.01053 | -0.01028 |
| 1 | stacking | 9 | paired | +0.00321 | +0.00315 |
| 1 | threshold | 9 | paired | -0.00333 | -0.00311 |
| 1 | top_k | 9 | paired | -0.00425 | -0.00420 |
| 2 | backward_elimination | 3 | paired | -0.00080 | -0.00081 |
| 2 | best_party | 3 | paired | -0.00428 | -0.00346 |
| 2 | cost_aware | 3 | paired | -0.00339 | -0.00327 |
| 2 | diversity_selection | 3 | paired | -0.00080 | -0.00081 |
| 2 | dynamic_selection | 3 | paired | +0.00442 | +0.00480 |
| 2 | equal_weights | 3 | paired | +0.00179 | +0.00222 |
| 2 | exhaustive_selection | 3 | paired | -0.00080 | -0.00081 |
| 2 | forward_selection | 3 | paired | -0.00080 | -0.00081 |
| 2 | learned_weights | 3 | paired | -0.00525 | -0.00510 |
| 2 | stacking | 3 | paired | +0.00500 | +0.00514 |
| 2 | threshold | 3 | paired | +0.00179 | +0.00222 |
| 2 | top_k | 3 | paired | -0.00339 | -0.00327 |
| 5 | – | 4 | paired | -0.04080 | -0.03936 |
| 6 | – | 9 | paired | -0.03712 | -0.03594 |
| 7 | – | 3 | paired | -0.05836 | -0.05613 |
| 8 | backward_elimination | 4 | paired | -0.00801 | -0.00776 |
| 8 | best_party | 4 | paired | -0.02401 | -0.02265 |
| 8 | cost_aware | 4 | paired | -0.02401 | -0.02265 |
| 8 | diversity_selection | 4 | paired | -0.00398 | -0.00379 |
| 8 | dynamic_selection | 4 | paired | +0.00579 | +0.00628 |
| 8 | equal_weights | 4 | paired | +0.00364 | +0.00420 |
| 8 | exhaustive_selection | 4 | paired | -0.00801 | -0.00776 |
| 8 | forward_selection | 4 | paired | -0.00801 | -0.00776 |
| 8 | learned_weights | 4 | paired | -0.01821 | -0.01738 |
| 8 | stacking | 4 | paired | +0.00134 | +0.00153 |
| 8 | threshold | 4 | paired | +0.00185 | +0.00232 |
| 8 | top_k | 4 | paired | -0.00801 | -0.00776 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00463 | +0.00498 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04543 | -0.04381 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01030 | -0.00977 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01133 | -0.01092 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02180 | -0.02068 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00297 | -0.00286 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00175 | +0.00218 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00297 | -0.00286 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00297 | -0.00286 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00319 | +0.00327 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00163 | -0.00153 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00010 | +0.00048 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00522 | -0.00507 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.2602 | – | backward_elimination 1.8548, best_party 0.6732, cost_aware 1.1613, diversity_selection 1.7580, dynamic_selection 3.0697, equal_weights 3.0688, exhaustive_selection 1.7467, forward_selection 1.7451, learned_weights 3.0298, stacking 3.0548, threshold 2.4547, top_k 1.2738 | – | – |
| 2 | – | – | 13.1668 | – | backward_elimination 1.9739, best_party 0.5967, cost_aware 1.4068, diversity_selection 2.1548, dynamic_selection 4.5217, equal_weights 4.0481, exhaustive_selection 2.7205, forward_selection 2.2130, learned_weights 2.5711, stacking 2.6927, threshold 2.8210, top_k 1.1867 | – | – |
| 3 | – | – | 3.9426 | 0.8547 | – | – | – |
| 4 | – | – | 3.9151 | 0.9151 | – | – | – |
| 5 | – | – | 0.0262 | 0.6765 | – | – | – |
| 6 | – | – | 0.0367 | 0.7174 | – | – | – |
| 7 | – | – | 0.0344 | 0.8179 | – | – | – |
| 8 | – | – | 14.3177 | – | backward_elimination 1.2606, best_party 0.6606, cost_aware 0.6963, diversity_selection 1.9891, dynamic_selection 2.9212, equal_weights 2.8605, exhaustive_selection 1.2615, forward_selection 1.2954, learned_weights 2.8287, stacking 2.8978, threshold 2.3487, top_k 1.3476 | – | – |
| 9 | – | – | 3.8366 | 0.8648 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
