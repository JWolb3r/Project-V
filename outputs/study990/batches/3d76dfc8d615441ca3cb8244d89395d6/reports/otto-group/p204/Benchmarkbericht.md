# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58101 | 0.69126 |
| 1 | otto-group | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47335 | 0.57401 |
| 1 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58101 | 0.69126 |
| 1 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58101 | 0.69126 |
| 1 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55990 | 0.70168 |
| 1 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52496 | 0.67364 |
| 1 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58101 | 0.69126 |
| 1 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58101 | 0.69126 |
| 1 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57602 | 0.69045 |
| 1 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66703 | 0.74071 |
| 1 | otto-group | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55361 | 0.64746 |
| 1 | otto-group | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58101 | 0.69126 |
| 2 | otto-group | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42881 | 0.51398 |
| 3 | otto-group | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26873 | 0.39948 |
| 4 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57806 | 0.68649 |
| 6 | otto-group | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43987 | 0.55389 |
| 6 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57783 | 0.67098 |
| 6 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57806 | 0.68649 |
| 6 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56141 | 0.69441 |
| 6 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58229 | 0.69821 |
| 6 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57806 | 0.68649 |
| 6 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57806 | 0.68649 |
| 6 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54315 | 0.66007 |
| 6 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66648 | 0.74741 |
| 6 | otto-group | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53706 | 0.63203 |
| 6 | otto-group | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57594 | 0.68269 |
| 7 | otto-group | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40417 | 0.47713 |
| 8 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54854 | 0.67631 |
| 8 | otto-group | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42595 | 0.54137 |
| 8 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54951 | 0.64665 |
| 8 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54854 | 0.67631 |
| 8 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55505 | 0.70063 |
| 8 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54443 | 0.68188 |
| 8 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54854 | 0.67631 |
| 8 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54854 | 0.67631 |
| 8 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55211 | 0.68067 |
| 8 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66411 | 0.74378 |
| 8 | otto-group | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52790 | 0.61740 |
| 8 | otto-group | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54854 | 0.67631 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.12654 | -0.07628 |
| 1 | best_party | 9 | paired | -0.23420 | -0.19352 |
| 1 | cost_aware | 9 | paired | -0.12654 | -0.07628 |
| 1 | diversity_selection | 9 | paired | -0.12654 | -0.07628 |
| 1 | dynamic_selection | 9 | paired | -0.14765 | -0.06585 |
| 1 | equal_weights | 9 | paired | -0.18259 | -0.09389 |
| 1 | exhaustive_selection | 9 | paired | -0.12654 | -0.07628 |
| 1 | forward_selection | 9 | paired | -0.12654 | -0.07628 |
| 1 | learned_weights | 9 | paired | -0.13153 | -0.07708 |
| 1 | stacking | 9 | paired | -0.04052 | -0.02683 |
| 1 | threshold | 9 | paired | -0.15394 | -0.12007 |
| 1 | top_k | 9 | paired | -0.12654 | -0.07628 |
| 2 | – | 9 | paired | -0.27874 | -0.25356 |
| 3 | – | 4 | paired | -0.43812 | -0.36781 |
| 6 | backward_elimination | 4 | paired | -0.12879 | -0.08080 |
| 6 | best_party | 4 | paired | -0.26698 | -0.21340 |
| 6 | cost_aware | 4 | paired | -0.12902 | -0.09632 |
| 6 | diversity_selection | 4 | paired | -0.12879 | -0.08080 |
| 6 | dynamic_selection | 4 | paired | -0.14543 | -0.07288 |
| 6 | equal_weights | 4 | paired | -0.12455 | -0.06909 |
| 6 | exhaustive_selection | 4 | paired | -0.12879 | -0.08080 |
| 6 | forward_selection | 4 | paired | -0.12879 | -0.08080 |
| 6 | learned_weights | 4 | paired | -0.16369 | -0.10722 |
| 6 | stacking | 4 | paired | -0.04037 | -0.01988 |
| 6 | threshold | 4 | paired | -0.16978 | -0.13526 |
| 6 | top_k | 4 | paired | -0.13091 | -0.08460 |
| 7 | – | 5 | paired | -0.30396 | -0.29040 |
| 8 | backward_elimination | 5 | paired | -0.15958 | -0.09122 |
| 8 | best_party | 5 | paired | -0.28217 | -0.22616 |
| 8 | cost_aware | 5 | paired | -0.15862 | -0.12088 |
| 8 | diversity_selection | 5 | paired | -0.15958 | -0.09122 |
| 8 | dynamic_selection | 5 | paired | -0.15307 | -0.06690 |
| 8 | equal_weights | 5 | paired | -0.16370 | -0.08565 |
| 8 | exhaustive_selection | 5 | paired | -0.15958 | -0.09122 |
| 8 | forward_selection | 5 | paired | -0.15958 | -0.09122 |
| 8 | learned_weights | 5 | paired | -0.15602 | -0.08686 |
| 8 | stacking | 5 | paired | -0.04401 | -0.02376 |
| 8 | threshold | 5 | paired | -0.18023 | -0.15013 |
| 8 | top_k | 5 | paired | -0.15958 | -0.09122 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04163 | -0.02349 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15042 | -0.09039 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13901 | -0.08403 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13806 | -0.09782 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14872 | -0.06855 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15695 | -0.08288 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.34027 | -0.30392 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26112 | -0.21103 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16798 | -0.13515 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3097 | – | backward_elimination 8.6973, best_party 2.1723, cost_aware 6.0935, diversity_selection 8.2329, dynamic_selection 15.1570, equal_weights 14.3224, exhaustive_selection 10.3161, forward_selection 9.1349, learned_weights 12.2708, stacking 15.8007, threshold 4.3620, top_k 10.4779 | 11288576 | – |
| 2 | – | – | 0.0782 | 3.0205 | – | 1216512 | – |
| 3 | – | – | 0.0450 | 1.8701 | – | 1429504 | – |
| 4 | – | – | 0.5914 | 8.3685 | – | – | – |
| 5 | – | – | 0.3534 | 5.1032 | – | – | – |
| 6 | – | – | 0.8971 | – | backward_elimination 10.2042, best_party 3.6814, cost_aware 8.2601, diversity_selection 11.9720, dynamic_selection 14.3960, equal_weights 15.1124, exhaustive_selection 9.3027, forward_selection 8.2014, learned_weights 12.5803, stacking 13.3617, threshold 5.8376, top_k 11.4024 | 10919936 | – |
| 7 | – | – | 0.1054 | 3.6178 | – | 1564672 | – |
| 8 | – | – | 0.8377 | – | backward_elimination 9.5746, best_party 2.1314, cost_aware 8.0989, diversity_selection 10.9199, dynamic_selection 16.0771, equal_weights 14.5608, exhaustive_selection 12.4702, forward_selection 14.2367, learned_weights 16.1749, stacking 17.6917, threshold 5.2116, top_k 8.3312 | 11087872 | – |
| 9 | – | – | 0.2927 | 5.4430 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
