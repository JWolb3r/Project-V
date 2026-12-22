# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50296 | 0.66823 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57199 | 0.72204 |
| 3 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53097 | 0.65207 |
| 3 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57199 | 0.72204 |
| 3 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57199 | 0.72204 |
| 3 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55626 | 0.70435 |
| 3 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57199 | 0.72204 |
| 3 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57199 | 0.72204 |
| 3 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57199 | 0.72204 |
| 3 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.56225 | 0.70249 |
| 3 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66139 | 0.75509 |
| 3 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53097 | 0.65207 |
| 3 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57199 | 0.72204 |
| 4 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37655 | 0.59324 |
| 5 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 5 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47436 | 0.63348 |
| 5 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 5 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 5 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57851 | 0.71768 |
| 5 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 5 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 5 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 5 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57276 | 0.72269 |
| 5 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66277 | 0.75024 |
| 5 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 5 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47193 | 0.62007 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58766 | 0.72689 |
| 9 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50296 | 0.66823 |
| 9 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58766 | 0.72689 |
| 9 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58766 | 0.72689 |
| 9 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58990 | 0.71970 |
| 9 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58766 | 0.72689 |
| 9 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58766 | 0.72689 |
| 9 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58766 | 0.72689 |
| 9 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51857 | 0.68512 |
| 9 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66526 | 0.75000 |
| 9 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50296 | 0.66823 |
| 9 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58766 | 0.72689 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.16789 | -0.08929 |
| 3 | backward_elimination | 8 | paired | -0.09033 | -0.03264 |
| 3 | best_party | 8 | paired | -0.13135 | -0.10262 |
| 3 | cost_aware | 8 | paired | -0.09033 | -0.03264 |
| 3 | diversity_selection | 8 | paired | -0.09033 | -0.03264 |
| 3 | dynamic_selection | 8 | paired | -0.10605 | -0.05034 |
| 3 | equal_weights | 8 | paired | -0.09033 | -0.03264 |
| 3 | exhaustive_selection | 8 | paired | -0.09033 | -0.03264 |
| 3 | forward_selection | 8 | paired | -0.09033 | -0.03264 |
| 3 | learned_weights | 8 | paired | -0.10007 | -0.05220 |
| 3 | stacking | 8 | paired | -0.00092 | +0.00040 |
| 3 | threshold | 8 | paired | -0.13135 | -0.10262 |
| 3 | top_k | 8 | paired | -0.09033 | -0.03264 |
| 4 | – | 8 | paired | -0.28576 | -0.16144 |
| 5 | backward_elimination | 2 | paired | -0.08012 | -0.02691 |
| 5 | best_party | 2 | paired | -0.18992 | -0.11870 |
| 5 | cost_aware | 2 | paired | -0.08012 | -0.02691 |
| 5 | diversity_selection | 2 | paired | -0.08012 | -0.02691 |
| 5 | dynamic_selection | 2 | paired | -0.08577 | -0.03450 |
| 5 | equal_weights | 2 | paired | -0.08012 | -0.02691 |
| 5 | exhaustive_selection | 2 | paired | -0.08012 | -0.02691 |
| 5 | forward_selection | 2 | paired | -0.08012 | -0.02691 |
| 5 | learned_weights | 2 | paired | -0.09152 | -0.02949 |
| 5 | stacking | 2 | paired | -0.00152 | -0.00194 |
| 5 | threshold | 2 | paired | -0.08012 | -0.02691 |
| 5 | top_k | 2 | paired | -0.08012 | -0.02691 |
| 7 | – | 2 | paired | -0.19235 | -0.13211 |
| 9 | backward_elimination | 6 | paired | -0.08319 | -0.03062 |
| 9 | best_party | 6 | paired | -0.16789 | -0.08929 |
| 9 | cost_aware | 6 | paired | -0.08319 | -0.03062 |
| 9 | diversity_selection | 6 | paired | -0.08319 | -0.03062 |
| 9 | dynamic_selection | 6 | paired | -0.08096 | -0.03782 |
| 9 | equal_weights | 6 | paired | -0.08319 | -0.03062 |
| 9 | exhaustive_selection | 6 | paired | -0.08319 | -0.03062 |
| 9 | forward_selection | 6 | paired | -0.08319 | -0.03062 |
| 9 | learned_weights | 6 | paired | -0.15228 | -0.07240 |
| 9 | stacking | 6 | paired | -0.00559 | -0.00751 |
| 9 | threshold | 6 | paired | -0.16789 | -0.08929 |
| 9 | top_k | 6 | paired | -0.08319 | -0.03062 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12646 | -0.07294 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16305 | -0.10353 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09093 | -0.04089 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00268 | -0.00302 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11462 | -0.05136 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21533 | -0.12761 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0062 | 0.0301 | – | – | – |
| 2 | – | – | 14.1199 | 0.0466 | – | – | – |
| 3 | – | – | 10.1082 | – | backward_elimination 0.0410, best_party 0.0290, cost_aware 0.0529, diversity_selection 0.0477, dynamic_selection 0.0688, equal_weights 0.0460, exhaustive_selection 0.0486, forward_selection 0.0428, learned_weights 0.0429, stacking 0.0460, threshold 0.0217, top_k 0.0447 | – | – |
| 4 | – | – | 0.0084 | 0.0347 | – | – | – |
| 5 | – | – | 10.2360 | – | backward_elimination 0.0430, best_party 0.0226, cost_aware 0.0444, diversity_selection 0.0432, dynamic_selection 0.0691, equal_weights 0.0465, exhaustive_selection 0.0489, forward_selection 0.0449, learned_weights 0.0433, stacking 0.0637, threshold 0.0444, top_k 0.0400 | – | – |
| 6 | – | – | 13.5874 | 0.0510 | – | – | – |
| 7 | – | – | 0.0077 | 0.0549 | – | – | – |
| 8 | – | – | 13.4381 | 0.0471 | – | – | – |
| 9 | – | – | 10.3480 | – | backward_elimination 0.0426, best_party 0.0223, cost_aware 0.0442, diversity_selection 0.0419, dynamic_selection 0.0505, equal_weights 0.0433, exhaustive_selection 0.0440, forward_selection 0.0431, learned_weights 0.0453, stacking 0.0458, threshold 0.0233, top_k 0.0494 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
