# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52120 | 0.88754 |
| 2 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60484 | 0.89008 |
| 2 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46978 | 0.88267 |
| 4 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 5 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46978 | 0.88267 |
| 5 | bank-marketing | linear_svm | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51510 | 0.88676 |
| 5 | bank-marketing | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89119 |
| 5 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 6 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47548 | 0.88311 |
| 6 | bank-marketing | linear_svm | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51852 | 0.88709 |
| 6 | bank-marketing | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60763 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47548 | 0.88311 |
| 8 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.14856 | -0.00851 |
| 2 | backward_elimination | 4 | paired | -0.01312 | +0.00044 |
| 2 | best_party | 4 | paired | -0.01312 | +0.00044 |
| 2 | cost_aware | 4 | paired | -0.01312 | +0.00044 |
| 2 | diversity_selection | 4 | paired | -0.01312 | +0.00044 |
| 2 | dynamic_selection | 4 | paired | -0.14856 | -0.00851 |
| 2 | equal_weights | 4 | paired | -0.14856 | -0.00851 |
| 2 | exhaustive_selection | 4 | paired | -0.01312 | +0.00044 |
| 2 | forward_selection | 4 | paired | -0.01312 | +0.00044 |
| 2 | learned_weights | 4 | paired | -0.09629 | -0.00398 |
| 2 | stacking | 4 | paired | -0.01265 | -0.00144 |
| 2 | threshold | 4 | paired | -0.01312 | +0.00044 |
| 2 | top_k | 4 | paired | -0.01312 | +0.00044 |
| 3 | – | 9 | paired | -0.15297 | -0.00829 |
| 5 | backward_elimination | 9 | paired | -0.15297 | -0.00829 |
| 5 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 5 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 5 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 5 | dynamic_selection | 9 | paired | -0.15382 | -0.00796 |
| 5 | equal_weights | 9 | paired | -0.15382 | -0.00796 |
| 5 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 5 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 5 | learned_weights | 9 | paired | -0.10765 | -0.00420 |
| 5 | stacking | 9 | paired | -0.01446 | +0.00022 |
| 5 | threshold | 9 | paired | -0.00957 | +0.00122 |
| 5 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 6 | backward_elimination | 8 | paired | -0.13790 | -0.00796 |
| 6 | best_party | 8 | paired | -0.00153 | +0.00044 |
| 6 | cost_aware | 8 | paired | -0.00153 | +0.00044 |
| 6 | diversity_selection | 8 | paired | -0.00153 | +0.00044 |
| 6 | dynamic_selection | 8 | paired | -0.14444 | -0.00807 |
| 6 | equal_weights | 8 | paired | -0.14444 | -0.00807 |
| 6 | exhaustive_selection | 8 | paired | -0.00153 | +0.00044 |
| 6 | forward_selection | 8 | paired | -0.00153 | +0.00044 |
| 6 | learned_weights | 8 | paired | -0.09486 | -0.00398 |
| 6 | stacking | 8 | paired | -0.00575 | +0.00044 |
| 6 | threshold | 8 | paired | -0.00153 | +0.00044 |
| 6 | top_k | 8 | paired | -0.00153 | +0.00044 |
| 7 | – | 8 | paired | -0.13790 | -0.00796 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10133 | -0.00527 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01095 | -0.00026 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09960 | -0.00405 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14648 | -0.00826 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0029 | 0.0127 | – | – | – |
| 2 | – | – | 0.5479 | – | backward_elimination 0.0090, best_party 0.0076, cost_aware 0.0077, diversity_selection 0.0076, dynamic_selection 0.0363, equal_weights 0.0344, exhaustive_selection 0.0077, forward_selection 0.0075, learned_weights 0.0339, stacking 0.0343, threshold 0.0078, top_k 0.0078 | – | – |
| 3 | – | – | 0.0030 | 0.0125 | – | – | – |
| 4 | – | – | 0.2373 | 0.0231 | – | – | – |
| 5 | – | – | 0.4613 | – | backward_elimination 0.0079, best_party 0.0076, cost_aware 0.0080, diversity_selection 0.0072, dynamic_selection 0.0338, equal_weights 0.0327, exhaustive_selection 0.0069, forward_selection 0.0076, learned_weights 0.0322, stacking 0.0324, threshold 0.0076, top_k 0.0080 | – | – |
| 6 | – | – | 0.5002 | – | backward_elimination 0.0071, best_party 0.0071, cost_aware 0.0077, diversity_selection 0.0080, dynamic_selection 0.0343, equal_weights 0.0334, exhaustive_selection 0.0078, forward_selection 0.0071, learned_weights 0.0330, stacking 0.0325, threshold 0.0077, top_k 0.0077 | – | – |
| 7 | – | – | 0.0029 | 0.0119 | – | – | – |
| 8 | – | – | 0.2239 | 0.0222 | – | – | – |
| 9 | – | – | 0.2238 | 0.0215 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
