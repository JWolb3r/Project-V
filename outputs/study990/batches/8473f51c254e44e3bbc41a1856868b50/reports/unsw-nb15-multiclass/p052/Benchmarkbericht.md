# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19500 | 0.40981 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21676 | 0.49022 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20428 | 0.49795 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21676 | 0.49022 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21676 | 0.49022 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24947 | 0.52330 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21172 | 0.45047 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21676 | 0.49022 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21676 | 0.49022 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21862 | 0.47184 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31752 | 0.67417 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20428 | 0.49795 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21676 | 0.49022 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21378 | 0.42171 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18632 | 0.35882 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21378 | 0.42171 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21378 | 0.42171 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24876 | 0.53638 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19371 | 0.37677 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21378 | 0.42171 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21378 | 0.42171 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.22328 | 0.42913 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32197 | 0.67554 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18632 | 0.35882 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21378 | 0.42171 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19974 | 0.44959 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18868 | 0.38732 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18868 | 0.38732 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20377 | 0.41922 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20786 | 0.49427 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.15466 | 0.30161 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19974 | 0.44959 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19974 | 0.44959 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.11213 | 0.24877 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32642 | 0.69016 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18868 | 0.38732 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19519 | 0.39555 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.16842 | 0.29523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18632 | 0.35882 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01690 | -0.11542 |
| 3 | backward_elimination | 9 | paired | +0.00547 | -0.03870 |
| 3 | best_party | 9 | paired | -0.00701 | -0.03096 |
| 3 | cost_aware | 9 | paired | +0.00547 | -0.03870 |
| 3 | diversity_selection | 9 | paired | +0.00547 | -0.03870 |
| 3 | dynamic_selection | 9 | paired | +0.03819 | -0.00561 |
| 3 | equal_weights | 9 | paired | +0.00043 | -0.07845 |
| 3 | exhaustive_selection | 9 | paired | +0.00547 | -0.03870 |
| 3 | forward_selection | 9 | paired | +0.00547 | -0.03870 |
| 3 | learned_weights | 9 | paired | +0.00734 | -0.05707 |
| 3 | stacking | 9 | paired | +0.10623 | +0.14526 |
| 3 | threshold | 9 | paired | -0.00701 | -0.03096 |
| 3 | top_k | 9 | paired | +0.00547 | -0.03870 |
| 5 | backward_elimination | 1 | paired | +0.00043 | -0.10402 |
| 5 | best_party | 1 | paired | -0.02704 | -0.16691 |
| 5 | cost_aware | 1 | paired | +0.00043 | -0.10402 |
| 5 | diversity_selection | 1 | paired | +0.00043 | -0.10402 |
| 5 | dynamic_selection | 1 | paired | +0.03540 | +0.01065 |
| 5 | equal_weights | 1 | paired | -0.01965 | -0.14896 |
| 5 | exhaustive_selection | 1 | paired | +0.00043 | -0.10402 |
| 5 | forward_selection | 1 | paired | +0.00043 | -0.10402 |
| 5 | learned_weights | 1 | paired | +0.00992 | -0.09660 |
| 5 | stacking | 1 | paired | +0.10861 | +0.14981 |
| 5 | threshold | 1 | paired | -0.02704 | -0.16691 |
| 5 | top_k | 1 | paired | +0.00043 | -0.10402 |
| 6 | backward_elimination | 4 | paired | -0.01216 | -0.07565 |
| 6 | best_party | 4 | paired | -0.02322 | -0.13791 |
| 6 | cost_aware | 4 | paired | -0.02322 | -0.13791 |
| 6 | diversity_selection | 4 | paired | -0.00812 | -0.10602 |
| 6 | dynamic_selection | 4 | paired | -0.00404 | -0.03097 |
| 6 | equal_weights | 4 | paired | -0.05723 | -0.22363 |
| 6 | exhaustive_selection | 4 | paired | -0.01216 | -0.07565 |
| 6 | forward_selection | 4 | paired | -0.01216 | -0.07565 |
| 6 | learned_weights | 4 | paired | -0.09977 | -0.27647 |
| 6 | stacking | 4 | paired | +0.11452 | +0.16493 |
| 6 | threshold | 4 | paired | -0.02322 | -0.13791 |
| 6 | top_k | 4 | paired | -0.01671 | -0.12968 |
| 7 | – | 9 | paired | -0.04287 | -0.23368 |
| 8 | – | 1 | paired | -0.02704 | -0.16691 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10979 | +0.15333 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00209 | -0.07279 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00577 | -0.09354 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02548 | -0.15034 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02318 | -0.00864 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02750 | -0.14338 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01909 | -0.11193 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00209 | -0.07279 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00360 | -0.09080 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02894 | -0.17201 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00209 | -0.07279 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01909 | -0.11193 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00074 | -0.08291 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2064 | 8.2367 | – | – | – |
| 2 | – | – | 0.1314 | 1.1250 | – | 3284992 | – |
| 3 | – | – | 2.2861 | – | backward_elimination 8.1149, best_party 5.3165, cost_aware 7.4169, diversity_selection 9.2813, dynamic_selection 10.0252, equal_weights 8.6594, exhaustive_selection 8.5220, forward_selection 8.6435, learned_weights 11.2036, stacking 11.3662, threshold 6.5107, top_k 8.3219 | 25952256 | – |
| 4 | – | – | 1.0293 | 9.2258 | – | – | – |
| 5 | – | – | 2.0151 | – | backward_elimination 1.9392, best_party 0.9706, cost_aware 1.8572, diversity_selection 2.2785, dynamic_selection 11.5424, equal_weights 9.9968, exhaustive_selection 1.4599, forward_selection 1.6119, learned_weights 10.9783, stacking 9.5775, threshold 1.2247, top_k 1.8498 | 23314432 | – |
| 6 | – | – | 2.4159 | – | backward_elimination 8.7439, best_party 1.9479, cost_aware 1.3780, diversity_selection 7.8363, dynamic_selection 9.9761, equal_weights 9.0320, exhaustive_selection 9.8142, forward_selection 8.9538, learned_weights 10.5667, stacking 10.2710, threshold 1.6440, top_k 2.2959 | 23937024 | – |
| 7 | – | – | 0.1398 | 0.9445 | – | 3547136 | – |
| 8 | – | – | 0.1718 | 1.3234 | – | 3387392 | – |
| 9 | – | – | 1.2702 | 8.3197 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
