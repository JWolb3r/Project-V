# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87576 | 0.88485 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77251 | 0.78051 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80786 | 0.81567 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87576 | 0.88485 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88718 | 0.89766 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87576 | 0.88485 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87576 | 0.88485 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87576 | 0.88485 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87407 | 0.88326 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88023 | 0.88959 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87576 | 0.88485 |
| 2 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87576 | 0.88485 |
| 3 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86918 | 0.87902 |
| 4 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86954 | 0.87951 |
| 5 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 6 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86740 | 0.87743 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87213 | 0.88109 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.76679 | 0.77780 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80948 | 0.81711 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87213 | 0.88109 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87289 | 0.88378 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87213 | 0.88109 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87213 | 0.88109 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87213 | 0.88109 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82182 | 0.83151 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87524 | 0.88438 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87213 | 0.88109 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87213 | 0.88109 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87886 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79467 | 0.80308 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81158 | 0.81882 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87886 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88789 | 0.89740 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87886 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87886 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87886 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81815 | 0.82635 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87391 | 0.88311 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87886 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87886 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | +0.01010 | +0.01007 |
| 2 | best_party | 5 | paired | -0.09315 | -0.09426 |
| 2 | cost_aware | 5 | paired | -0.05780 | -0.05910 |
| 2 | diversity_selection | 5 | paired | +0.01010 | +0.01007 |
| 2 | dynamic_selection | 5 | paired | +0.02153 | +0.02289 |
| 2 | equal_weights | 5 | paired | +0.01010 | +0.01007 |
| 2 | exhaustive_selection | 5 | paired | +0.01010 | +0.01007 |
| 2 | forward_selection | 5 | paired | +0.01010 | +0.01007 |
| 2 | learned_weights | 5 | paired | +0.00841 | +0.00848 |
| 2 | stacking | 5 | paired | +0.01457 | +0.01481 |
| 2 | threshold | 5 | paired | +0.01010 | +0.01007 |
| 2 | top_k | 5 | paired | +0.01010 | +0.01007 |
| 3 | – | 5 | paired | +0.00352 | +0.00424 |
| 4 | – | 1 | paired | +0.00444 | +0.00530 |
| 6 | – | 8 | paired | +0.00151 | +0.00244 |
| 7 | backward_elimination | 8 | paired | +0.00624 | +0.00610 |
| 7 | best_party | 8 | paired | -0.09910 | -0.09718 |
| 7 | cost_aware | 8 | paired | -0.05641 | -0.05788 |
| 7 | diversity_selection | 8 | paired | +0.00624 | +0.00610 |
| 7 | dynamic_selection | 8 | paired | +0.00700 | +0.00879 |
| 7 | equal_weights | 8 | paired | +0.00624 | +0.00610 |
| 7 | exhaustive_selection | 8 | paired | +0.00624 | +0.00610 |
| 7 | forward_selection | 8 | paired | +0.00624 | +0.00610 |
| 7 | learned_weights | 8 | paired | -0.04408 | -0.04348 |
| 7 | stacking | 8 | paired | +0.00935 | +0.00939 |
| 7 | threshold | 8 | paired | +0.00624 | +0.00610 |
| 7 | top_k | 8 | paired | +0.00624 | +0.00610 |
| 9 | backward_elimination | 1 | paired | +0.00475 | +0.00465 |
| 9 | best_party | 1 | paired | -0.07042 | -0.07114 |
| 9 | cost_aware | 1 | paired | -0.05352 | -0.05539 |
| 9 | diversity_selection | 1 | paired | +0.00475 | +0.00465 |
| 9 | dynamic_selection | 1 | paired | +0.02279 | +0.02319 |
| 9 | equal_weights | 1 | paired | +0.00475 | +0.00465 |
| 9 | exhaustive_selection | 1 | paired | +0.00475 | +0.00465 |
| 9 | forward_selection | 1 | paired | +0.00475 | +0.00465 |
| 9 | learned_weights | 1 | paired | -0.04695 | -0.04786 |
| 9 | stacking | 1 | paired | +0.00881 | +0.00890 |
| 9 | threshold | 1 | paired | +0.00475 | +0.00465 |
| 9 | top_k | 1 | paired | +0.00475 | +0.00465 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00703 | +0.00694 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01710 | +0.01829 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00703 | +0.00694 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00703 | +0.00694 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00703 | +0.00694 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02754 | -0.02762 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05591 | -0.05746 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00316 | +0.00400 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01091 | +0.01103 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00703 | +0.00694 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00703 | +0.00694 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00703 | +0.00694 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08756 | -0.08753 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5990 | 218.7132 | – | – | – |
| 2 | – | – | 1.3322 | – | backward_elimination 249.6506, best_party 19.9719, cost_aware 77.3818, diversity_selection 245.6314, dynamic_selection 243.2018, equal_weights 245.1473, exhaustive_selection 233.2882, forward_selection 229.0252, learned_weights 258.0089, stacking 254.8058, threshold 234.6386, top_k 208.4286 | 26398720 | – |
| 3 | – | – | 0.2813 | 173.6646 | – | 3772416 | – |
| 4 | – | – | 0.2527 | 174.4400 | – | 2985984 | – |
| 5 | – | – | 0.5613 | 194.7363 | – | – | – |
| 6 | – | – | 0.2784 | 173.5252 | – | 3973120 | – |
| 7 | – | – | 1.3639 | – | backward_elimination 196.4394, best_party 22.6484, cost_aware 84.6131, diversity_selection 249.4757, dynamic_selection 258.3965, equal_weights 260.1673, exhaustive_selection 239.6181, forward_selection 258.5291, learned_weights 254.6361, stacking 246.8469, threshold 246.2128, top_k 230.6138 | 23891968 | – |
| 8 | – | – | 0.5556 | 203.8892 | – | – | – |
| 9 | – | – | 1.4827 | – | backward_elimination 242.5738, best_party 56.7350, cost_aware 210.5544, diversity_selection 235.7041, dynamic_selection 226.9249, equal_weights 234.0537, exhaustive_selection 236.1348, forward_selection 251.2790, learned_weights 261.2596, stacking 249.7205, threshold 243.6089, top_k 236.8929 | 24084480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
