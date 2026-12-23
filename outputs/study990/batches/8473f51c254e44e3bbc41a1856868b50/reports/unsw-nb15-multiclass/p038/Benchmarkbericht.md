# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21089 | 0.51232 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20524 | 0.50844 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20524 | 0.50844 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21089 | 0.51232 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21493 | 0.52092 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21089 | 0.51232 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21089 | 0.51232 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21089 | 0.51232 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20529 | 0.50859 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.22678 | 0.64331 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21089 | 0.51232 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21089 | 0.51232 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23471 | 0.50449 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23471 | 0.50449 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23471 | 0.50449 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.22704 | 0.50450 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23119 | 0.52826 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.22704 | 0.50450 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23471 | 0.50449 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23471 | 0.50449 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23470 | 0.50449 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25732 | 0.64008 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23471 | 0.50449 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23471 | 0.50449 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.18297 | 0.36807 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20524 | 0.50844 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.24220 | 0.52641 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20024 | 0.43385 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26319 | 0.51457 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25930 | 0.67537 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26318 | 0.51266 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.19357 | 0.42158 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.00101 | -0.01291 |
| 1 | best_party | 6 | paired | -0.00666 | -0.01680 |
| 1 | cost_aware | 6 | paired | -0.00666 | -0.01680 |
| 1 | diversity_selection | 6 | paired | -0.00101 | -0.01291 |
| 1 | dynamic_selection | 6 | paired | +0.00304 | -0.00432 |
| 1 | equal_weights | 6 | paired | -0.00101 | -0.01291 |
| 1 | exhaustive_selection | 6 | paired | -0.00101 | -0.01291 |
| 1 | forward_selection | 6 | paired | -0.00101 | -0.01291 |
| 1 | learned_weights | 6 | paired | -0.00661 | -0.01664 |
| 1 | stacking | 6 | paired | +0.01488 | +0.11807 |
| 1 | threshold | 6 | paired | -0.00101 | -0.01291 |
| 1 | top_k | 6 | paired | -0.00101 | -0.01291 |
| 3 | backward_elimination | 8 | paired | +0.02342 | -0.02442 |
| 3 | best_party | 8 | paired | +0.02342 | -0.02442 |
| 3 | cost_aware | 8 | paired | +0.02342 | -0.02442 |
| 3 | diversity_selection | 8 | paired | +0.01575 | -0.02441 |
| 3 | dynamic_selection | 8 | paired | +0.01991 | -0.00066 |
| 3 | equal_weights | 8 | paired | +0.01575 | -0.02441 |
| 3 | exhaustive_selection | 8 | paired | +0.02342 | -0.02442 |
| 3 | forward_selection | 8 | paired | +0.02342 | -0.02442 |
| 3 | learned_weights | 8 | paired | +0.02341 | -0.02442 |
| 3 | stacking | 8 | paired | +0.04603 | +0.11117 |
| 3 | threshold | 8 | paired | +0.02342 | -0.02442 |
| 3 | top_k | 8 | paired | +0.02342 | -0.02442 |
| 4 | – | 2 | paired | -0.03039 | -0.15766 |
| 5 | – | 6 | paired | -0.00666 | -0.01680 |
| 7 | backward_elimination | 2 | paired | +0.04982 | -0.01307 |
| 7 | best_party | 2 | paired | +0.04982 | -0.01307 |
| 7 | cost_aware | 2 | paired | +0.04982 | -0.01307 |
| 7 | diversity_selection | 2 | paired | +0.04982 | -0.01307 |
| 7 | dynamic_selection | 2 | paired | +0.02884 | +0.00068 |
| 7 | equal_weights | 2 | paired | -0.01312 | -0.09188 |
| 7 | exhaustive_selection | 2 | paired | +0.04982 | -0.01307 |
| 7 | forward_selection | 2 | paired | +0.04982 | -0.01307 |
| 7 | learned_weights | 2 | paired | +0.04983 | -0.01116 |
| 7 | stacking | 2 | paired | +0.04594 | +0.14964 |
| 7 | threshold | 2 | paired | +0.04982 | -0.01307 |
| 7 | top_k | 2 | paired | +0.04982 | -0.01307 |
| 9 | – | 8 | paired | -0.01772 | -0.10733 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02152 | -0.01680 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02220 | -0.01810 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01726 | -0.00143 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02408 | -0.01680 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.03562 | +0.12629 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02221 | -0.01741 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00054 | -0.04307 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02408 | -0.01680 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02408 | -0.01680 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02408 | -0.01680 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02220 | -0.01810 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01825 | -0.09393 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.02408 | -0.01680 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2633 | – | backward_elimination 10.3580, best_party 7.9612, cost_aware 7.4775, diversity_selection 9.3778, dynamic_selection 9.8092, equal_weights 10.5158, exhaustive_selection 9.7985, forward_selection 10.6857, learned_weights 11.7362, stacking 10.4658, threshold 11.0766, top_k 11.5055 | 25079808 | – |
| 2 | – | – | 1.1547 | 7.7097 | – | – | – |
| 3 | – | – | 1.4916 | – | backward_elimination 3.0606, best_party 1.8048, cost_aware 2.1861, diversity_selection 8.6144, dynamic_selection 9.7368, equal_weights 10.1815, exhaustive_selection 3.0669, forward_selection 2.2967, learned_weights 9.8038, stacking 9.9884, threshold 1.7793, top_k 1.3174 | 24944640 | – |
| 4 | – | – | 0.1050 | 7.6266 | – | 4005888 | – |
| 5 | – | – | 0.2357 | 7.8022 | – | 2985984 | – |
| 6 | – | – | 1.6660 | 7.6293 | – | – | – |
| 7 | – | – | 1.2822 | – | backward_elimination 1.7792, best_party 1.2763, cost_aware 1.8401, diversity_selection 1.8496, dynamic_selection 9.4968, equal_weights 9.2266, exhaustive_selection 1.2486, forward_selection 1.4010, learned_weights 10.0772, stacking 9.3511, threshold 1.8827, top_k 1.4153 | 25239552 | – |
| 8 | – | – | 1.1880 | 8.5251 | – | – | – |
| 9 | – | – | 0.1094 | 8.3922 | – | 4485120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
