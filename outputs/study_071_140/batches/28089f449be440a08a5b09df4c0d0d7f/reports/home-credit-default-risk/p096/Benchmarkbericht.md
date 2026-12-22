# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48255 | 0.91922 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51211 | 0.91784 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 2 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 3 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47917 | 0.91929 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50430 | 0.91825 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48054 | 0.91917 |
| 5 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48218 | 0.91930 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51262 | 0.91835 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 7 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48845 | 0.91930 |
| 8 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48769 | 0.91935 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00126 | +0.00026 |
| 1 | best_party | 5 | paired | +0.00126 | +0.00026 |
| 1 | cost_aware | 5 | paired | +0.00126 | +0.00026 |
| 1 | diversity_selection | 5 | paired | +0.00126 | +0.00026 |
| 1 | dynamic_selection | 5 | paired | -0.00822 | +0.00023 |
| 1 | equal_weights | 5 | paired | -0.00801 | +0.00024 |
| 1 | exhaustive_selection | 5 | paired | +0.00126 | +0.00026 |
| 1 | forward_selection | 5 | paired | +0.00126 | +0.00026 |
| 1 | learned_weights | 5 | paired | -0.00464 | +0.00018 |
| 1 | stacking | 5 | paired | +0.02492 | -0.00120 |
| 1 | threshold | 5 | paired | -0.00801 | +0.00024 |
| 1 | top_k | 5 | paired | +0.00126 | +0.00026 |
| 2 | – | 9 | paired | -0.00972 | -0.00033 |
| 4 | backward_elimination | 9 | paired | -0.00972 | -0.00033 |
| 4 | best_party | 9 | paired | -0.00972 | -0.00033 |
| 4 | cost_aware | 9 | paired | -0.00972 | -0.00033 |
| 4 | diversity_selection | 9 | paired | -0.00972 | -0.00033 |
| 4 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 4 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 4 | exhaustive_selection | 9 | paired | -0.00972 | -0.00033 |
| 4 | forward_selection | 9 | paired | -0.00972 | -0.00033 |
| 4 | learned_weights | 9 | paired | -0.01109 | -0.00021 |
| 4 | stacking | 9 | paired | +0.01404 | -0.00125 |
| 4 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 4 | top_k | 9 | paired | -0.00972 | -0.00033 |
| 6 | backward_elimination | 3 | paired | -0.00158 | -0.00007 |
| 6 | best_party | 3 | paired | -0.00158 | -0.00007 |
| 6 | cost_aware | 3 | paired | -0.00158 | -0.00007 |
| 6 | diversity_selection | 3 | paired | -0.00158 | -0.00007 |
| 6 | dynamic_selection | 3 | paired | -0.01030 | -0.00015 |
| 6 | equal_weights | 3 | paired | -0.01030 | -0.00015 |
| 6 | exhaustive_selection | 3 | paired | -0.00158 | -0.00007 |
| 6 | forward_selection | 3 | paired | -0.00158 | -0.00007 |
| 6 | learned_weights | 3 | paired | -0.00709 | -0.00011 |
| 6 | stacking | 3 | paired | +0.02335 | -0.00107 |
| 6 | threshold | 3 | paired | -0.01030 | -0.00015 |
| 6 | top_k | 3 | paired | -0.00158 | -0.00007 |
| 7 | – | 5 | paired | +0.00126 | +0.00026 |
| 8 | – | 3 | paired | -0.00158 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02077 | -0.00118 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00761 | -0.00005 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00334 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.5221 | – | backward_elimination 0.1114, best_party 0.1050, cost_aware 0.1041, diversity_selection 0.1041, dynamic_selection 0.2487, equal_weights 0.2211, exhaustive_selection 0.1060, forward_selection 0.1058, learned_weights 0.2264, stacking 0.2212, threshold 0.2218, top_k 0.1020 | – | – |
| 2 | – | – | 0.0266 | 0.2165 | – | – | – |
| 3 | – | – | 70.4911 | 0.4345 | – | – | – |
| 4 | – | – | 34.8660 | – | backward_elimination 0.1210, best_party 0.1160, cost_aware 0.1160, diversity_selection 0.1249, dynamic_selection 0.2415, equal_weights 0.2211, exhaustive_selection 0.1151, forward_selection 0.1141, learned_weights 0.2225, stacking 0.2281, threshold 0.2221, top_k 0.1157 | – | – |
| 5 | – | – | 74.0555 | 0.3353 | – | – | – |
| 6 | – | – | 45.1429 | – | backward_elimination 0.1182, best_party 0.1138, cost_aware 0.1138, diversity_selection 0.1174, dynamic_selection 0.2229, equal_weights 0.2402, exhaustive_selection 0.1157, forward_selection 0.1162, learned_weights 0.2256, stacking 0.2381, threshold 0.2333, top_k 0.1169 | – | – |
| 7 | – | – | 0.0274 | 0.2398 | – | – | – |
| 8 | – | – | 0.0190 | 0.1862 | – | – | – |
| 9 | – | – | 76.5670 | 0.4167 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
