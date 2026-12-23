# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50337 | 0.88345 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52939 | 0.88510 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57554 | 0.88665 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57554 | 0.88665 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62177 | 0.88444 |
| 3 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 3 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 3 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 3 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 3 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51805 | 0.88522 |
| 3 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54414 | 0.88643 |
| 3 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 3 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 3 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.56917 | 0.88577 |
| 3 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55731 | 0.88599 |
| 3 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54414 | 0.88643 |
| 3 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 4 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61813 | 0.88566 |
| 7 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 7 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 7 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 7 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 7 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50834 | 0.88499 |
| 7 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55321 | 0.88809 |
| 7 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 7 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 7 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61397 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59579 | 0.89030 |
| 7 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 7 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65443 | 0.88853 |
| 8 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53726 | 0.87128 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.00786 | -0.00210 |
| 2 | best_party | 9 | paired | +0.00786 | -0.00210 |
| 2 | cost_aware | 9 | paired | +0.00786 | -0.00210 |
| 2 | diversity_selection | 9 | paired | +0.00786 | -0.00210 |
| 2 | dynamic_selection | 9 | paired | -0.11054 | -0.00310 |
| 2 | equal_weights | 9 | paired | -0.08452 | -0.00144 |
| 2 | exhaustive_selection | 9 | paired | +0.00786 | -0.00210 |
| 2 | forward_selection | 9 | paired | +0.00786 | -0.00210 |
| 2 | learned_weights | 9 | paired | -0.03837 | +0.00011 |
| 2 | stacking | 9 | paired | -0.03837 | +0.00011 |
| 2 | threshold | 9 | paired | +0.00786 | -0.00210 |
| 2 | top_k | 9 | paired | +0.00786 | -0.00210 |
| 3 | backward_elimination | 5 | paired | -0.00826 | -0.00144 |
| 3 | best_party | 5 | paired | -0.00826 | -0.00144 |
| 3 | cost_aware | 5 | paired | -0.00826 | -0.00144 |
| 3 | diversity_selection | 5 | paired | -0.00826 | -0.00144 |
| 3 | dynamic_selection | 5 | paired | -0.10834 | -0.00188 |
| 3 | equal_weights | 5 | paired | -0.08225 | -0.00066 |
| 3 | exhaustive_selection | 5 | paired | -0.00826 | -0.00144 |
| 3 | forward_selection | 5 | paired | -0.00826 | -0.00144 |
| 3 | learned_weights | 5 | paired | -0.05722 | -0.00133 |
| 3 | stacking | 5 | paired | -0.06908 | -0.00111 |
| 3 | threshold | 5 | paired | -0.08225 | -0.00066 |
| 3 | top_k | 5 | paired | -0.00826 | -0.00144 |
| 4 | – | 1 | paired | +0.03960 | +0.00365 |
| 6 | – | 5 | paired | -0.00826 | -0.00144 |
| 7 | backward_elimination | 1 | paired | +0.03960 | +0.00365 |
| 7 | best_party | 1 | paired | +0.03960 | +0.00365 |
| 7 | cost_aware | 1 | paired | +0.03960 | +0.00365 |
| 7 | diversity_selection | 1 | paired | +0.03960 | +0.00365 |
| 7 | dynamic_selection | 1 | paired | -0.10649 | +0.00011 |
| 7 | equal_weights | 1 | paired | -0.06163 | +0.00321 |
| 7 | exhaustive_selection | 1 | paired | +0.03960 | +0.00365 |
| 7 | forward_selection | 1 | paired | +0.03960 | +0.00365 |
| 7 | learned_weights | 1 | paired | -0.00087 | +0.00542 |
| 7 | stacking | 1 | paired | -0.01905 | +0.00542 |
| 7 | threshold | 1 | paired | +0.03960 | +0.00365 |
| 7 | top_k | 1 | paired | +0.03960 | +0.00365 |
| 8 | – | 9 | paired | -0.07665 | -0.01526 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01510 | -0.00435 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03215 | +0.00140 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01306 | +0.00004 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07613 | +0.00037 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01306 | +0.00004 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04217 | +0.00147 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10846 | -0.00162 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01306 | +0.00004 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01160 | +0.00029 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01306 | +0.00004 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01306 | +0.00004 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01306 | +0.00004 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01306 | +0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1309 | 1.2233 | – | – | – |
| 2 | – | – | 0.1674 | – | backward_elimination 0.9773, best_party 0.6287, cost_aware 0.6415, diversity_selection 0.6575, dynamic_selection 1.5500, equal_weights 1.2562, exhaustive_selection 0.6196, forward_selection 0.6250, learned_weights 1.2967, stacking 1.2468, threshold 0.7120, top_k 0.6999 | 5664768 | – |
| 3 | – | – | 0.1592 | – | backward_elimination 1.0283, best_party 0.9017, cost_aware 0.7603, diversity_selection 1.0223, dynamic_selection 1.9755, equal_weights 1.9613, exhaustive_selection 1.0178, forward_selection 1.0182, learned_weights 1.9851, stacking 1.9492, threshold 1.9963, top_k 1.0397 | 6250496 | – |
| 4 | – | – | 0.0267 | 0.9619 | – | 40960 | – |
| 5 | – | – | 0.1295 | 1.3538 | – | – | – |
| 6 | – | – | 0.0287 | 1.0053 | – | 667648 | – |
| 7 | – | – | 0.1589 | – | backward_elimination 0.9459, best_party 0.6862, cost_aware 1.0329, diversity_selection 0.9933, dynamic_selection 2.2486, equal_weights 1.8845, exhaustive_selection 1.0817, forward_selection 1.1249, learned_weights 1.9235, stacking 2.1929, threshold 1.0673, top_k 1.0197 | 5484544 | – |
| 8 | – | – | 0.0276 | 0.9779 | – | 24576 | – |
| 9 | – | – | 0.1605 | 1.3085 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
