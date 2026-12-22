# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32624 | 0.56382 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34175 | 0.56310 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34175 | 0.56310 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34175 | 0.56310 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34175 | 0.56310 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28533 | 0.55866 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32156 | 0.56912 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34175 | 0.56310 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34175 | 0.56310 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32614 | 0.57075 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38213 | 0.58067 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32156 | 0.56912 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.34175 | 0.56310 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33599 | 0.56436 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33599 | 0.56436 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33599 | 0.56436 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33599 | 0.56436 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28887 | 0.55993 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31965 | 0.56968 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33599 | 0.56436 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33599 | 0.56436 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32171 | 0.56890 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38585 | 0.58229 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31965 | 0.56968 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33599 | 0.56436 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32782 | 0.56527 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28154 | 0.55593 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31384 | 0.56601 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31790 | 0.56689 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.39117 | 0.58446 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31384 | 0.56601 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33611 | 0.56117 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03666 | -0.01759 |
| 2 | – | 7 | paired | -0.03042 | -0.01904 |
| 3 | backward_elimination | 4 | paired | -0.02531 | -0.01446 |
| 3 | best_party | 4 | paired | -0.02531 | -0.01446 |
| 3 | cost_aware | 4 | paired | -0.02531 | -0.01446 |
| 3 | diversity_selection | 4 | paired | -0.02531 | -0.01446 |
| 3 | dynamic_selection | 4 | paired | -0.08173 | -0.01890 |
| 3 | equal_weights | 4 | paired | -0.04550 | -0.00844 |
| 3 | exhaustive_selection | 4 | paired | -0.02531 | -0.01446 |
| 3 | forward_selection | 4 | paired | -0.02531 | -0.01446 |
| 3 | learned_weights | 4 | paired | -0.04092 | -0.00681 |
| 3 | stacking | 4 | paired | +0.01507 | +0.00311 |
| 3 | threshold | 4 | paired | -0.04550 | -0.00844 |
| 3 | top_k | 4 | paired | -0.02531 | -0.01446 |
| 5 | backward_elimination | 9 | paired | -0.02691 | -0.01705 |
| 5 | best_party | 9 | paired | -0.02691 | -0.01705 |
| 5 | cost_aware | 9 | paired | -0.02691 | -0.01705 |
| 5 | diversity_selection | 9 | paired | -0.02691 | -0.01705 |
| 5 | dynamic_selection | 9 | paired | -0.07404 | -0.02148 |
| 5 | equal_weights | 9 | paired | -0.04326 | -0.01172 |
| 5 | exhaustive_selection | 9 | paired | -0.02691 | -0.01705 |
| 5 | forward_selection | 9 | paired | -0.02691 | -0.01705 |
| 5 | learned_weights | 9 | paired | -0.04120 | -0.01251 |
| 5 | stacking | 9 | paired | +0.02294 | +0.00089 |
| 5 | threshold | 9 | paired | -0.04326 | -0.01172 |
| 5 | top_k | 9 | paired | -0.02691 | -0.01705 |
| 6 | – | 4 | paired | -0.03924 | -0.01229 |
| 8 | backward_elimination | 7 | paired | -0.03042 | -0.01904 |
| 8 | best_party | 7 | paired | -0.03042 | -0.01904 |
| 8 | cost_aware | 7 | paired | -0.03042 | -0.01904 |
| 8 | diversity_selection | 7 | paired | -0.03042 | -0.01904 |
| 8 | dynamic_selection | 7 | paired | -0.08498 | -0.02427 |
| 8 | equal_weights | 7 | paired | -0.05269 | -0.01419 |
| 8 | exhaustive_selection | 7 | paired | -0.03042 | -0.01904 |
| 8 | forward_selection | 7 | paired | -0.03042 | -0.01904 |
| 8 | learned_weights | 7 | paired | -0.04863 | -0.01331 |
| 8 | stacking | 7 | paired | +0.02465 | +0.00426 |
| 8 | threshold | 7 | paired | -0.05269 | -0.01419 |
| 8 | top_k | 7 | paired | -0.03042 | -0.01904 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.01685 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.01685 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02089 | +0.00275 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.01685 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03544 | -0.01630 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04715 | -0.01145 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04715 | -0.01145 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.01685 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.01685 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.01685 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02755 | -0.01685 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08025 | -0.02155 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04358 | -0.01088 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0156 | 0.2045 | – | – | – |
| 2 | – | – | 0.0135 | 0.1782 | – | – | – |
| 3 | – | – | 10.7334 | – | backward_elimination 0.2749, best_party 0.2068, cost_aware 0.1972, diversity_selection 0.1805, dynamic_selection 0.2869, equal_weights 0.2895, exhaustive_selection 0.2061, forward_selection 0.2036, learned_weights 0.2937, stacking 0.2895, threshold 0.2895, top_k 0.2149 | – | – |
| 4 | – | – | 26.7542 | 0.3905 | – | – | – |
| 5 | – | – | 11.3437 | – | backward_elimination 0.2721, best_party 0.2159, cost_aware 0.2316, diversity_selection 0.2780, dynamic_selection 0.3292, equal_weights 0.3222, exhaustive_selection 0.2098, forward_selection 0.2085, learned_weights 0.2951, stacking 0.2804, threshold 0.2613, top_k 0.1769 | – | – |
| 6 | – | – | 0.0124 | 0.1027 | – | – | – |
| 7 | – | – | 26.6975 | 0.2595 | – | – | – |
| 8 | – | – | 10.7272 | – | backward_elimination 0.2097, best_party 0.1937, cost_aware 0.1858, diversity_selection 0.1826, dynamic_selection 0.2661, equal_weights 0.2710, exhaustive_selection 0.1773, forward_selection 0.1836, learned_weights 0.2584, stacking 0.2539, threshold 0.2644, top_k 0.1767 | – | – |
| 9 | – | – | 22.9030 | 0.3336 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
