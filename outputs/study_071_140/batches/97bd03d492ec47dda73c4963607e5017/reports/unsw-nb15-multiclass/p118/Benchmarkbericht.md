# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22840 | 0.61221 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25612 | 0.63907 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22840 | 0.61221 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25612 | 0.63907 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25612 | 0.63907 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.14448 | 0.53357 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15545 | 0.53989 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25612 | 0.63907 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25612 | 0.63907 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21993 | 0.60792 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34680 | 0.72827 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25612 | 0.63907 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.25612 | 0.63907 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21924 | 0.60330 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20043 | 0.57182 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20043 | 0.57182 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21924 | 0.60330 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15289 | 0.53886 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.16105 | 0.54295 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21924 | 0.60330 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20043 | 0.57182 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19505 | 0.58369 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33679 | 0.71755 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21924 | 0.60330 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21924 | 0.60330 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.17067 | 0.50998 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23853 | 0.62499 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19760 | 0.55163 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19760 | 0.55163 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.59217 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15642 | 0.55386 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15370 | 0.54988 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23853 | 0.62499 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19760 | 0.55163 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22527 | 0.60877 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33898 | 0.71639 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.17766 | 0.55585 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21011 | 0.59217 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19509 | 0.58453 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.11182 | -0.09576 |
| 2 | backward_elimination | 9 | paired | -0.08410 | -0.06890 |
| 2 | best_party | 9 | paired | -0.11182 | -0.09576 |
| 2 | cost_aware | 9 | paired | -0.08410 | -0.06890 |
| 2 | diversity_selection | 9 | paired | -0.08410 | -0.06890 |
| 2 | dynamic_selection | 9 | paired | -0.19574 | -0.17440 |
| 2 | equal_weights | 9 | paired | -0.18476 | -0.16808 |
| 2 | exhaustive_selection | 9 | paired | -0.08410 | -0.06890 |
| 2 | forward_selection | 9 | paired | -0.08410 | -0.06890 |
| 2 | learned_weights | 9 | paired | -0.12029 | -0.10005 |
| 2 | stacking | 9 | paired | +0.00658 | +0.02030 |
| 2 | threshold | 9 | paired | -0.08410 | -0.06890 |
| 2 | top_k | 9 | paired | -0.08410 | -0.06890 |
| 3 | backward_elimination | 7 | paired | -0.12117 | -0.10442 |
| 3 | best_party | 7 | paired | -0.13999 | -0.13590 |
| 3 | cost_aware | 7 | paired | -0.13999 | -0.13590 |
| 3 | diversity_selection | 7 | paired | -0.12117 | -0.10442 |
| 3 | dynamic_selection | 7 | paired | -0.18752 | -0.16885 |
| 3 | equal_weights | 7 | paired | -0.17936 | -0.16476 |
| 3 | exhaustive_selection | 7 | paired | -0.12117 | -0.10442 |
| 3 | forward_selection | 7 | paired | -0.13999 | -0.13590 |
| 3 | learned_weights | 7 | paired | -0.14536 | -0.12403 |
| 3 | stacking | 7 | paired | -0.00362 | +0.00983 |
| 3 | threshold | 7 | paired | -0.12117 | -0.10442 |
| 3 | top_k | 7 | paired | -0.12117 | -0.10442 |
| 4 | – | 6 | paired | -0.16862 | -0.19938 |
| 5 | backward_elimination | 6 | paired | -0.10076 | -0.08438 |
| 5 | best_party | 6 | paired | -0.14169 | -0.15773 |
| 5 | cost_aware | 6 | paired | -0.14169 | -0.15773 |
| 5 | diversity_selection | 6 | paired | -0.12917 | -0.11719 |
| 5 | dynamic_selection | 6 | paired | -0.18287 | -0.15551 |
| 5 | equal_weights | 6 | paired | -0.18559 | -0.15948 |
| 5 | exhaustive_selection | 6 | paired | -0.10076 | -0.08438 |
| 5 | forward_selection | 6 | paired | -0.14169 | -0.15773 |
| 5 | learned_weights | 6 | paired | -0.11402 | -0.10060 |
| 5 | stacking | 6 | paired | -0.00031 | +0.00702 |
| 5 | threshold | 6 | paired | -0.16163 | -0.15352 |
| 5 | top_k | 6 | paired | -0.12917 | -0.11719 |
| 8 | – | 7 | paired | -0.14532 | -0.12319 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12193 | -0.12084 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13117 | -0.12980 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10201 | -0.08590 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11148 | -0.09684 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12193 | -0.12084 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12656 | -0.10823 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12230 | -0.10895 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00089 | +0.01238 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.18871 | -0.16625 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.18324 | -0.16411 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10201 | -0.08590 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11148 | -0.09684 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14192 | -0.13944 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0103 | 0.2169 | – | – | – |
| 2 | – | – | 16.0241 | – | backward_elimination 0.6232, best_party 0.2030, cost_aware 0.5249, diversity_selection 0.5506, dynamic_selection 1.1031, equal_weights 1.0461, exhaustive_selection 0.5505, forward_selection 0.5536, learned_weights 1.0294, stacking 1.0717, threshold 0.5674, top_k 0.5665 | – | – |
| 3 | – | – | 64.1581 | – | backward_elimination 0.7613, best_party 0.2021, cost_aware 0.2001, diversity_selection 0.6995, dynamic_selection 1.0984, equal_weights 1.0124, exhaustive_selection 0.7276, forward_selection 0.2099, learned_weights 1.0737, stacking 1.0638, threshold 0.7141, top_k 0.7257 | – | – |
| 4 | – | – | 0.0100 | 0.1678 | – | – | – |
| 5 | – | – | 25.9204 | – | backward_elimination 0.5231, best_party 0.1703, cost_aware 0.1675, diversity_selection 0.6677, dynamic_selection 1.1098, equal_weights 1.0163, exhaustive_selection 0.5000, forward_selection 0.1597, learned_weights 0.9997, stacking 1.0508, threshold 0.8350, top_k 0.6850 | – | – |
| 6 | – | – | 173.8097 | 0.5831 | – | – | – |
| 7 | – | – | 128.4539 | 0.6266 | – | – | – |
| 8 | – | – | 0.0113 | 0.2135 | – | – | – |
| 9 | – | – | 88.9764 | 0.5896 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
