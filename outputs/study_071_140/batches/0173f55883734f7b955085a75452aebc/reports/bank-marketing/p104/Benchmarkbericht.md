# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46890 | 0.88289 |
| 1 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46890 | 0.88289 |
| 1 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61143 | 0.89074 |
| 1 | bank-marketing | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61566 | 0.89085 |
| 1 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62525 | 0.89141 |
| 2 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 3 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 3 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 3 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 3 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 3 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 3 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 3 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60136 | 0.89174 |
| 3 | bank-marketing | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61156 | 0.89085 |
| 3 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 3 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 4 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47061 | 0.88234 |
| 5 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61909 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46991 | 0.88311 |
| 6 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59845 | 0.89019 |
| 6 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60513 | 0.88942 |
| 6 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 6 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61040 | 0.89119 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 9 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47356 | 0.88289 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00250 | +0.00044 |
| 1 | best_party | 8 | paired | +0.00250 | +0.00044 |
| 1 | cost_aware | 8 | paired | +0.00250 | +0.00044 |
| 1 | diversity_selection | 8 | paired | +0.00250 | +0.00044 |
| 1 | dynamic_selection | 8 | paired | -0.15385 | -0.00807 |
| 1 | equal_weights | 8 | paired | -0.15385 | -0.00807 |
| 1 | exhaustive_selection | 8 | paired | +0.00250 | +0.00044 |
| 1 | forward_selection | 8 | paired | +0.00250 | +0.00044 |
| 1 | learned_weights | 8 | paired | -0.01132 | -0.00022 |
| 1 | stacking | 8 | paired | -0.00709 | -0.00011 |
| 1 | threshold | 8 | paired | +0.00250 | +0.00044 |
| 1 | top_k | 8 | paired | +0.00250 | +0.00044 |
| 3 | backward_elimination | 2 | paired | +0.00159 | -0.00033 |
| 3 | best_party | 2 | paired | +0.00159 | -0.00033 |
| 3 | cost_aware | 2 | paired | +0.00159 | -0.00033 |
| 3 | diversity_selection | 2 | paired | +0.00159 | -0.00033 |
| 3 | dynamic_selection | 2 | paired | -0.14856 | -0.00851 |
| 3 | equal_weights | 2 | paired | -0.14856 | -0.00851 |
| 3 | exhaustive_selection | 2 | paired | +0.00159 | -0.00033 |
| 3 | forward_selection | 2 | paired | +0.00159 | -0.00033 |
| 3 | learned_weights | 2 | paired | -0.01613 | +0.00022 |
| 3 | stacking | 2 | paired | -0.00593 | -0.00066 |
| 3 | threshold | 2 | paired | +0.00159 | -0.00033 |
| 3 | top_k | 2 | paired | +0.00159 | -0.00033 |
| 4 | – | 8 | paired | -0.15214 | -0.00863 |
| 5 | – | 2 | paired | +0.00159 | -0.00033 |
| 6 | backward_elimination | 7 | paired | -0.00298 | +0.00011 |
| 6 | best_party | 7 | paired | -0.00298 | +0.00011 |
| 6 | cost_aware | 7 | paired | -0.00298 | +0.00011 |
| 6 | diversity_selection | 7 | paired | -0.00298 | +0.00011 |
| 6 | dynamic_selection | 7 | paired | -0.14444 | -0.00807 |
| 6 | equal_weights | 7 | paired | -0.14347 | -0.00796 |
| 6 | exhaustive_selection | 7 | paired | -0.00298 | +0.00011 |
| 6 | forward_selection | 7 | paired | -0.00298 | +0.00011 |
| 6 | learned_weights | 7 | paired | -0.01493 | -0.00088 |
| 6 | stacking | 7 | paired | -0.00825 | -0.00166 |
| 6 | threshold | 7 | paired | -0.00298 | +0.00011 |
| 6 | top_k | 7 | paired | -0.00298 | +0.00011 |
| 9 | – | 7 | paired | -0.13982 | -0.00818 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14863 | -0.00818 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01413 | -0.00029 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00709 | -0.00081 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14895 | -0.00822 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00037 | +0.00007 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09679 | -0.00571 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2958 | – | backward_elimination 0.0121, best_party 0.0107, cost_aware 0.0103, diversity_selection 0.0103, dynamic_selection 0.0265, equal_weights 0.0258, exhaustive_selection 0.0106, forward_selection 0.0104, learned_weights 0.0258, stacking 0.0257, threshold 0.0107, top_k 0.0106 | – | – |
| 2 | – | – | 0.2282 | 0.0234 | – | – | – |
| 3 | – | – | 0.3148 | – | backward_elimination 0.0095, best_party 0.0094, cost_aware 0.0094, diversity_selection 0.0096, dynamic_selection 0.0256, equal_weights 0.0261, exhaustive_selection 0.0088, forward_selection 0.0094, learned_weights 0.0260, stacking 0.0258, threshold 0.0099, top_k 0.0096 | – | – |
| 4 | – | – | 0.0031 | 0.0121 | – | – | – |
| 5 | – | – | 0.0032 | 0.0189 | – | – | – |
| 6 | – | – | 0.2938 | – | backward_elimination 0.0105, best_party 0.0098, cost_aware 0.0099, diversity_selection 0.0099, dynamic_selection 0.0259, equal_weights 0.0243, exhaustive_selection 0.0098, forward_selection 0.0095, learned_weights 0.0239, stacking 0.0240, threshold 0.0094, top_k 0.0095 | – | – |
| 7 | – | – | 0.2173 | 0.0214 | – | – | – |
| 8 | – | – | 0.2191 | 0.0225 | – | – | – |
| 9 | – | – | 0.0031 | 0.0133 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
