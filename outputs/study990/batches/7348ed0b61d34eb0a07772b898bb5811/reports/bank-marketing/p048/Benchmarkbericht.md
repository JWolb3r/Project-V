# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64792 | 0.86796 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61867 | 0.86155 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64792 | 0.86796 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64792 | 0.86796 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53066 | 0.88289 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61868 | 0.87770 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64792 | 0.86796 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64792 | 0.86796 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61809 | 0.87681 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54294 | 0.88499 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61868 | 0.87770 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64792 | 0.86796 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64926 | 0.87526 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60942 | 0.87416 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64926 | 0.87526 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64926 | 0.87526 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54230 | 0.88422 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61014 | 0.87283 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64926 | 0.87526 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64926 | 0.87526 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61310 | 0.87548 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56374 | 0.88400 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61014 | 0.87283 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64926 | 0.87526 |
| 6 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57394 | 0.78834 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65923 | 0.86564 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61718 | 0.85071 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65923 | 0.86564 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65923 | 0.86564 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55344 | 0.88610 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62908 | 0.87659 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65923 | 0.86564 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65923 | 0.86564 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63042 | 0.87670 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56152 | 0.88632 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62908 | 0.87659 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.65923 | 0.86564 |
| 8 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59507 | 0.82782 |
| 9 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59364 | 0.82981 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00900 | +0.02366 |
| 2 | best_party | 1 | paired | -0.03825 | +0.01725 |
| 2 | cost_aware | 1 | paired | -0.00900 | +0.02366 |
| 2 | diversity_selection | 1 | paired | -0.00900 | +0.02366 |
| 2 | dynamic_selection | 1 | paired | -0.12627 | +0.03859 |
| 2 | equal_weights | 1 | paired | -0.03825 | +0.03340 |
| 2 | exhaustive_selection | 1 | paired | -0.00900 | +0.02366 |
| 2 | forward_selection | 1 | paired | -0.00900 | +0.02366 |
| 2 | learned_weights | 1 | paired | -0.03884 | +0.03251 |
| 2 | stacking | 1 | paired | -0.11399 | +0.04069 |
| 2 | threshold | 1 | paired | -0.03825 | +0.03340 |
| 2 | top_k | 1 | paired | -0.00900 | +0.02366 |
| 5 | backward_elimination | 3 | paired | +0.00091 | +0.03738 |
| 5 | best_party | 3 | paired | -0.03893 | +0.03627 |
| 5 | cost_aware | 3 | paired | +0.00091 | +0.03738 |
| 5 | diversity_selection | 3 | paired | +0.00091 | +0.03738 |
| 5 | dynamic_selection | 3 | paired | -0.10605 | +0.04633 |
| 5 | equal_weights | 3 | paired | -0.03821 | +0.03494 |
| 5 | exhaustive_selection | 3 | paired | +0.00091 | +0.03738 |
| 5 | forward_selection | 3 | paired | +0.00091 | +0.03738 |
| 5 | learned_weights | 3 | paired | -0.03525 | +0.03760 |
| 5 | stacking | 3 | paired | -0.08461 | +0.04611 |
| 5 | threshold | 3 | paired | -0.03821 | +0.03494 |
| 5 | top_k | 3 | paired | +0.00091 | +0.03738 |
| 6 | – | 1 | paired | -0.08299 | -0.05595 |
| 7 | backward_elimination | 4 | paired | -0.00355 | +0.01736 |
| 7 | best_party | 4 | paired | -0.04560 | +0.00243 |
| 7 | cost_aware | 4 | paired | -0.00355 | +0.01736 |
| 7 | diversity_selection | 4 | paired | -0.00355 | +0.01736 |
| 7 | dynamic_selection | 4 | paired | -0.10934 | +0.03782 |
| 7 | equal_weights | 4 | paired | -0.03370 | +0.02831 |
| 7 | exhaustive_selection | 4 | paired | -0.00355 | +0.01736 |
| 7 | forward_selection | 4 | paired | -0.00355 | +0.01736 |
| 7 | learned_weights | 4 | paired | -0.03236 | +0.02842 |
| 7 | stacking | 4 | paired | -0.10126 | +0.03804 |
| 7 | threshold | 4 | paired | -0.03370 | +0.02831 |
| 7 | top_k | 4 | paired | -0.00355 | +0.01736 |
| 8 | – | 4 | paired | -0.06771 | -0.02046 |
| 9 | – | 3 | paired | -0.05471 | -0.00807 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00388 | +0.02613 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09995 | +0.04162 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00388 | +0.02613 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00388 | +0.02613 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00388 | +0.02613 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00388 | +0.02613 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06847 | -0.02816 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03672 | +0.03222 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11389 | +0.04092 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00388 | +0.02613 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03548 | +0.03284 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03672 | +0.03222 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04093 | +0.01865 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2630 | 0.0790 | – | – | – |
| 2 | – | – | 0.2241 | – | backward_elimination 0.1266, best_party 0.0417, cost_aware 0.0629, diversity_selection 0.1130, dynamic_selection 0.1511, equal_weights 0.1126, exhaustive_selection 0.0632, forward_selection 0.1157, learned_weights 0.0952, stacking 0.0893, threshold 0.1556, top_k 0.0432 | 5054464 | – |
| 3 | – | – | 0.1965 | 0.0718 | – | – | – |
| 4 | – | – | 0.2464 | 0.0894 | – | – | – |
| 5 | – | – | 0.2614 | – | backward_elimination 0.0671, best_party 0.0495, cost_aware 0.0586, diversity_selection 0.0826, dynamic_selection 0.1388, equal_weights 0.0844, exhaustive_selection 0.0588, forward_selection 0.0618, learned_weights 0.1529, stacking 0.1327, threshold 0.1571, top_k 0.0631 | 5541888 | – |
| 6 | – | – | 0.0179 | 0.0411 | – | 1818624 | – |
| 7 | – | – | 0.1979 | – | backward_elimination 0.1166, best_party 0.0435, cost_aware 0.0715, diversity_selection 0.1178, dynamic_selection 0.1006, equal_weights 0.1315, exhaustive_selection 0.0880, forward_selection 0.1111, learned_weights 0.1231, stacking 0.1227, threshold 0.1698, top_k 0.1811 | 6647808 | – |
| 8 | – | – | 0.0237 | 0.0349 | – | 1380352 | – |
| 9 | – | – | 0.0182 | 0.0325 | – | 192512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
