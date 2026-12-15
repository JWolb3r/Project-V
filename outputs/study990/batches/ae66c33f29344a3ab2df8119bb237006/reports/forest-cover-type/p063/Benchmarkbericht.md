# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66627 | 0.78879 |
| 2 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58480 | 0.78229 |
| 2 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73193 | 0.80354 |
| 2 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 2 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65590 | 0.78530 |
| 3 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 4 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 5 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66857 | 0.79723 |
| 5 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53069 | 0.78179 |
| 5 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.75619 | 0.81240 |
| 5 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 5 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 6 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66530 | 0.78957 |
| 6 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55578 | 0.77063 |
| 6 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.75538 | 0.80433 |
| 6 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 6 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66508 | 0.78665 |
| 7 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66773 | 0.79638 |
| 8 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29164 | 0.56752 |
| 9 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00647 | +0.00297 |
| 2 | best_party | 1 | paired | +0.00647 | +0.00297 |
| 2 | cost_aware | 1 | paired | +0.00647 | +0.00297 |
| 2 | diversity_selection | 1 | paired | +0.00647 | +0.00297 |
| 2 | dynamic_selection | 1 | paired | +0.01685 | +0.00646 |
| 2 | equal_weights | 1 | paired | -0.06462 | -0.00003 |
| 2 | exhaustive_selection | 1 | paired | +0.00647 | +0.00297 |
| 2 | forward_selection | 1 | paired | +0.00647 | +0.00297 |
| 2 | learned_weights | 1 | paired | +0.00647 | +0.00297 |
| 2 | stacking | 1 | paired | +0.08251 | +0.02121 |
| 2 | threshold | 1 | paired | +0.00647 | +0.00297 |
| 2 | top_k | 1 | paired | +0.00647 | +0.00297 |
| 4 | – | 9 | paired | +0.01188 | +0.00802 |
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
| 6 | backward_elimination | 9 | paired | +0.01188 | +0.00802 |
| 6 | best_party | 9 | paired | +0.01188 | +0.00802 |
| 6 | cost_aware | 9 | paired | +0.01188 | +0.00802 |
| 6 | diversity_selection | 9 | paired | +0.01188 | +0.00802 |
| 6 | dynamic_selection | 9 | paired | +0.01209 | +0.01094 |
| 6 | equal_weights | 9 | paired | -0.09742 | -0.00799 |
| 6 | exhaustive_selection | 9 | paired | +0.01188 | +0.00802 |
| 6 | forward_selection | 9 | paired | +0.01188 | +0.00802 |
| 6 | learned_weights | 9 | paired | +0.01188 | +0.00802 |
| 6 | stacking | 9 | paired | +0.10218 | +0.02570 |
| 6 | threshold | 9 | paired | +0.01188 | +0.00802 |
| 6 | top_k | 9 | paired | +0.01188 | +0.00802 |
| 7 | – | 3 | paired | +0.01817 | +0.01153 |
| 8 | – | 1 | paired | -0.35779 | -0.21481 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01598 | +0.00993 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01217 | +0.00751 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09711 | +0.02482 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09364 | -0.00370 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10925 | -0.06509 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 55.1522 | 2.7280 | – | – | – |
| 2 | – | – | 84.4939 | – | backward_elimination 2.0706, best_party 1.9150, cost_aware 1.9124, diversity_selection 1.9073, dynamic_selection 3.5785, equal_weights 3.7857, exhaustive_selection 1.9113, forward_selection 2.0550, learned_weights 3.9875, stacking 3.6280, threshold 2.1051, top_k 2.0107 | 21069824 | – |
| 3 | – | – | 58.1505 | 2.4990 | – | – | – |
| 4 | – | – | 0.7306 | 2.2492 | – | 20041728 | – |
| 5 | – | – | 76.8375 | – | backward_elimination 2.1024, best_party 2.3196, cost_aware 2.2301, diversity_selection 1.9842, dynamic_selection 3.1445, equal_weights 3.2816, exhaustive_selection 2.1324, forward_selection 2.1791, learned_weights 2.8359, stacking 3.0956, threshold 2.0242, top_k 2.1495 | 21266432 | – |
| 6 | – | – | 94.3671 | – | backward_elimination 2.1993, best_party 2.0508, cost_aware 1.9370, diversity_selection 1.8795, dynamic_selection 3.9282, equal_weights 3.6717, exhaustive_selection 2.1597, forward_selection 2.2908, learned_weights 3.4793, stacking 4.0485, threshold 1.9974, top_k 1.9691 | 20447232 | – |
| 7 | – | – | 0.5035 | 2.9860 | – | 14848000 | – |
| 8 | – | – | 0.3375 | 2.3280 | – | 11206656 | – |
| 9 | – | – | 64.0869 | 2.6478 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
