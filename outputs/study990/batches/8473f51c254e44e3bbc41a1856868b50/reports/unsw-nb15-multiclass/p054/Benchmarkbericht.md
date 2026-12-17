# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19496 | 0.37151 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19024 | 0.39860 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27798 | 0.56218 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.08543 | 0.15403 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18505 | 0.35614 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31888 | 0.68376 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19259 | 0.36617 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.20338 | 0.40018 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18226 | 0.33614 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19145 | 0.38621 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19145 | 0.38621 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29434 | 0.56509 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.07535 | 0.12313 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.20338 | 0.40018 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19145 | 0.38621 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.17453 | 0.32488 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33953 | 0.69010 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18226 | 0.33614 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.20338 | 0.40018 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19933 | 0.41553 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19496 | 0.37151 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19496 | 0.37151 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19933 | 0.41553 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24432 | 0.54336 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.16814 | 0.35927 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19933 | 0.41553 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19496 | 0.37151 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.20038 | 0.42514 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32077 | 0.68665 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18168 | 0.37339 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.19933 | 0.41553 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.09579 | 0.14236 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01694 | -0.15372 |
| 2 | backward_elimination | 3 | paired | -0.02077 | -0.15956 |
| 2 | best_party | 3 | paired | -0.02077 | -0.15956 |
| 2 | cost_aware | 3 | paired | -0.02077 | -0.15956 |
| 2 | diversity_selection | 3 | paired | -0.02312 | -0.12713 |
| 2 | dynamic_selection | 3 | paired | +0.06462 | +0.03645 |
| 2 | equal_weights | 3 | paired | -0.12792 | -0.37170 |
| 2 | exhaustive_selection | 3 | paired | -0.02077 | -0.15956 |
| 2 | forward_selection | 3 | paired | -0.02077 | -0.15956 |
| 2 | learned_weights | 3 | paired | -0.02831 | -0.16959 |
| 2 | stacking | 3 | paired | +0.10552 | +0.15803 |
| 2 | threshold | 3 | paired | -0.02077 | -0.15956 |
| 2 | top_k | 3 | paired | -0.02077 | -0.15956 |
| 4 | – | 3 | paired | -0.02077 | -0.15956 |
| 5 | backward_elimination | 9 | paired | -0.00790 | -0.12873 |
| 5 | best_party | 9 | paired | -0.02903 | -0.19277 |
| 5 | cost_aware | 9 | paired | -0.01983 | -0.14270 |
| 5 | diversity_selection | 9 | paired | -0.01983 | -0.14270 |
| 5 | dynamic_selection | 9 | paired | +0.08305 | +0.03618 |
| 5 | equal_weights | 9 | paired | -0.13593 | -0.40578 |
| 5 | exhaustive_selection | 9 | paired | -0.00790 | -0.12873 |
| 5 | forward_selection | 9 | paired | -0.01983 | -0.14270 |
| 5 | learned_weights | 9 | paired | -0.03676 | -0.20403 |
| 5 | stacking | 9 | paired | +0.12824 | +0.16118 |
| 5 | threshold | 9 | paired | -0.02903 | -0.19277 |
| 5 | top_k | 9 | paired | -0.00790 | -0.12873 |
| 6 | backward_elimination | 7 | paired | -0.01257 | -0.10971 |
| 6 | best_party | 7 | paired | -0.01694 | -0.15372 |
| 6 | cost_aware | 7 | paired | -0.01694 | -0.15372 |
| 6 | diversity_selection | 7 | paired | -0.01257 | -0.10971 |
| 6 | dynamic_selection | 7 | paired | +0.03242 | +0.01812 |
| 6 | equal_weights | 7 | paired | -0.04376 | -0.16596 |
| 6 | exhaustive_selection | 7 | paired | -0.01257 | -0.10971 |
| 6 | forward_selection | 7 | paired | -0.01694 | -0.15372 |
| 6 | learned_weights | 7 | paired | -0.01151 | -0.10009 |
| 6 | stacking | 7 | paired | +0.10888 | +0.16142 |
| 6 | threshold | 7 | paired | -0.03022 | -0.15185 |
| 6 | top_k | 7 | paired | -0.01257 | -0.10971 |
| 8 | – | 9 | paired | -0.11550 | -0.38656 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02553 | -0.15790 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11421 | +0.16021 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05107 | -0.23328 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02224 | -0.16868 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01375 | -0.13267 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01918 | -0.15199 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01918 | -0.15199 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01375 | -0.13267 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10254 | -0.31448 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01375 | -0.13267 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02667 | -0.16806 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06003 | +0.03025 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01851 | -0.12651 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0853 | 1.0066 | – | 4845568 | – |
| 2 | – | – | 2.3110 | – | backward_elimination 1.3209, best_party 1.6426, cost_aware 0.9230, diversity_selection 1.7849, dynamic_selection 10.1973, equal_weights 11.4370, exhaustive_selection 0.9973, forward_selection 1.0838, learned_weights 10.6801, stacking 10.3565, threshold 0.8084, top_k 1.0667 | 23945216 | – |
| 3 | – | – | 1.3316 | 10.0440 | – | – | – |
| 4 | – | – | 0.1942 | 1.3168 | – | 3342336 | – |
| 5 | – | – | 2.3695 | – | backward_elimination 10.8830, best_party 0.8346, cost_aware 2.4193, diversity_selection 2.3555, dynamic_selection 11.3519, equal_weights 10.2047, exhaustive_selection 8.9882, forward_selection 1.5172, learned_weights 10.4164, stacking 10.8158, threshold 0.7911, top_k 9.3186 | 25616384 | – |
| 6 | – | – | 3.4037 | – | backward_elimination 9.1788, best_party 0.8838, cost_aware 0.8322, diversity_selection 8.8415, dynamic_selection 12.8902, equal_weights 10.0761, exhaustive_selection 8.9344, forward_selection 0.7905, learned_weights 10.1370, stacking 9.5459, threshold 7.5990, top_k 8.6118 | 26017792 | – |
| 7 | – | – | 0.9437 | 9.7293 | – | – | – |
| 8 | – | – | 0.1620 | 0.8850 | – | 3248128 | – |
| 9 | – | – | 1.5091 | 9.4386 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
