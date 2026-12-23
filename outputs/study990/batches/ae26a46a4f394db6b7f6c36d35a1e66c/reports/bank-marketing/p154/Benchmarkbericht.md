# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 1 | bank-marketing | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 1 | bank-marketing | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 1 | bank-marketing | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 1 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50916 | 0.88499 |
| 1 | bank-marketing | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55747 | 0.88831 |
| 1 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 1 | bank-marketing | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 1 | bank-marketing | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55793 | 0.88809 |
| 1 | bank-marketing | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59378 | 0.88853 |
| 1 | bank-marketing | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55747 | 0.88831 |
| 1 | bank-marketing | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 2 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 2 | bank-marketing | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 2 | bank-marketing | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 2 | bank-marketing | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 2 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 2 | bank-marketing | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 2 | bank-marketing | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58715 | 0.88555 |
| 2 | bank-marketing | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.59663 | 0.88477 |
| 2 | bank-marketing | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 2 | bank-marketing | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 3 | bank-marketing | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63833 | 0.88157 |
| 4 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 5 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60314 | 0.88909 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.03452 | +0.01095 |
| 1 | best_party | 4 | paired | -0.03452 | +0.01095 |
| 1 | cost_aware | 4 | paired | -0.03452 | +0.01095 |
| 1 | diversity_selection | 4 | paired | -0.03452 | +0.01095 |
| 1 | dynamic_selection | 4 | paired | -0.12851 | +0.00686 |
| 1 | equal_weights | 4 | paired | -0.08019 | +0.01017 |
| 1 | exhaustive_selection | 4 | paired | -0.03452 | +0.01095 |
| 1 | forward_selection | 4 | paired | -0.03452 | +0.01095 |
| 1 | learned_weights | 4 | paired | -0.07973 | +0.00995 |
| 1 | stacking | 4 | paired | -0.04388 | +0.01039 |
| 1 | threshold | 4 | paired | -0.08019 | +0.01017 |
| 1 | top_k | 4 | paired | -0.03452 | +0.01095 |
| 2 | backward_elimination | 5 | paired | +0.16940 | -0.00144 |
| 2 | best_party | 5 | paired | +0.16940 | -0.00144 |
| 2 | cost_aware | 5 | paired | +0.16940 | -0.00144 |
| 2 | diversity_selection | 5 | paired | +0.16940 | -0.00144 |
| 2 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 5 | paired | +0.16940 | -0.00144 |
| 2 | forward_selection | 5 | paired | +0.16940 | -0.00144 |
| 2 | learned_weights | 5 | paired | +0.11822 | +0.00254 |
| 2 | stacking | 5 | paired | +0.12770 | +0.00177 |
| 2 | threshold | 5 | paired | +0.16940 | -0.00144 |
| 2 | top_k | 5 | paired | +0.16940 | -0.00144 |
| 3 | – | 5 | paired | +0.16940 | -0.00144 |
| 6 | backward_elimination | 9 | paired | -0.16492 | +0.00608 |
| 6 | best_party | 9 | paired | -0.16492 | +0.00608 |
| 6 | cost_aware | 9 | paired | -0.16492 | +0.00608 |
| 6 | diversity_selection | 9 | paired | -0.16492 | +0.00608 |
| 6 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 6 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 6 | exhaustive_selection | 9 | paired | -0.16492 | +0.00608 |
| 6 | forward_selection | 9 | paired | -0.16492 | +0.00608 |
| 6 | learned_weights | 9 | paired | -0.16492 | +0.00608 |
| 6 | stacking | 9 | paired | -0.16492 | +0.00608 |
| 6 | threshold | 9 | paired | -0.16492 | +0.00608 |
| 6 | top_k | 9 | paired | -0.16492 | +0.00608 |
| 7 | – | 9 | paired | -0.16492 | +0.00608 |
| 8 | – | 4 | paired | -0.03452 | +0.01095 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04214 | +0.00619 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02703 | +0.00608 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08170 | +0.00542 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09781 | +0.00431 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02524 | +0.00494 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | +0.00520 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 38.9188 | – | backward_elimination 0.0837, best_party 0.0310, cost_aware 0.0313, diversity_selection 0.0321, dynamic_selection 0.0719, equal_weights 0.0709, exhaustive_selection 0.0210, forward_selection 0.0268, learned_weights 0.1038, stacking 0.2698, threshold 0.0660, top_k 0.0338 | 6348800 | – |
| 2 | – | – | 20.6524 | – | backward_elimination 0.0629, best_party 0.0510, cost_aware 0.0392, diversity_selection 0.0349, dynamic_selection 0.0508, equal_weights 0.0608, exhaustive_selection 0.0335, forward_selection 0.0368, learned_weights 0.0634, stacking 0.0590, threshold 0.0415, top_k 0.0369 | 5726208 | – |
| 3 | – | – | 0.0158 | 0.0411 | – | 630784 | – |
| 4 | – | – | 21.4694 | 0.0547 | – | – | – |
| 5 | – | – | 0.2968 | 0.0503 | – | – | – |
| 6 | – | – | 0.4229 | – | backward_elimination 0.0437, best_party 0.0449, cost_aware 0.0323, diversity_selection 0.0269, dynamic_selection 0.0525, equal_weights 0.0550, exhaustive_selection 0.0318, forward_selection 0.0298, learned_weights 0.0578, stacking 0.0602, threshold 0.0754, top_k 0.0356 | 5451776 | – |
| 7 | – | – | 0.0173 | 0.0359 | – | 208896 | – |
| 8 | – | – | 0.0349 | 0.0338 | – | 139264 | – |
| 9 | – | – | 20.0007 | 0.0491 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
