# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21234 | 0.21988 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.25978 | 0.26129 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21234 | 0.21988 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21040 | 0.21332 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.23468 | 0.54326 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26640 | 0.26450 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.20599 | 0.21045 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24084 | 0.23755 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21569 | 0.21702 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.31796 | 0.32428 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24511 | 0.24692 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29156 | 0.29150 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26204 | 0.53577 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24275 | 0.23927 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29400 | 0.29443 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | +0.00304 | -0.00109 |
| 2 | best_party | 5 | paired | +0.00304 | -0.00109 |
| 2 | cost_aware | 5 | paired | +0.00304 | -0.00109 |
| 2 | diversity_selection | 5 | paired | -0.00031 | +0.00178 |
| 2 | dynamic_selection | 5 | paired | +0.04713 | +0.04319 |
| 2 | equal_weights | 5 | paired | -0.00031 | +0.00178 |
| 2 | exhaustive_selection | 5 | paired | +0.00304 | -0.00109 |
| 2 | forward_selection | 5 | paired | +0.00304 | -0.00109 |
| 2 | learned_weights | 5 | paired | -0.00224 | -0.00479 |
| 2 | stacking | 5 | paired | +0.02203 | +0.32516 |
| 2 | threshold | 5 | paired | +0.00304 | -0.00109 |
| 2 | top_k | 5 | paired | +0.00304 | -0.00109 |
| 3 | backward_elimination | 9 | paired | +0.03859 | +0.03133 |
| 3 | best_party | 9 | paired | +0.03859 | +0.03133 |
| 3 | cost_aware | 9 | paired | +0.03859 | +0.03133 |
| 3 | diversity_selection | 9 | paired | +0.03859 | +0.03133 |
| 3 | dynamic_selection | 9 | paired | +0.06224 | +0.05655 |
| 3 | equal_weights | 9 | paired | +0.00183 | +0.00251 |
| 3 | exhaustive_selection | 9 | paired | +0.03859 | +0.03133 |
| 3 | forward_selection | 9 | paired | +0.03859 | +0.03133 |
| 3 | learned_weights | 9 | paired | +0.03668 | +0.02961 |
| 3 | stacking | 9 | paired | +0.03032 | +0.33460 |
| 3 | threshold | 9 | paired | +0.03859 | +0.03133 |
| 3 | top_k | 9 | paired | +0.03859 | +0.03133 |
| 4 | – | 5 | paired | +0.00304 | -0.00109 |
| 6 | backward_elimination | 1 | paired | +0.04981 | +0.05153 |
| 6 | best_party | 1 | paired | +0.04981 | +0.05153 |
| 6 | cost_aware | 1 | paired | +0.04981 | +0.05153 |
| 6 | diversity_selection | 1 | paired | +0.04981 | +0.05153 |
| 6 | dynamic_selection | 1 | paired | +0.07376 | +0.08138 |
| 6 | equal_weights | 1 | paired | +0.00092 | +0.00401 |
| 6 | exhaustive_selection | 1 | paired | +0.04981 | +0.05153 |
| 6 | forward_selection | 1 | paired | +0.04981 | +0.05153 |
| 6 | learned_weights | 1 | paired | +0.04736 | +0.04859 |
| 6 | stacking | 1 | paired | +0.01785 | +0.29287 |
| 6 | threshold | 1 | paired | +0.04981 | +0.05153 |
| 6 | top_k | 1 | paired | +0.04981 | +0.05153 |
| 7 | – | 9 | paired | +0.03859 | +0.03133 |
| 8 | – | 1 | paired | +0.04981 | +0.05153 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.02727 | +0.02447 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.02936 | +0.02821 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00081 | +0.00277 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.02340 | +0.31754 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.06104 | +0.06037 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.03048 | +0.02726 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.8651 | 1.6729 | – | – | – |
| 2 | – | – | 1.5671 | – | backward_elimination 0.6718, best_party 0.5980, cost_aware 0.6732, diversity_selection 1.0406, dynamic_selection 1.0026, equal_weights 1.2097, exhaustive_selection 0.6810, forward_selection 0.6900, learned_weights 1.1142, stacking 1.1921, threshold 0.7671, top_k 0.7634 | 93184000 | – |
| 3 | – | – | 1.3133 | – | backward_elimination 0.7290, best_party 0.8147, cost_aware 0.7208, diversity_selection 0.6914, dynamic_selection 1.2269, equal_weights 1.1976, exhaustive_selection 0.7755, forward_selection 0.6925, learned_weights 1.0450, stacking 1.3201, threshold 0.6634, top_k 0.6502 | 93573120 | – |
| 4 | – | – | 0.0482 | 0.6798 | – | 12025856 | – |
| 5 | – | – | 4.8164 | 1.6215 | – | – | – |
| 6 | – | – | 2.2527 | – | backward_elimination 0.8778, best_party 0.7686, cost_aware 0.7122, diversity_selection 0.8641, dynamic_selection 1.3075, equal_weights 1.2066, exhaustive_selection 0.7075, forward_selection 0.8219, learned_weights 1.1919, stacking 1.3562, threshold 0.7583, top_k 0.7567 | 96702464 | – |
| 7 | – | – | 0.0551 | 0.6523 | – | 13799424 | – |
| 8 | – | – | 0.0420 | 0.7544 | – | 12324864 | – |
| 9 | – | – | 4.3996 | 1.1401 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
