# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49890 | 0.88123 |
| 3 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 4 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 5 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49956 | 0.88566 |
| 5 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52794 | 0.88721 |
| 5 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61165 | 0.89351 |
| 5 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63131 | 0.89351 |
| 5 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62978 | 0.89417 |
| 6 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 6 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 6 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 6 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 6 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48010 | 0.88334 |
| 6 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53908 | 0.88809 |
| 6 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 6 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 6 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52556 | 0.88709 |
| 6 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61545 | 0.88986 |
| 6 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 6 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |
| 7 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 7 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 7 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 7 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 7 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48396 | 0.88400 |
| 7 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51210 | 0.88455 |
| 7 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 7 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 7 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59034 | 0.89262 |
| 7 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63284 | 0.89251 |
| 7 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 7 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 8 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |
| 9 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62705 | 0.89395 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.10778 | -0.01084 |
| 3 | – | 8 | paired | +0.02674 | +0.00288 |
| 5 | backward_elimination | 8 | paired | +0.02674 | +0.00288 |
| 5 | best_party | 8 | paired | +0.02674 | +0.00288 |
| 5 | cost_aware | 8 | paired | +0.02674 | +0.00288 |
| 5 | diversity_selection | 8 | paired | +0.02674 | +0.00288 |
| 5 | dynamic_selection | 8 | paired | -0.10348 | -0.00564 |
| 5 | equal_weights | 8 | paired | -0.07510 | -0.00409 |
| 5 | exhaustive_selection | 8 | paired | +0.02674 | +0.00288 |
| 5 | forward_selection | 8 | paired | +0.02674 | +0.00288 |
| 5 | learned_weights | 8 | paired | +0.00861 | +0.00221 |
| 5 | stacking | 8 | paired | +0.02827 | +0.00221 |
| 5 | threshold | 8 | paired | +0.02674 | +0.00288 |
| 5 | top_k | 8 | paired | +0.02674 | +0.00288 |
| 6 | backward_elimination | 1 | paired | +0.00588 | -0.00088 |
| 6 | best_party | 1 | paired | +0.00588 | -0.00088 |
| 6 | cost_aware | 1 | paired | +0.00588 | -0.00088 |
| 6 | diversity_selection | 1 | paired | +0.00588 | -0.00088 |
| 6 | dynamic_selection | 1 | paired | -0.14107 | -0.01150 |
| 6 | equal_weights | 1 | paired | -0.08210 | -0.00675 |
| 6 | exhaustive_selection | 1 | paired | +0.00588 | -0.00088 |
| 6 | forward_selection | 1 | paired | +0.00588 | -0.00088 |
| 6 | learned_weights | 1 | paired | -0.09561 | -0.00774 |
| 6 | stacking | 1 | paired | -0.00572 | -0.00498 |
| 6 | threshold | 1 | paired | +0.00588 | -0.00088 |
| 6 | top_k | 1 | paired | +0.00588 | -0.00088 |
| 7 | backward_elimination | 4 | paired | +0.00446 | -0.00199 |
| 7 | best_party | 4 | paired | +0.00446 | -0.00199 |
| 7 | cost_aware | 4 | paired | +0.00446 | -0.00199 |
| 7 | diversity_selection | 4 | paired | +0.00446 | -0.00199 |
| 7 | dynamic_selection | 4 | paired | -0.12272 | -0.00807 |
| 7 | equal_weights | 4 | paired | -0.09458 | -0.00752 |
| 7 | exhaustive_selection | 4 | paired | +0.00446 | -0.00199 |
| 7 | forward_selection | 4 | paired | +0.00446 | -0.00199 |
| 7 | learned_weights | 4 | paired | -0.01634 | +0.00055 |
| 7 | stacking | 4 | paired | +0.02616 | +0.00044 |
| 7 | threshold | 4 | paired | +0.00446 | -0.00199 |
| 7 | top_k | 4 | paired | +0.00446 | -0.00199 |
| 9 | – | 1 | paired | +0.00588 | -0.00088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03445 | -0.00166 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08393 | -0.00612 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12242 | -0.00840 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.00000 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02505 | -0.00295 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01623 | -0.00077 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.6241 | 0.1749 | – | – | – |
| 2 | – | – | 0.1526 | 0.1677 | – | 1400832 | – |
| 3 | – | – | 0.1452 | 0.1415 | – | 212992 | – |
| 4 | – | – | 2.7607 | 0.2646 | – | – | – |
| 5 | – | – | 3.3213 | – | backward_elimination 0.1298, best_party 0.1313, cost_aware 0.1261, diversity_selection 0.1255, dynamic_selection 0.2587, equal_weights 0.2668, exhaustive_selection 0.1246, forward_selection 0.1325, learned_weights 0.2726, stacking 0.2566, threshold 0.1293, top_k 0.1296 | 5853184 | – |
| 6 | – | – | 3.3860 | – | backward_elimination 0.2234, best_party 0.1369, cost_aware 0.1186, diversity_selection 0.1144, dynamic_selection 0.2416, equal_weights 0.3131, exhaustive_selection 0.1200, forward_selection 0.1236, learned_weights 0.2492, stacking 0.2485, threshold 0.1244, top_k 0.1139 | 6696960 | – |
| 7 | – | – | 4.0042 | – | backward_elimination 0.1028, best_party 0.0837, cost_aware 0.1078, diversity_selection 0.0928, dynamic_selection 0.2702, equal_weights 0.2551, exhaustive_selection 0.1083, forward_selection 0.1135, learned_weights 0.2410, stacking 0.2324, threshold 0.0884, top_k 0.1000 | 6705152 | – |
| 8 | – | – | 2.3543 | 0.1869 | – | – | – |
| 9 | – | – | 0.0805 | 0.1251 | – | 507904 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
