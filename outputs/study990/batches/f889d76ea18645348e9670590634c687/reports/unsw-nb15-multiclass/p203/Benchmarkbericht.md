# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06379 | 0.32713 |
| 3 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 4 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47160 | 0.73445 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47160 | 0.73445 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47160 | 0.73445 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47160 | 0.73445 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36928 | 0.70938 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35278 | 0.72446 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47160 | 0.73445 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47160 | 0.73445 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.43906 | 0.74688 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44896 | 0.76184 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.43952 | 0.74210 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47160 | 0.73445 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39250 | 0.71823 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39250 | 0.71823 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39250 | 0.71823 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39873 | 0.72920 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34034 | 0.68465 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32250 | 0.66884 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39250 | 0.71823 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39250 | 0.71823 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39900 | 0.73059 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41060 | 0.74310 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39873 | 0.72920 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39250 | 0.71823 |
| 7 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 8 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06239 | 0.32646 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34717 | 0.71097 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33163 | 0.72953 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41023 | 0.74689 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45082 | 0.76063 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46494 | 0.75066 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.32750 | -0.39167 |
| 3 | – | 4 | paired | +0.07827 | +0.03182 |
| 5 | backward_elimination | 7 | paired | +0.08705 | +0.01619 |
| 5 | best_party | 7 | paired | +0.08705 | +0.01619 |
| 5 | cost_aware | 7 | paired | +0.08705 | +0.01619 |
| 5 | diversity_selection | 7 | paired | +0.08705 | +0.01619 |
| 5 | dynamic_selection | 7 | paired | -0.01527 | -0.00889 |
| 5 | equal_weights | 7 | paired | -0.03177 | +0.00620 |
| 5 | exhaustive_selection | 7 | paired | +0.08705 | +0.01619 |
| 5 | forward_selection | 7 | paired | +0.08705 | +0.01619 |
| 5 | learned_weights | 7 | paired | +0.05451 | +0.02862 |
| 5 | stacking | 7 | paired | +0.06441 | +0.04357 |
| 5 | threshold | 7 | paired | +0.05497 | +0.02384 |
| 5 | top_k | 7 | paired | +0.08705 | +0.01619 |
| 6 | backward_elimination | 1 | paired | +0.00121 | -0.00057 |
| 6 | best_party | 1 | paired | +0.00121 | -0.00057 |
| 6 | cost_aware | 1 | paired | +0.00121 | -0.00057 |
| 6 | diversity_selection | 1 | paired | +0.00744 | +0.01040 |
| 6 | dynamic_selection | 1 | paired | -0.05095 | -0.03414 |
| 6 | equal_weights | 1 | paired | -0.06879 | -0.04996 |
| 6 | exhaustive_selection | 1 | paired | +0.00121 | -0.00057 |
| 6 | forward_selection | 1 | paired | +0.00121 | -0.00057 |
| 6 | learned_weights | 1 | paired | +0.00771 | +0.01179 |
| 6 | stacking | 1 | paired | +0.01930 | +0.02430 |
| 6 | threshold | 1 | paired | +0.00744 | +0.01040 |
| 6 | top_k | 1 | paired | +0.00121 | -0.00057 |
| 8 | – | 7 | paired | -0.32216 | -0.39181 |
| 9 | backward_elimination | 4 | paired | +0.07827 | +0.03182 |
| 9 | best_party | 4 | paired | +0.07827 | +0.03182 |
| 9 | cost_aware | 4 | paired | +0.07827 | +0.03182 |
| 9 | diversity_selection | 4 | paired | +0.07827 | +0.03182 |
| 9 | dynamic_selection | 4 | paired | -0.03950 | -0.00786 |
| 9 | equal_weights | 4 | paired | -0.05505 | +0.01069 |
| 9 | exhaustive_selection | 4 | paired | +0.07827 | +0.03182 |
| 9 | forward_selection | 4 | paired | +0.07827 | +0.03182 |
| 9 | learned_weights | 4 | paired | +0.02355 | +0.02805 |
| 9 | stacking | 4 | paired | +0.06415 | +0.04179 |
| 9 | threshold | 4 | paired | +0.07827 | +0.03182 |
| 9 | top_k | 4 | paired | +0.07827 | +0.03182 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04929 | +0.03656 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02859 | +0.02282 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05551 | +0.01581 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05187 | -0.01102 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03524 | -0.01697 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19046 | -0.25055 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05551 | +0.01581 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05759 | +0.01947 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05551 | +0.01581 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05551 | +0.01581 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05551 | +0.01581 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04689 | +0.02202 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05551 | +0.01581 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1499 | 264.9492 | – | – | – |
| 2 | – | – | 0.1220 | 110.4144 | – | 4313088 | – |
| 3 | – | – | 0.1177 | 111.7930 | – | 4558848 | – |
| 4 | – | – | 1.3642 | 305.4838 | – | – | – |
| 5 | – | – | 2.5401 | – | backward_elimination 111.1138, best_party 106.7605, cost_aware 100.0735, diversity_selection 91.7273, dynamic_selection 526.9764, equal_weights 481.9635, exhaustive_selection 88.5263, forward_selection 92.3499, learned_weights 477.4910, stacking 486.6862, threshold 181.8386, top_k 96.8206 | 24657920 | – |
| 6 | – | – | 2.5174 | – | backward_elimination 109.7217, best_party 86.3267, cost_aware 90.7670, diversity_selection 199.6388, dynamic_selection 476.4092, equal_weights 459.7077, exhaustive_selection 92.3155, forward_selection 89.5132, learned_weights 459.8121, stacking 463.5091, threshold 183.2922, top_k 90.5836 | 24186880 | – |
| 7 | – | – | 0.8672 | 338.9969 | – | – | – |
| 8 | – | – | 0.1945 | 126.6615 | – | 5087232 | – |
| 9 | – | – | 2.5300 | – | backward_elimination 96.1410, best_party 94.9867, cost_aware 94.9916, diversity_selection 91.8764, dynamic_selection 454.3974, equal_weights 456.6105, exhaustive_selection 96.9340, forward_selection 92.0671, learned_weights 575.8648, stacking 259.0172, threshold 93.0686, top_k 92.3341 | 26030080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
