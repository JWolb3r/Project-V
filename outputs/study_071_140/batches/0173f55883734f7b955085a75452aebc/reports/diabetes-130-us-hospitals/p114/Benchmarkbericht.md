# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55905 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55905 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55905 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55905 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24643 | 0.54731 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24890 | 0.54815 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55905 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55905 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31156 | 0.56631 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38073 | 0.58176 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30883 | 0.56616 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33219 | 0.55905 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32609 | 0.55756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32609 | 0.55756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32609 | 0.55756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32609 | 0.55756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24956 | 0.54786 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24355 | 0.54584 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32609 | 0.55756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32609 | 0.55756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31104 | 0.56668 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38690 | 0.58624 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31328 | 0.57052 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32609 | 0.55756 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24378 | 0.54360 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24698 | 0.54472 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30273 | 0.56092 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.39074 | 0.58289 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30258 | 0.56268 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23446 | 0.54249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32952 | 0.56435 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31479 | 0.56216 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.03488 | -0.01851 |
| 1 | best_party | 2 | paired | -0.03488 | -0.01851 |
| 1 | cost_aware | 2 | paired | -0.03488 | -0.01851 |
| 1 | diversity_selection | 2 | paired | -0.03488 | -0.01851 |
| 1 | dynamic_selection | 2 | paired | -0.12063 | -0.03026 |
| 1 | equal_weights | 2 | paired | -0.11816 | -0.02942 |
| 1 | exhaustive_selection | 2 | paired | -0.03488 | -0.01851 |
| 1 | forward_selection | 2 | paired | -0.03488 | -0.01851 |
| 1 | learned_weights | 2 | paired | -0.05550 | -0.01125 |
| 1 | stacking | 2 | paired | +0.01367 | +0.00420 |
| 1 | threshold | 2 | paired | -0.05823 | -0.01140 |
| 1 | top_k | 2 | paired | -0.03488 | -0.01851 |
| 3 | backward_elimination | 7 | paired | -0.03682 | -0.02384 |
| 3 | best_party | 7 | paired | -0.03682 | -0.02384 |
| 3 | cost_aware | 7 | paired | -0.03682 | -0.02384 |
| 3 | diversity_selection | 7 | paired | -0.03682 | -0.02384 |
| 3 | dynamic_selection | 7 | paired | -0.11335 | -0.03355 |
| 3 | equal_weights | 7 | paired | -0.11936 | -0.03557 |
| 3 | exhaustive_selection | 7 | paired | -0.03682 | -0.02384 |
| 3 | forward_selection | 7 | paired | -0.03682 | -0.02384 |
| 3 | learned_weights | 7 | paired | -0.05187 | -0.01473 |
| 3 | stacking | 7 | paired | +0.02399 | +0.00483 |
| 3 | threshold | 7 | paired | -0.04963 | -0.01089 |
| 3 | top_k | 7 | paired | -0.03682 | -0.02384 |
| 5 | backward_elimination | 4 | paired | -0.03700 | -0.01585 |
| 5 | best_party | 4 | paired | -0.03700 | -0.01585 |
| 5 | cost_aware | 4 | paired | -0.03700 | -0.01585 |
| 5 | diversity_selection | 4 | paired | -0.03700 | -0.01585 |
| 5 | dynamic_selection | 4 | paired | -0.12274 | -0.03660 |
| 5 | equal_weights | 4 | paired | -0.11954 | -0.03548 |
| 5 | exhaustive_selection | 4 | paired | -0.03700 | -0.01585 |
| 5 | forward_selection | 4 | paired | -0.03700 | -0.01585 |
| 5 | learned_weights | 4 | paired | -0.06379 | -0.01928 |
| 5 | stacking | 4 | paired | +0.02422 | +0.00269 |
| 5 | threshold | 4 | paired | -0.06394 | -0.01752 |
| 5 | top_k | 4 | paired | -0.03700 | -0.01585 |
| 6 | – | 7 | paired | -0.12844 | -0.03892 |
| 8 | – | 4 | paired | -0.03700 | -0.01585 |
| 9 | – | 2 | paired | -0.05227 | -0.01540 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02063 | +0.00390 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05705 | -0.01509 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03623 | -0.01940 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03623 | -0.01940 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03623 | -0.01940 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11902 | -0.03349 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03623 | -0.01940 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03623 | -0.01940 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05727 | -0.01327 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03623 | -0.01940 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07257 | -0.02339 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11890 | -0.03347 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03623 | -0.01940 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.7747 | – | backward_elimination 0.1494, best_party 0.1370, cost_aware 0.1280, diversity_selection 0.1293, dynamic_selection 0.3288, equal_weights 0.3126, exhaustive_selection 0.1362, forward_selection 0.1305, learned_weights 0.2998, stacking 0.3180, threshold 0.1789, top_k 0.1233 | – | – |
| 2 | – | – | 19.9692 | 0.2231 | – | – | – |
| 3 | – | – | 6.8519 | – | backward_elimination 0.1446, best_party 0.1316, cost_aware 0.1293, diversity_selection 0.1404, dynamic_selection 0.3016, equal_weights 0.3082, exhaustive_selection 0.1157, forward_selection 0.1180, learned_weights 0.2854, stacking 0.2946, threshold 0.1773, top_k 0.1343 | – | – |
| 4 | – | – | 17.6081 | 0.1957 | – | – | – |
| 5 | – | – | 5.8098 | – | backward_elimination 0.0557, best_party 0.0533, cost_aware 0.0550, diversity_selection 0.0555, dynamic_selection 0.3358, equal_weights 0.3363, exhaustive_selection 0.0567, forward_selection 0.0563, learned_weights 0.3394, stacking 0.3397, threshold 0.2075, top_k 0.0554 | – | – |
| 6 | – | – | 0.0111 | 0.0804 | – | – | – |
| 7 | – | – | 23.6352 | 0.4118 | – | – | – |
| 8 | – | – | 0.0095 | 0.0684 | – | – | – |
| 9 | – | – | 0.0097 | 0.0693 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
