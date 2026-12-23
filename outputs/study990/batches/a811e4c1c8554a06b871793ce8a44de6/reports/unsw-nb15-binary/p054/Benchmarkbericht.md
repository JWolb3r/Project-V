# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80741 | 0.82113 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75054 | 0.75998 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79773 | 0.81133 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79773 | 0.81133 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77993 | 0.79038 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76067 | 0.76815 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80741 | 0.82113 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79773 | 0.81133 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77600 | 0.78447 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79065 | 0.80063 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79773 | 0.81133 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79773 | 0.81133 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60230 | 0.60230 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46091 | 0.69518 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79979 | 0.82613 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75671 | 0.79977 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75671 | 0.79977 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75671 | 0.79977 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58343 | 0.72725 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79979 | 0.82613 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79979 | 0.82613 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75671 | 0.79977 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75478 | 0.79566 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77975 | 0.81234 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75671 | 0.79977 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79979 | 0.82613 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70587 | 0.70823 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60230 | 0.60230 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70185 | 0.70421 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70587 | 0.70823 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.75971 | 0.76686 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70315 | 0.70684 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70587 | 0.70823 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70587 | 0.70823 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70276 | 0.70530 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70396 | 0.70654 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60230 | 0.60230 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70742 | 0.71010 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47447 | 0.69234 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.18568 | +0.19931 |
| 2 | best_party | 9 | paired | +0.12881 | +0.13817 |
| 2 | cost_aware | 9 | paired | +0.17600 | +0.18951 |
| 2 | diversity_selection | 9 | paired | +0.17600 | +0.18951 |
| 2 | dynamic_selection | 9 | paired | +0.15820 | +0.16856 |
| 2 | equal_weights | 9 | paired | +0.13894 | +0.14634 |
| 2 | exhaustive_selection | 9 | paired | +0.18568 | +0.19931 |
| 2 | forward_selection | 9 | paired | +0.17600 | +0.18951 |
| 2 | learned_weights | 9 | paired | +0.15427 | +0.16265 |
| 2 | stacking | 9 | paired | +0.16892 | +0.17882 |
| 2 | threshold | 9 | paired | +0.17600 | +0.18951 |
| 2 | top_k | 9 | paired | +0.17600 | +0.18951 |
| 3 | – | 1 | paired | -0.01976 | -0.01984 |
| 4 | – | 8 | paired | -0.16080 | +0.07338 |
| 5 | backward_elimination | 8 | paired | +0.17807 | +0.20433 |
| 5 | best_party | 8 | paired | +0.13500 | +0.17797 |
| 5 | cost_aware | 8 | paired | +0.13500 | +0.17797 |
| 5 | diversity_selection | 8 | paired | +0.13500 | +0.17797 |
| 5 | dynamic_selection | 8 | paired | -0.03828 | +0.10545 |
| 5 | equal_weights | 8 | paired | +0.17807 | +0.20433 |
| 5 | exhaustive_selection | 8 | paired | +0.17807 | +0.20433 |
| 5 | forward_selection | 8 | paired | +0.13500 | +0.17797 |
| 5 | learned_weights | 8 | paired | +0.13306 | +0.17386 |
| 5 | stacking | 8 | paired | +0.15804 | +0.19054 |
| 5 | threshold | 8 | paired | +0.13500 | +0.17797 |
| 5 | top_k | 8 | paired | +0.17807 | +0.20433 |
| 6 | backward_elimination | 1 | paired | +0.08381 | +0.08608 |
| 6 | best_party | 1 | paired | -0.01976 | -0.01984 |
| 6 | cost_aware | 1 | paired | +0.07979 | +0.08207 |
| 6 | diversity_selection | 1 | paired | +0.08381 | +0.08608 |
| 6 | dynamic_selection | 1 | paired | +0.13765 | +0.14472 |
| 6 | equal_weights | 1 | paired | +0.08109 | +0.08470 |
| 6 | exhaustive_selection | 1 | paired | +0.08381 | +0.08608 |
| 6 | forward_selection | 1 | paired | +0.08381 | +0.08608 |
| 6 | learned_weights | 1 | paired | +0.08070 | +0.08316 |
| 6 | stacking | 1 | paired | +0.08190 | +0.08440 |
| 6 | threshold | 1 | paired | -0.01976 | -0.01984 |
| 6 | top_k | 1 | paired | +0.08536 | +0.08796 |
| 7 | – | 9 | paired | -0.14727 | +0.07052 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09708 | +0.11588 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14648 | +0.16060 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14919 | +0.16324 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13026 | +0.14985 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13629 | +0.15125 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13160 | +0.15119 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14919 | +0.16324 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12268 | +0.13989 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13270 | +0.14512 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08586 | +0.13958 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13160 | +0.15119 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10928 | +0.04135 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08135 | +0.09876 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2309 | 3.6133 | – | – | – |
| 2 | – | – | 1.5609 | – | backward_elimination 4.1545, best_party 0.4389, cost_aware 0.8146, diversity_selection 0.6851, dynamic_selection 3.6345, equal_weights 4.4958, exhaustive_selection 3.3641, forward_selection 1.0995, learned_weights 4.2193, stacking 4.3666, threshold 0.8274, top_k 0.8969 | 25841664 | – |
| 3 | – | – | 0.0850 | 1.0617 | – | 4009984 | – |
| 4 | – | – | 0.0928 | 0.6546 | – | 5087232 | – |
| 5 | – | – | 1.6817 | – | backward_elimination 4.4945, best_party 0.3847, cost_aware 0.4452, diversity_selection 0.3881, dynamic_selection 4.1839, equal_weights 3.7671, exhaustive_selection 4.2187, forward_selection 0.3430, learned_weights 4.4850, stacking 4.6508, threshold 0.4745, top_k 4.2839 | 23310336 | – |
| 6 | – | – | 1.6585 | – | backward_elimination 3.7228, best_party 0.4831, cost_aware 2.8102, diversity_selection 3.3204, dynamic_selection 4.4446, equal_weights 3.6074, exhaustive_selection 3.6967, forward_selection 3.2574, learned_weights 3.7699, stacking 4.2553, threshold 0.3854, top_k 3.7441 | 24866816 | – |
| 7 | – | – | 0.0425 | 0.7040 | – | 2887680 | – |
| 8 | – | – | 1.0953 | 2.4118 | – | – | – |
| 9 | – | – | 1.2007 | 2.6739 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
