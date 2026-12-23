# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.45339 | 0.54525 |
| 3 | otto-group | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47926 | 0.56787 |
| 3 | otto-group | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47926 | 0.56787 |
| 3 | otto-group | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47926 | 0.56787 |
| 3 | otto-group | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46985 | 0.51786 |
| 3 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.52001 | 0.64189 |
| 3 | otto-group | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46985 | 0.51786 |
| 3 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47926 | 0.56787 |
| 3 | otto-group | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47926 | 0.56787 |
| 3 | otto-group | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48774 | 0.57579 |
| 3 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54519 | 0.66516 |
| 3 | otto-group | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46985 | 0.51786 |
| 3 | otto-group | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47926 | 0.56787 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47926 | 0.56787 |
| 7 | otto-group | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44538 | 0.49887 |
| 8 | otto-group | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 8 | otto-group | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46140 | 0.55721 |
| 8 | otto-group | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 8 | otto-group | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 8 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49531 | 0.62209 |
| 8 | otto-group | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 8 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 8 | otto-group | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 8 | otto-group | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47334 | 0.56674 |
| 8 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51896 | 0.66306 |
| 8 | otto-group | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 8 | otto-group | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48484 | 0.56028 |
| 9 | otto-group | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.45339 | 0.54525 |
| 9 | otto-group | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49947 | 0.63623 |
| 9 | otto-group | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46853 | 0.55923 |
| 9 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51347 | 0.66185 |
| 9 | otto-group | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |
| 9 | otto-group | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48244 | 0.55462 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.07759 | -0.06828 |
| 3 | backward_elimination | 5 | paired | -0.05905 | -0.04929 |
| 3 | best_party | 5 | paired | -0.05905 | -0.04929 |
| 3 | cost_aware | 5 | paired | -0.05905 | -0.04929 |
| 3 | diversity_selection | 5 | paired | -0.06847 | -0.09931 |
| 3 | dynamic_selection | 5 | paired | -0.01831 | +0.02473 |
| 3 | equal_weights | 5 | paired | -0.06847 | -0.09931 |
| 3 | exhaustive_selection | 5 | paired | -0.05905 | -0.04929 |
| 3 | forward_selection | 5 | paired | -0.05905 | -0.04929 |
| 3 | learned_weights | 5 | paired | -0.05058 | -0.04137 |
| 3 | stacking | 5 | paired | +0.00687 | +0.04800 |
| 3 | threshold | 5 | paired | -0.06847 | -0.09931 |
| 3 | top_k | 5 | paired | -0.05905 | -0.04929 |
| 6 | – | 5 | paired | -0.05905 | -0.04929 |
| 7 | – | 1 | paired | -0.08691 | -0.11417 |
| 8 | backward_elimination | 1 | paired | -0.04745 | -0.05276 |
| 8 | best_party | 1 | paired | -0.07089 | -0.05583 |
| 8 | cost_aware | 1 | paired | -0.04745 | -0.05276 |
| 8 | diversity_selection | 1 | paired | -0.04745 | -0.05276 |
| 8 | dynamic_selection | 1 | paired | -0.03698 | +0.00905 |
| 8 | equal_weights | 1 | paired | -0.04745 | -0.05276 |
| 8 | exhaustive_selection | 1 | paired | -0.04745 | -0.05276 |
| 8 | forward_selection | 1 | paired | -0.04745 | -0.05276 |
| 8 | learned_weights | 1 | paired | -0.05895 | -0.04630 |
| 8 | stacking | 1 | paired | -0.01333 | +0.05002 |
| 8 | threshold | 1 | paired | -0.04745 | -0.05276 |
| 8 | top_k | 1 | paired | -0.04745 | -0.05276 |
| 9 | backward_elimination | 4 | paired | -0.04854 | -0.05890 |
| 9 | best_party | 4 | paired | -0.07759 | -0.06828 |
| 9 | cost_aware | 4 | paired | -0.04854 | -0.05890 |
| 9 | diversity_selection | 4 | paired | -0.04854 | -0.05890 |
| 9 | dynamic_selection | 4 | paired | -0.03152 | +0.02271 |
| 9 | equal_weights | 4 | paired | -0.04854 | -0.05890 |
| 9 | exhaustive_selection | 4 | paired | -0.04854 | -0.05890 |
| 9 | forward_selection | 4 | paired | -0.04854 | -0.05890 |
| 9 | learned_weights | 4 | paired | -0.06245 | -0.05430 |
| 9 | stacking | 4 | paired | -0.01751 | +0.04832 |
| 9 | threshold | 4 | paired | -0.04854 | -0.05890 |
| 9 | top_k | 4 | paired | -0.04854 | -0.05890 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05482 | -0.07032 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06918 | -0.05780 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02894 | +0.01883 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05482 | -0.07032 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05733 | -0.04732 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07452 | -0.07725 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05168 | -0.05365 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00799 | +0.04878 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05482 | -0.07032 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3990 | 0.3356 | – | – | – |
| 2 | – | – | 0.0408 | 0.1905 | – | 4001792 | – |
| 3 | – | – | 0.3583 | – | backward_elimination 0.2062, best_party 0.1650, cost_aware 0.1714, diversity_selection 0.2964, dynamic_selection 0.3752, equal_weights 0.2720, exhaustive_selection 0.1776, forward_selection 0.1423, learned_weights 0.3461, stacking 0.2731, threshold 0.2912, top_k 0.1389 | 10960896 | – |
| 4 | – | – | 0.4196 | 0.3379 | – | – | – |
| 5 | – | – | 0.6310 | 0.3046 | – | – | – |
| 6 | – | – | 0.0281 | 0.1461 | – | 1376256 | – |
| 7 | – | – | 0.0496 | 0.1904 | – | 2740224 | – |
| 8 | – | – | 0.3323 | – | backward_elimination 0.4467, best_party 0.1614, cost_aware 0.3265, diversity_selection 0.2905, dynamic_selection 0.2880, equal_weights 0.3092, exhaustive_selection 0.2614, forward_selection 0.2853, learned_weights 0.2705, stacking 0.4370, threshold 0.2629, top_k 0.3636 | 12267520 | – |
| 9 | – | – | 0.3436 | – | backward_elimination 0.3005, best_party 0.1353, cost_aware 0.2849, diversity_selection 0.2973, dynamic_selection 0.4562, equal_weights 0.3866, exhaustive_selection 0.2430, forward_selection 0.2619, learned_weights 0.3232, stacking 0.3963, threshold 0.3469, top_k 0.2723 | 13344768 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
