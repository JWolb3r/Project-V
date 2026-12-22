# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60895 | 0.89085 |
| 2 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60895 | 0.89085 |
| 2 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60895 | 0.89085 |
| 2 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60895 | 0.89085 |
| 2 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51707 | 0.88732 |
| 2 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53416 | 0.88842 |
| 2 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60895 | 0.89085 |
| 2 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60895 | 0.89085 |
| 2 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58171 | 0.89251 |
| 2 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61795 | 0.89229 |
| 2 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58442 | 0.89273 |
| 2 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60895 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 3 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 3 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 3 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 3 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52401 | 0.88709 |
| 3 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55571 | 0.89008 |
| 3 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 3 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 3 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53021 | 0.88721 |
| 3 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62071 | 0.89130 |
| 3 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57964 | 0.89174 |
| 3 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 4 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59090 | 0.89052 |
| 5 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52485 | 0.88190 |
| 6 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51209 | 0.88201 |
| 7 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 8 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60842 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60842 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60842 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60842 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53582 | 0.88676 |
| 8 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55716 | 0.88798 |
| 8 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60842 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60842 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57328 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61300 | 0.89119 |
| 8 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58669 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60842 | 0.89041 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.01091 | -0.00376 |
| 2 | best_party | 9 | paired | -0.01091 | -0.00376 |
| 2 | cost_aware | 9 | paired | -0.01091 | -0.00376 |
| 2 | diversity_selection | 9 | paired | -0.01091 | -0.00376 |
| 2 | dynamic_selection | 9 | paired | -0.10279 | -0.00730 |
| 2 | equal_weights | 9 | paired | -0.08570 | -0.00619 |
| 2 | exhaustive_selection | 9 | paired | -0.01091 | -0.00376 |
| 2 | forward_selection | 9 | paired | -0.01091 | -0.00376 |
| 2 | learned_weights | 9 | paired | -0.03815 | -0.00210 |
| 2 | stacking | 9 | paired | -0.00191 | -0.00232 |
| 2 | threshold | 9 | paired | -0.03544 | -0.00188 |
| 2 | top_k | 9 | paired | -0.01091 | -0.00376 |
| 3 | backward_elimination | 1 | paired | -0.01699 | -0.00166 |
| 3 | best_party | 1 | paired | -0.01699 | -0.00166 |
| 3 | cost_aware | 1 | paired | -0.01699 | -0.00166 |
| 3 | diversity_selection | 1 | paired | -0.01699 | -0.00166 |
| 3 | dynamic_selection | 1 | paired | -0.08388 | -0.00509 |
| 3 | equal_weights | 1 | paired | -0.05218 | -0.00210 |
| 3 | exhaustive_selection | 1 | paired | -0.01699 | -0.00166 |
| 3 | forward_selection | 1 | paired | -0.01699 | -0.00166 |
| 3 | learned_weights | 1 | paired | -0.07768 | -0.00498 |
| 3 | stacking | 1 | paired | +0.01282 | -0.00088 |
| 3 | threshold | 1 | paired | -0.02825 | -0.00044 |
| 3 | top_k | 1 | paired | -0.01699 | -0.00166 |
| 4 | – | 1 | paired | -0.01699 | -0.00166 |
| 5 | – | 9 | paired | -0.09501 | -0.01272 |
| 6 | – | 7 | paired | -0.08840 | -0.00851 |
| 8 | backward_elimination | 7 | paired | +0.00793 | -0.00011 |
| 8 | best_party | 7 | paired | +0.00793 | -0.00011 |
| 8 | cost_aware | 7 | paired | +0.00793 | -0.00011 |
| 8 | diversity_selection | 7 | paired | +0.00793 | -0.00011 |
| 8 | dynamic_selection | 7 | paired | -0.06467 | -0.00376 |
| 8 | equal_weights | 7 | paired | -0.04333 | -0.00254 |
| 8 | exhaustive_selection | 7 | paired | +0.00793 | -0.00011 |
| 8 | forward_selection | 7 | paired | +0.00793 | -0.00011 |
| 8 | learned_weights | 7 | paired | -0.02720 | -0.00066 |
| 8 | stacking | 7 | paired | +0.01251 | +0.00066 |
| 8 | threshold | 7 | paired | -0.01380 | -0.00011 |
| 8 | top_k | 7 | paired | +0.00793 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08378 | -0.00538 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00666 | -0.00184 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00666 | -0.00184 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06680 | -0.00763 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00666 | -0.00184 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04768 | -0.00258 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00666 | -0.00184 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00666 | -0.00184 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06040 | -0.00361 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02583 | -0.00081 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00781 | -0.00085 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00666 | -0.00184 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00666 | -0.00184 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9920 | 0.0628 | – | – | – |
| 2 | – | – | 1.8478 | – | backward_elimination 0.0526, best_party 0.0514, cost_aware 0.0515, diversity_selection 0.0494, dynamic_selection 0.1503, equal_weights 0.1529, exhaustive_selection 0.0515, forward_selection 0.0496, learned_weights 0.1513, stacking 0.1498, threshold 0.1005, top_k 0.0520 | – | – |
| 3 | – | – | 1.8636 | – | backward_elimination 0.0561, best_party 0.0545, cost_aware 0.0539, diversity_selection 0.0544, dynamic_selection 0.1526, equal_weights 0.1543, exhaustive_selection 0.0534, forward_selection 0.0536, learned_weights 0.1523, stacking 0.1501, threshold 0.1066, top_k 0.0569 | – | – |
| 4 | – | – | 0.0212 | 0.0604 | – | – | – |
| 5 | – | – | 0.0198 | 0.0552 | – | – | – |
| 6 | – | – | 0.0194 | 0.0592 | – | – | – |
| 7 | – | – | 1.0035 | 0.0620 | – | – | – |
| 8 | – | – | 1.8764 | – | backward_elimination 0.0454, best_party 0.0440, cost_aware 0.0436, diversity_selection 0.0441, dynamic_selection 0.1613, equal_weights 0.1579, exhaustive_selection 0.0441, forward_selection 0.0450, learned_weights 0.1588, stacking 0.1561, threshold 0.1054, top_k 0.0455 | – | – |
| 9 | – | – | 0.9865 | 0.0618 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
