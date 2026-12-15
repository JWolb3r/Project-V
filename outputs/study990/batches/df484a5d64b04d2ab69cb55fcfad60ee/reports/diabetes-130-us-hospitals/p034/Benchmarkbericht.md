# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28236 | 0.28059 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21081 | 0.21687 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28152 | 0.27950 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23593 | 0.54291 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28201 | 0.28005 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26662 | 0.26356 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.20253 | 0.20681 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26489 | 0.26184 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23741 | 0.54254 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26503 | 0.26198 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.06944 | 0.11228 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35399 | 0.39303 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24735 | 0.24408 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35318 | 0.39161 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23701 | 0.53993 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35313 | 0.39196 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.07034 | 0.11124 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.06936 | +0.06194 |
| 1 | best_party | 7 | paired | +0.06936 | +0.06194 |
| 1 | cost_aware | 7 | paired | +0.06936 | +0.06194 |
| 1 | diversity_selection | 7 | paired | +0.06936 | +0.06194 |
| 1 | dynamic_selection | 7 | paired | +0.06972 | +0.06248 |
| 1 | equal_weights | 7 | paired | -0.00184 | -0.00123 |
| 1 | exhaustive_selection | 7 | paired | +0.06936 | +0.06194 |
| 1 | forward_selection | 7 | paired | +0.06936 | +0.06194 |
| 1 | learned_weights | 7 | paired | +0.06888 | +0.06140 |
| 1 | stacking | 7 | paired | +0.02328 | +0.32481 |
| 1 | threshold | 7 | paired | +0.06936 | +0.06194 |
| 1 | top_k | 7 | paired | +0.06936 | +0.06194 |
| 3 | backward_elimination | 4 | paired | +0.06087 | +0.05404 |
| 3 | best_party | 4 | paired | +0.06087 | +0.05404 |
| 3 | cost_aware | 4 | paired | +0.06087 | +0.05404 |
| 3 | diversity_selection | 4 | paired | +0.06087 | +0.05404 |
| 3 | dynamic_selection | 4 | paired | +0.06246 | +0.05562 |
| 3 | equal_weights | 4 | paired | -0.00163 | -0.00113 |
| 3 | exhaustive_selection | 4 | paired | +0.06087 | +0.05404 |
| 3 | forward_selection | 4 | paired | +0.06087 | +0.05404 |
| 3 | learned_weights | 4 | paired | +0.06073 | +0.05389 |
| 3 | stacking | 4 | paired | +0.03326 | +0.33460 |
| 3 | threshold | 4 | paired | +0.06087 | +0.05404 |
| 3 | top_k | 4 | paired | +0.06087 | +0.05404 |
| 5 | – | 7 | paired | -0.14320 | -0.10582 |
| 6 | – | 2 | paired | +0.10894 | +0.14905 |
| 8 | backward_elimination | 2 | paired | +0.10894 | +0.14905 |
| 8 | best_party | 2 | paired | +0.10894 | +0.14905 |
| 8 | cost_aware | 2 | paired | +0.10894 | +0.14905 |
| 8 | diversity_selection | 2 | paired | +0.10894 | +0.14905 |
| 8 | dynamic_selection | 2 | paired | +0.10979 | +0.15013 |
| 8 | equal_weights | 2 | paired | +0.00316 | +0.00117 |
| 8 | exhaustive_selection | 2 | paired | +0.10894 | +0.14905 |
| 8 | forward_selection | 2 | paired | +0.10894 | +0.14905 |
| 8 | learned_weights | 2 | paired | +0.10899 | +0.14871 |
| 8 | stacking | 2 | paired | -0.00718 | +0.29702 |
| 8 | threshold | 2 | paired | +0.10894 | +0.14905 |
| 8 | top_k | 2 | paired | +0.10894 | +0.14905 |
| 9 | – | 4 | paired | -0.13382 | -0.09670 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05603 | -0.01782 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07953 | +0.08800 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08066 | +0.08941 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01645 | +0.31881 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00010 | -0.00040 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07972 | +0.08834 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7556 | – | backward_elimination 1.3705, best_party 1.4223, cost_aware 1.1768, diversity_selection 1.1033, dynamic_selection 1.4764, equal_weights 1.4229, exhaustive_selection 1.3793, forward_selection 1.3152, learned_weights 1.7855, stacking 1.2481, threshold 2.0009, top_k 1.7620 | 94371840 | – |
| 2 | – | – | 5.1417 | 1.2940 | – | – | – |
| 3 | – | – | 1.7433 | – | backward_elimination 1.5199, best_party 1.1443, cost_aware 0.9726, diversity_selection 0.9147, dynamic_selection 1.4768, equal_weights 1.1363, exhaustive_selection 1.1277, forward_selection 0.8106, learned_weights 1.3754, stacking 1.1948, threshold 0.8630, top_k 0.8436 | 91779072 | – |
| 4 | – | – | 4.8504 | 1.3628 | – | – | – |
| 5 | – | – | 0.0619 | 0.3117 | – | 13533184 | – |
| 6 | – | – | 0.0495 | 0.9626 | – | 13221888 | – |
| 7 | – | – | 4.9345 | 1.5525 | – | – | – |
| 8 | – | – | 1.9173 | – | backward_elimination 0.8663, best_party 0.8750, cost_aware 1.1707, diversity_selection 1.5614, dynamic_selection 1.2747, equal_weights 1.1671, exhaustive_selection 1.2755, forward_selection 1.1788, learned_weights 1.1282, stacking 0.9979, threshold 1.1004, top_k 1.3763 | 101044224 | – |
| 9 | – | – | 0.0409 | 0.2354 | – | 12148736 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
