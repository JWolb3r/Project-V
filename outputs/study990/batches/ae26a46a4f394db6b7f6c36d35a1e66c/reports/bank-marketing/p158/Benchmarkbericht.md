# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 1 | bank-marketing | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 1 | bank-marketing | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 1 | bank-marketing | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 1 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 1 | bank-marketing | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 1 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 1 | bank-marketing | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 1 | bank-marketing | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60856 | 0.89185 |
| 1 | bank-marketing | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61054 | 0.89174 |
| 1 | bank-marketing | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 1 | bank-marketing | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61560 | 0.89163 |
| 2 | bank-marketing | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60799 | 0.88787 |
| 3 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 3 | bank-marketing | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 3 | bank-marketing | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 3 | bank-marketing | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 3 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 3 | bank-marketing | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 3 | bank-marketing | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 3 | bank-marketing | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 4 | bank-marketing | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66868 | 0.87825 |
| 5 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 6 | bank-marketing | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61961 | 0.88687 |
| 8 | bank-marketing | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61961 | 0.88687 |
| 8 | bank-marketing | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61961 | 0.88687 |
| 8 | bank-marketing | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61961 | 0.88687 |
| 8 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55997 | 0.89097 |
| 8 | bank-marketing | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59676 | 0.89262 |
| 8 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61961 | 0.88687 |
| 8 | bank-marketing | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61961 | 0.88687 |
| 8 | bank-marketing | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59676 | 0.89262 |
| 8 | bank-marketing | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 8 | bank-marketing | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59676 | 0.89262 |
| 8 | bank-marketing | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61961 | 0.88687 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01825 | +0.01471 |
| 1 | best_party | 9 | paired | -0.01825 | +0.01471 |
| 1 | cost_aware | 9 | paired | -0.01825 | +0.01471 |
| 1 | diversity_selection | 9 | paired | -0.01825 | +0.01471 |
| 1 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 1 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 1 | exhaustive_selection | 9 | paired | -0.01825 | +0.01471 |
| 1 | forward_selection | 9 | paired | -0.01825 | +0.01471 |
| 1 | learned_weights | 9 | paired | -0.02529 | +0.01493 |
| 1 | stacking | 9 | paired | -0.02331 | +0.01482 |
| 1 | threshold | 9 | paired | -0.01825 | +0.01471 |
| 1 | top_k | 9 | paired | -0.01825 | +0.01471 |
| 2 | – | 7 | paired | +0.13905 | +0.00487 |
| 3 | backward_elimination | 5 | paired | +0.03102 | +0.00011 |
| 3 | best_party | 5 | paired | +0.03102 | +0.00011 |
| 3 | cost_aware | 5 | paired | +0.03102 | +0.00011 |
| 3 | diversity_selection | 5 | paired | +0.03102 | +0.00011 |
| 3 | dynamic_selection | 5 | paired | -0.16873 | +0.00487 |
| 3 | equal_weights | 5 | paired | -0.16873 | +0.00487 |
| 3 | exhaustive_selection | 5 | paired | +0.03102 | +0.00011 |
| 3 | forward_selection | 5 | paired | +0.03102 | +0.00011 |
| 3 | learned_weights | 5 | paired | -0.16873 | +0.00487 |
| 3 | stacking | 5 | paired | -0.16873 | +0.00487 |
| 3 | threshold | 5 | paired | +0.03102 | +0.00011 |
| 3 | top_k | 5 | paired | +0.03102 | +0.00011 |
| 4 | – | 5 | paired | +0.03102 | +0.00011 |
| 6 | – | 9 | paired | -0.16492 | +0.00608 |
| 8 | backward_elimination | 7 | paired | +0.15067 | +0.00387 |
| 8 | best_party | 7 | paired | +0.15067 | +0.00387 |
| 8 | cost_aware | 7 | paired | +0.15067 | +0.00387 |
| 8 | diversity_selection | 7 | paired | +0.15067 | +0.00387 |
| 8 | dynamic_selection | 7 | paired | +0.09104 | +0.00796 |
| 8 | equal_weights | 7 | paired | +0.12782 | +0.00962 |
| 8 | exhaustive_selection | 7 | paired | +0.15067 | +0.00387 |
| 8 | forward_selection | 7 | paired | +0.15067 | +0.00387 |
| 8 | learned_weights | 7 | paired | +0.12782 | +0.00962 |
| 8 | stacking | 7 | paired | +0.14291 | +0.00851 |
| 8 | threshold | 7 | paired | +0.12782 | +0.00962 |
| 8 | top_k | 7 | paired | +0.15067 | +0.00387 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06861 | +0.00686 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08087 | +0.00630 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04686 | +0.00815 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05448 | +0.00623 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05448 | +0.00623 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01637 | +0.00940 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05448 | +0.00623 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05448 | +0.00623 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.02207 | +0.00981 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05448 | +0.00623 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05448 | +0.00623 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05448 | +0.00623 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00172 | +0.00369 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.0462 | – | backward_elimination 0.0480, best_party 0.0413, cost_aware 0.0412, diversity_selection 0.0366, dynamic_selection 0.0992, equal_weights 0.1207, exhaustive_selection 0.0429, forward_selection 0.0418, learned_weights 0.1405, stacking 0.0952, threshold 0.0528, top_k 0.0270 | 6184960 | – |
| 2 | – | – | 0.0339 | 0.0374 | – | 585728 | – |
| 3 | – | – | 19.4618 | – | backward_elimination 0.0370, best_party 0.0565, cost_aware 0.0451, diversity_selection 0.0464, dynamic_selection 0.1069, equal_weights 0.0887, exhaustive_selection 0.0855, forward_selection 0.0341, learned_weights 0.0690, stacking 0.0876, threshold 0.0478, top_k 0.0473 | 5660672 | – |
| 4 | – | – | 0.0167 | 0.0400 | – | 188416 | – |
| 5 | – | – | 21.3871 | 0.0461 | – | – | – |
| 6 | – | – | 0.0340 | 0.0364 | – | 20480 | – |
| 7 | – | – | 0.2997 | 0.0586 | – | – | – |
| 8 | – | – | 38.8283 | – | backward_elimination 0.0454, best_party 0.0387, cost_aware 0.0335, diversity_selection 0.0342, dynamic_selection 0.0923, equal_weights 0.0770, exhaustive_selection 0.0358, forward_selection 0.0256, learned_weights 0.0882, stacking 0.0631, threshold 0.0693, top_k 0.0230 | 5120000 | – |
| 9 | – | – | 21.2980 | 0.0610 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
