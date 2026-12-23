# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35521 | 0.52589 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35666 | 0.51683 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35666 | 0.51683 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35666 | 0.51683 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35022 | 0.53646 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32872 | 0.54140 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34450 | 0.53112 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35666 | 0.51683 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35666 | 0.51683 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35270 | 0.53220 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32672 | 0.54932 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34450 | 0.53112 |
| 2 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35666 | 0.51683 |
| 3 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35679 | 0.53993 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35521 | 0.52589 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35521 | 0.52589 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35679 | 0.53993 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32827 | 0.54259 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34780 | 0.53712 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35679 | 0.53993 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35679 | 0.53993 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35468 | 0.53658 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32167 | 0.55151 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34780 | 0.53712 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35679 | 0.53993 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 7 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37246 | 0.53092 |
| 8 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34774 | 0.51277 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37246 | 0.53092 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37246 | 0.53092 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37246 | 0.53092 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36058 | 0.54598 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33460 | 0.55288 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35495 | 0.54681 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37246 | 0.53092 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37246 | 0.53092 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36097 | 0.54583 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32349 | 0.55516 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35495 | 0.54681 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37246 | 0.53092 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.01223 | -0.00902 |
| 2 | backward_elimination | 3 | paired | -0.01118 | -0.02422 |
| 2 | best_party | 3 | paired | -0.01118 | -0.02422 |
| 2 | cost_aware | 3 | paired | -0.01118 | -0.02422 |
| 2 | diversity_selection | 3 | paired | -0.01762 | -0.00460 |
| 2 | dynamic_selection | 3 | paired | -0.03912 | +0.00034 |
| 2 | equal_weights | 3 | paired | -0.02334 | -0.00993 |
| 2 | exhaustive_selection | 3 | paired | -0.01118 | -0.02422 |
| 2 | forward_selection | 3 | paired | -0.01118 | -0.02422 |
| 2 | learned_weights | 3 | paired | -0.01515 | -0.00886 |
| 2 | stacking | 3 | paired | -0.04112 | +0.00827 |
| 2 | threshold | 3 | paired | -0.02334 | -0.00993 |
| 2 | top_k | 3 | paired | -0.01118 | -0.02422 |
| 4 | backward_elimination | 5 | paired | -0.01066 | +0.00502 |
| 4 | best_party | 5 | paired | -0.01223 | -0.00902 |
| 4 | cost_aware | 5 | paired | -0.01223 | -0.00902 |
| 4 | diversity_selection | 5 | paired | -0.01066 | +0.00502 |
| 4 | dynamic_selection | 5 | paired | -0.03917 | +0.00769 |
| 4 | equal_weights | 5 | paired | -0.01965 | +0.00222 |
| 4 | exhaustive_selection | 5 | paired | -0.01066 | +0.00502 |
| 4 | forward_selection | 5 | paired | -0.01066 | +0.00502 |
| 4 | learned_weights | 5 | paired | -0.01276 | +0.00167 |
| 4 | stacking | 5 | paired | -0.04577 | +0.01660 |
| 4 | threshold | 5 | paired | -0.01965 | +0.00222 |
| 4 | top_k | 5 | paired | -0.01066 | +0.00502 |
| 7 | – | 6 | paired | +0.00134 | -0.00854 |
| 8 | – | 3 | paired | -0.02010 | -0.02828 |
| 9 | backward_elimination | 6 | paired | +0.00134 | -0.00854 |
| 9 | best_party | 6 | paired | +0.00134 | -0.00854 |
| 9 | cost_aware | 6 | paired | +0.00134 | -0.00854 |
| 9 | diversity_selection | 6 | paired | -0.01053 | +0.00651 |
| 9 | dynamic_selection | 6 | paired | -0.03651 | +0.01342 |
| 9 | equal_weights | 6 | paired | -0.01616 | +0.00735 |
| 9 | exhaustive_selection | 6 | paired | +0.00134 | -0.00854 |
| 9 | forward_selection | 6 | paired | +0.00134 | -0.00854 |
| 9 | learned_weights | 6 | paired | -0.01014 | +0.00637 |
| 9 | stacking | 6 | paired | -0.04763 | +0.01570 |
| 9 | threshold | 6 | paired | -0.01616 | +0.00735 |
| 9 | top_k | 6 | paired | +0.00134 | -0.00854 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00683 | -0.00925 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01268 | -0.00027 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00735 | -0.01393 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01972 | -0.00012 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01972 | -0.00012 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00735 | -0.01393 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00683 | -0.00925 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03827 | +0.00715 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00683 | -0.00925 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00683 | -0.00925 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04484 | +0.01352 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01294 | +0.00231 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01033 | -0.01528 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5913 | 45.7811 | – | 13082624 | – |
| 2 | – | – | 1.7939 | – | backward_elimination 11.8646, best_party 8.3468, cost_aware 11.1863, diversity_selection 66.7937, dynamic_selection 74.9625, equal_weights 84.1778, exhaustive_selection 10.8782, forward_selection 10.0172, learned_weights 75.4348, stacking 75.1062, threshold 64.5365, top_k 10.4676 | 99401728 | – |
| 3 | – | – | 3.0986 | 57.5908 | – | – | – |
| 4 | – | – | 1.8518 | – | backward_elimination 77.1322, best_party 56.4783, cost_aware 60.2866, diversity_selection 65.1606, dynamic_selection 71.6658, equal_weights 83.6067, exhaustive_selection 70.7532, forward_selection 73.5039, learned_weights 83.5365, stacking 73.8379, threshold 71.5021, top_k 69.9379 | 96641024 | – |
| 5 | – | – | 3.3061 | 58.9870 | – | – | – |
| 6 | – | – | 3.3176 | 55.4886 | – | – | – |
| 7 | – | – | 0.5708 | 45.6050 | – | 12935168 | – |
| 8 | – | – | 0.6334 | 47.9635 | – | 14548992 | – |
| 9 | – | – | 1.7765 | – | backward_elimination 56.2473, best_party 55.8605, cost_aware 57.4916, diversity_selection 71.3610, dynamic_selection 76.7620, equal_weights 80.9529, exhaustive_selection 52.7084, forward_selection 57.9656, learned_weights 81.5617, stacking 84.6285, threshold 74.0692, top_k 59.2020 | 96948224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
