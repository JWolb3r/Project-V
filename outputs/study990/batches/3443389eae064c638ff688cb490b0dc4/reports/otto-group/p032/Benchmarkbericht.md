# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44538 | 0.49887 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 5 | otto-group | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46140 | 0.55721 |
| 5 | otto-group | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 5 | otto-group | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 5 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49531 | 0.62209 |
| 5 | otto-group | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 5 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 5 | otto-group | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 5 | otto-group | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47334 | 0.56674 |
| 5 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51896 | 0.66306 |
| 5 | otto-group | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 5 | otto-group | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48484 | 0.56028 |
| 6 | otto-group | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.45339 | 0.54525 |
| 7 | otto-group | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47926 | 0.56787 |
| 8 | otto-group | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 8 | otto-group | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.45339 | 0.54525 |
| 8 | otto-group | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 8 | otto-group | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 8 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49947 | 0.63623 |
| 8 | otto-group | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 8 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 8 | otto-group | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 8 | otto-group | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46853 | 0.55923 |
| 8 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51347 | 0.66185 |
| 8 | otto-group | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 8 | otto-group | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47926 | 0.56787 |
| 9 | otto-group | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47926 | 0.56787 |
| 9 | otto-group | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47926 | 0.56787 |
| 9 | otto-group | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46985 | 0.51786 |
| 9 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52001 | 0.64189 |
| 9 | otto-group | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46985 | 0.51786 |
| 9 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47926 | 0.56787 |
| 9 | otto-group | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47926 | 0.56787 |
| 9 | otto-group | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48774 | 0.57579 |
| 9 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54519 | 0.66516 |
| 9 | otto-group | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.46985 | 0.51786 |
| 9 | otto-group | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47926 | 0.56787 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.08691 | -0.11417 |
| 5 | backward_elimination | 1 | paired | -0.04745 | -0.05276 |
| 5 | best_party | 1 | paired | -0.07089 | -0.05583 |
| 5 | cost_aware | 1 | paired | -0.04745 | -0.05276 |
| 5 | diversity_selection | 1 | paired | -0.04745 | -0.05276 |
| 5 | dynamic_selection | 1 | paired | -0.03698 | +0.00905 |
| 5 | equal_weights | 1 | paired | -0.04745 | -0.05276 |
| 5 | exhaustive_selection | 1 | paired | -0.04745 | -0.05276 |
| 5 | forward_selection | 1 | paired | -0.04745 | -0.05276 |
| 5 | learned_weights | 1 | paired | -0.05895 | -0.04630 |
| 5 | stacking | 1 | paired | -0.01333 | +0.05002 |
| 5 | threshold | 1 | paired | -0.04745 | -0.05276 |
| 5 | top_k | 1 | paired | -0.04745 | -0.05276 |
| 6 | – | 2 | paired | -0.07759 | -0.06828 |
| 7 | – | 4 | paired | -0.05905 | -0.04929 |
| 8 | backward_elimination | 2 | paired | -0.04854 | -0.05890 |
| 8 | best_party | 2 | paired | -0.07759 | -0.06828 |
| 8 | cost_aware | 2 | paired | -0.04854 | -0.05890 |
| 8 | diversity_selection | 2 | paired | -0.04854 | -0.05890 |
| 8 | dynamic_selection | 2 | paired | -0.03152 | +0.02271 |
| 8 | equal_weights | 2 | paired | -0.04854 | -0.05890 |
| 8 | exhaustive_selection | 2 | paired | -0.04854 | -0.05890 |
| 8 | forward_selection | 2 | paired | -0.04854 | -0.05890 |
| 8 | learned_weights | 2 | paired | -0.06245 | -0.05430 |
| 8 | stacking | 2 | paired | -0.01751 | +0.04832 |
| 8 | threshold | 2 | paired | -0.04854 | -0.05890 |
| 8 | top_k | 2 | paired | -0.04854 | -0.05890 |
| 9 | backward_elimination | 4 | paired | -0.05905 | -0.04929 |
| 9 | best_party | 4 | paired | -0.05905 | -0.04929 |
| 9 | cost_aware | 4 | paired | -0.05905 | -0.04929 |
| 9 | diversity_selection | 4 | paired | -0.06847 | -0.09931 |
| 9 | dynamic_selection | 4 | paired | -0.01831 | +0.02473 |
| 9 | equal_weights | 4 | paired | -0.06847 | -0.09931 |
| 9 | exhaustive_selection | 4 | paired | -0.05905 | -0.04929 |
| 9 | forward_selection | 4 | paired | -0.05905 | -0.04929 |
| 9 | learned_weights | 4 | paired | -0.05058 | -0.04137 |
| 9 | stacking | 4 | paired | +0.00687 | +0.04800 |
| 9 | threshold | 4 | paired | -0.06847 | -0.09931 |
| 9 | top_k | 4 | paired | -0.05905 | -0.04929 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07452 | -0.07725 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05482 | -0.07032 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05482 | -0.07032 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05482 | -0.07032 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02894 | +0.01883 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06918 | -0.05780 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05733 | -0.04732 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00799 | +0.04878 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3940 | 0.3427 | – | – | – |
| 2 | – | – | 0.6753 | 0.3996 | – | – | – |
| 3 | – | – | 0.0427 | 0.2011 | – | 1900544 | – |
| 4 | – | – | 0.5384 | 0.4503 | – | – | – |
| 5 | – | – | 0.6367 | – | backward_elimination 0.4307, best_party 0.1601, cost_aware 0.2861, diversity_selection 0.3262, dynamic_selection 0.2838, equal_weights 0.3405, exhaustive_selection 0.3138, forward_selection 0.3025, learned_weights 0.2653, stacking 0.2912, threshold 0.3080, top_k 0.3173 | 12185600 | – |
| 6 | – | – | 0.0393 | 0.3262 | – | 2891776 | – |
| 7 | – | – | 0.0572 | 0.1612 | – | 1044480 | – |
| 8 | – | – | 0.4503 | – | backward_elimination 0.2516, best_party 0.1562, cost_aware 0.3137, diversity_selection 0.2464, dynamic_selection 0.3264, equal_weights 0.2693, exhaustive_selection 0.2798, forward_selection 0.3250, learned_weights 0.2490, stacking 0.2654, threshold 0.3085, top_k 0.3466 | 13533184 | – |
| 9 | – | – | 0.4501 | – | backward_elimination 0.1413, best_party 0.1254, cost_aware 0.1779, diversity_selection 0.2496, dynamic_selection 0.4226, equal_weights 0.5598, exhaustive_selection 0.1757, forward_selection 0.1630, learned_weights 0.2599, stacking 0.4148, threshold 0.2900, top_k 0.1541 | 10989568 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
