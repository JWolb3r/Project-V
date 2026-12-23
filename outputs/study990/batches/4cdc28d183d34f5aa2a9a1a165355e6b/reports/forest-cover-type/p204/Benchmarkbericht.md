# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22777 | 0.47857 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23364 | 0.47273 |
| 5 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78646 | 0.86508 |
| 5 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42473 | 0.75631 |
| 5 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82806 | 0.88177 |
| 5 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84285 | 0.88772 |
| 5 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82818 | 0.88152 |
| 6 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 6 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 6 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 6 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 6 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53722 | 0.70542 |
| 6 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37255 | 0.66507 |
| 6 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 6 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 6 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59766 | 0.71808 |
| 6 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62796 | 0.73796 |
| 6 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 6 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58815 | 0.70601 |
| 7 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.11488 | 0.49024 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |
| 9 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |
| 9 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |
| 9 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |
| 9 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68083 | 0.80510 |
| 9 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37532 | 0.64616 |
| 9 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |
| 9 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |
| 9 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79210 | 0.86704 |
| 9 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79736 | 0.87102 |
| 9 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |
| 9 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79106 | 0.86678 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.63686 | -0.44351 |
| 4 | – | 3 | paired | -0.63093 | -0.44748 |
| 5 | backward_elimination | 1 | paired | -0.03645 | -0.04056 |
| 5 | best_party | 1 | paired | -0.03645 | -0.04056 |
| 5 | cost_aware | 1 | paired | -0.03645 | -0.04056 |
| 5 | diversity_selection | 1 | paired | -0.03645 | -0.04056 |
| 5 | dynamic_selection | 1 | paired | -0.07816 | -0.05700 |
| 5 | equal_weights | 1 | paired | -0.43990 | -0.16576 |
| 5 | exhaustive_selection | 1 | paired | -0.03645 | -0.04056 |
| 5 | forward_selection | 1 | paired | -0.03645 | -0.04056 |
| 5 | learned_weights | 1 | paired | -0.03656 | -0.04031 |
| 5 | stacking | 1 | paired | -0.02178 | -0.03435 |
| 5 | threshold | 1 | paired | -0.03645 | -0.04056 |
| 5 | top_k | 1 | paired | -0.03645 | -0.04056 |
| 6 | backward_elimination | 3 | paired | -0.27642 | -0.21420 |
| 6 | best_party | 3 | paired | -0.27642 | -0.21420 |
| 6 | cost_aware | 3 | paired | -0.27642 | -0.21420 |
| 6 | diversity_selection | 3 | paired | -0.27642 | -0.21420 |
| 6 | dynamic_selection | 3 | paired | -0.32734 | -0.21480 |
| 6 | equal_weights | 3 | paired | -0.49202 | -0.25515 |
| 6 | exhaustive_selection | 3 | paired | -0.27642 | -0.21420 |
| 6 | forward_selection | 3 | paired | -0.27642 | -0.21420 |
| 6 | learned_weights | 3 | paired | -0.26690 | -0.20214 |
| 6 | stacking | 3 | paired | -0.23661 | -0.18226 |
| 6 | threshold | 3 | paired | -0.27642 | -0.21420 |
| 6 | top_k | 3 | paired | -0.27642 | -0.21420 |
| 7 | – | 8 | paired | -0.75144 | -0.43048 |
| 9 | backward_elimination | 8 | paired | -0.07526 | -0.05394 |
| 9 | best_party | 8 | paired | -0.07526 | -0.05394 |
| 9 | cost_aware | 8 | paired | -0.07526 | -0.05394 |
| 9 | diversity_selection | 8 | paired | -0.07526 | -0.05394 |
| 9 | dynamic_selection | 8 | paired | -0.18549 | -0.11562 |
| 9 | equal_weights | 8 | paired | -0.49100 | -0.27455 |
| 9 | exhaustive_selection | 8 | paired | -0.07526 | -0.05394 |
| 9 | forward_selection | 8 | paired | -0.07526 | -0.05394 |
| 9 | learned_weights | 8 | paired | -0.07422 | -0.05367 |
| 9 | stacking | 8 | paired | -0.06896 | -0.04970 |
| 9 | threshold | 8 | paired | -0.07526 | -0.05394 |
| 9 | top_k | 8 | paired | -0.07526 | -0.05394 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12590 | -0.09871 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.67308 | -0.44049 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10912 | -0.08877 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.47431 | -0.23182 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19700 | -0.12914 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5706 | 429.1540 | – | – | – |
| 2 | – | – | 0.3136 | 844.4708 | – | 13639680 | – |
| 3 | – | – | 1.5147 | 194.7186 | – | – | – |
| 4 | – | – | 0.6356 | 716.4255 | – | 16474112 | – |
| 5 | – | – | 11.6203 | – | backward_elimination 768.7702, best_party 785.7140, cost_aware 804.3846, diversity_selection 792.5008, dynamic_selection 3769.7301, equal_weights 3698.4672, exhaustive_selection 795.4655, forward_selection 817.3306, learned_weights 3743.3679, stacking 3727.4820, threshold 791.7293, top_k 810.8920 | 18075648 | – |
| 6 | – | – | 7.3989 | – | backward_elimination 583.6401, best_party 587.9691, cost_aware 582.8637, diversity_selection 579.2415, dynamic_selection 3608.4061, equal_weights 3620.7032, exhaustive_selection 590.0324, forward_selection 590.6808, learned_weights 3575.4691, stacking 3568.0786, threshold 582.5298, top_k 549.1135 | 20447232 | – |
| 7 | – | – | 0.2556 | 737.3820 | – | 15826944 | – |
| 8 | – | – | 2.3964 | 418.5918 | – | – | – |
| 9 | – | – | 13.6348 | – | backward_elimination 272.4408, best_party 293.9379, cost_aware 278.1712, diversity_selection 278.1758, dynamic_selection 3006.2931, equal_weights 4459.8125, exhaustive_selection 505.7086, forward_selection 311.4647, learned_weights 4204.0606, stacking 3773.8192, threshold 300.4979, top_k 293.5668 | 17674240 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
