# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29164 | 0.56752 |
| 3 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 4 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66857 | 0.79723 |
| 5 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53069 | 0.78179 |
| 5 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.75619 | 0.81240 |
| 5 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66773 | 0.79638 |
| 6 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66627 | 0.78879 |
| 6 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58480 | 0.78229 |
| 6 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.73193 | 0.80354 |
| 6 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 6 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65590 | 0.78530 |
| 7 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66530 | 0.78957 |
| 7 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55578 | 0.77063 |
| 7 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.75538 | 0.80433 |
| 7 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 8 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66508 | 0.78665 |
| 9 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.35779 | -0.21481 |
| 4 | – | 3 | paired | +0.01817 | +0.01153 |
| 5 | backward_elimination | 3 | paired | +0.01817 | +0.01153 |
| 5 | best_party | 3 | paired | +0.01817 | +0.01153 |
| 5 | cost_aware | 3 | paired | +0.01817 | +0.01153 |
| 5 | diversity_selection | 3 | paired | +0.01817 | +0.01153 |
| 5 | dynamic_selection | 3 | paired | +0.01901 | +0.01237 |
| 5 | equal_weights | 3 | paired | -0.11887 | -0.00306 |
| 5 | exhaustive_selection | 3 | paired | +0.01817 | +0.01153 |
| 5 | forward_selection | 3 | paired | +0.01817 | +0.01153 |
| 5 | learned_weights | 3 | paired | +0.01817 | +0.01153 |
| 5 | stacking | 3 | paired | +0.10663 | +0.02755 |
| 5 | threshold | 3 | paired | +0.01817 | +0.01153 |
| 5 | top_k | 3 | paired | +0.01817 | +0.01153 |
| 6 | backward_elimination | 1 | paired | +0.00647 | +0.00297 |
| 6 | best_party | 1 | paired | +0.00647 | +0.00297 |
| 6 | cost_aware | 1 | paired | +0.00647 | +0.00297 |
| 6 | diversity_selection | 1 | paired | +0.00647 | +0.00297 |
| 6 | dynamic_selection | 1 | paired | +0.01685 | +0.00646 |
| 6 | equal_weights | 1 | paired | -0.06462 | -0.00003 |
| 6 | exhaustive_selection | 1 | paired | +0.00647 | +0.00297 |
| 6 | forward_selection | 1 | paired | +0.00647 | +0.00297 |
| 6 | learned_weights | 1 | paired | +0.00647 | +0.00297 |
| 6 | stacking | 1 | paired | +0.08251 | +0.02121 |
| 6 | threshold | 1 | paired | +0.00647 | +0.00297 |
| 6 | top_k | 1 | paired | +0.00647 | +0.00297 |
| 7 | backward_elimination | 9 | paired | +0.01188 | +0.00802 |
| 7 | best_party | 9 | paired | +0.01188 | +0.00802 |
| 7 | cost_aware | 9 | paired | +0.01188 | +0.00802 |
| 7 | diversity_selection | 9 | paired | +0.01188 | +0.00802 |
| 7 | dynamic_selection | 9 | paired | +0.01209 | +0.01094 |
| 7 | equal_weights | 9 | paired | -0.09742 | -0.00799 |
| 7 | exhaustive_selection | 9 | paired | +0.01188 | +0.00802 |
| 7 | forward_selection | 9 | paired | +0.01188 | +0.00802 |
| 7 | learned_weights | 9 | paired | +0.01188 | +0.00802 |
| 7 | stacking | 9 | paired | +0.10218 | +0.02570 |
| 7 | threshold | 9 | paired | +0.01188 | +0.00802 |
| 7 | top_k | 9 | paired | +0.01188 | +0.00802 |
| 8 | – | 9 | paired | +0.01188 | +0.00802 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09711 | +0.02482 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10925 | -0.06509 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01598 | +0.00993 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09364 | -0.00370 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 55.7258 | 2.7451 | – | – | – |
| 2 | – | – | 0.4015 | 1.6447 | – | 11665408 | – |
| 3 | – | – | 57.8491 | 2.1175 | – | – | – |
| 4 | – | – | 0.4492 | 2.4689 | – | 14139392 | – |
| 5 | – | – | 77.8715 | – | backward_elimination 2.3291, best_party 2.0757, cost_aware 2.0987, diversity_selection 2.3062, dynamic_selection 3.3544, equal_weights 3.1885, exhaustive_selection 2.2534, forward_selection 2.2710, learned_weights 2.9906, stacking 3.1742, threshold 2.0693, top_k 2.4675 | 20385792 | – |
| 6 | – | – | 87.9366 | – | backward_elimination 1.7807, best_party 2.0731, cost_aware 1.8171, diversity_selection 1.8062, dynamic_selection 3.4256, equal_weights 3.5698, exhaustive_selection 1.9502, forward_selection 2.0996, learned_weights 3.7854, stacking 3.9984, threshold 1.9581, top_k 2.2053 | 21880832 | – |
| 7 | – | – | 97.5113 | – | backward_elimination 2.2024, best_party 1.9712, cost_aware 2.3030, diversity_selection 2.0801, dynamic_selection 3.7180, equal_weights 4.1058, exhaustive_selection 2.2863, forward_selection 1.9082, learned_weights 3.6009, stacking 3.3033, threshold 1.9228, top_k 1.9582 | 24174592 | – |
| 8 | – | – | 0.4724 | 2.1236 | – | 19202048 | – |
| 9 | – | – | 66.0978 | 2.6361 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
