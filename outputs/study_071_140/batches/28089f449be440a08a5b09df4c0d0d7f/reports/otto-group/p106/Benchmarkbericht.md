# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55660 | 0.72075 |
| 2 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50047 | 0.65498 |
| 2 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54274 | 0.70168 |
| 2 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55660 | 0.72075 |
| 2 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55842 | 0.72325 |
| 2 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55660 | 0.72075 |
| 2 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55660 | 0.72075 |
| 2 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55660 | 0.72075 |
| 2 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53770 | 0.70208 |
| 2 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65763 | 0.74806 |
| 2 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54274 | 0.70168 |
| 2 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55660 | 0.72075 |
| 3 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49580 | 0.65966 |
| 4 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46195 | 0.63049 |
| 5 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50047 | 0.65498 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 8 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56491 | 0.72269 |
| 8 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53460 | 0.66863 |
| 8 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55129 | 0.70006 |
| 8 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56491 | 0.72269 |
| 8 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56796 | 0.72398 |
| 8 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56491 | 0.72269 |
| 8 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56491 | 0.72269 |
| 8 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56491 | 0.72269 |
| 8 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56733 | 0.71938 |
| 8 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65503 | 0.74887 |
| 8 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53460 | 0.66863 |
| 8 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56491 | 0.72269 |
| 9 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55632 | 0.72277 |
| 9 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49580 | 0.65966 |
| 9 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55128 | 0.71033 |
| 9 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55632 | 0.72277 |
| 9 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55948 | 0.72422 |
| 9 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55632 | 0.72277 |
| 9 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55632 | 0.72277 |
| 9 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55632 | 0.72277 |
| 9 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53964 | 0.70960 |
| 9 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65526 | 0.75057 |
| 9 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55632 | 0.72277 |
| 9 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55632 | 0.72277 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.10768 | -0.03143 |
| 2 | best_party | 1 | paired | -0.16381 | -0.09720 |
| 2 | cost_aware | 1 | paired | -0.12154 | -0.05050 |
| 2 | diversity_selection | 1 | paired | -0.10768 | -0.03143 |
| 2 | dynamic_selection | 1 | paired | -0.10586 | -0.02893 |
| 2 | equal_weights | 1 | paired | -0.10768 | -0.03143 |
| 2 | exhaustive_selection | 1 | paired | -0.10768 | -0.03143 |
| 2 | forward_selection | 1 | paired | -0.10768 | -0.03143 |
| 2 | learned_weights | 1 | paired | -0.12658 | -0.05010 |
| 2 | stacking | 1 | paired | -0.00665 | -0.00412 |
| 2 | threshold | 1 | paired | -0.12154 | -0.05050 |
| 2 | top_k | 1 | paired | -0.10768 | -0.03143 |
| 3 | – | 7 | paired | -0.16652 | -0.09502 |
| 4 | – | 6 | paired | -0.20891 | -0.12702 |
| 5 | – | 1 | paired | -0.16381 | -0.09720 |
| 8 | backward_elimination | 6 | paired | -0.10594 | -0.03483 |
| 8 | best_party | 6 | paired | -0.13626 | -0.08888 |
| 8 | cost_aware | 6 | paired | -0.11956 | -0.05745 |
| 8 | diversity_selection | 6 | paired | -0.10594 | -0.03483 |
| 8 | dynamic_selection | 6 | paired | -0.10289 | -0.03353 |
| 8 | equal_weights | 6 | paired | -0.10594 | -0.03483 |
| 8 | exhaustive_selection | 6 | paired | -0.10594 | -0.03483 |
| 8 | forward_selection | 6 | paired | -0.10594 | -0.03483 |
| 8 | learned_weights | 6 | paired | -0.10352 | -0.03814 |
| 8 | stacking | 6 | paired | -0.01582 | -0.00865 |
| 8 | threshold | 6 | paired | -0.13626 | -0.08888 |
| 8 | top_k | 6 | paired | -0.10594 | -0.03483 |
| 9 | backward_elimination | 7 | paired | -0.10600 | -0.03192 |
| 9 | best_party | 7 | paired | -0.16652 | -0.09502 |
| 9 | cost_aware | 7 | paired | -0.11104 | -0.04436 |
| 9 | diversity_selection | 7 | paired | -0.10600 | -0.03192 |
| 9 | dynamic_selection | 7 | paired | -0.10283 | -0.03046 |
| 9 | equal_weights | 7 | paired | -0.10600 | -0.03192 |
| 9 | exhaustive_selection | 7 | paired | -0.10600 | -0.03192 |
| 9 | forward_selection | 7 | paired | -0.10600 | -0.03192 |
| 9 | learned_weights | 7 | paired | -0.12268 | -0.04509 |
| 9 | stacking | 7 | paired | -0.00706 | -0.00412 |
| 9 | threshold | 7 | paired | -0.10600 | -0.03192 |
| 9 | top_k | 7 | paired | -0.10600 | -0.03192 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00985 | -0.00563 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17975 | -0.10642 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11759 | -0.04444 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15553 | -0.09370 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10386 | -0.03097 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11738 | -0.05077 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12126 | -0.05710 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.8327 | 0.0434 | – | – | – |
| 2 | – | – | 9.7407 | – | backward_elimination 0.0522, best_party 0.0169, cost_aware 0.0326, diversity_selection 0.0482, dynamic_selection 0.0645, equal_weights 0.0484, exhaustive_selection 0.0473, forward_selection 0.0473, learned_weights 0.0511, stacking 0.0484, threshold 0.0324, top_k 0.0487 | – | – |
| 3 | – | – | 0.0059 | 0.0308 | – | – | – |
| 4 | – | – | 0.0052 | 0.0253 | – | – | – |
| 5 | – | – | 0.0063 | 0.0315 | – | – | – |
| 6 | – | – | 12.4411 | 0.0422 | – | – | – |
| 7 | – | – | 13.7234 | 0.0431 | – | – | – |
| 8 | – | – | 6.9292 | – | backward_elimination 0.0482, best_party 0.0172, cost_aware 0.0323, diversity_selection 0.0498, dynamic_selection 0.0502, equal_weights 0.0488, exhaustive_selection 0.0491, forward_selection 0.0489, learned_weights 0.0486, stacking 0.0496, threshold 0.0172, top_k 0.0487 | – | – |
| 9 | – | – | 7.2825 | – | backward_elimination 0.0487, best_party 0.0168, cost_aware 0.0327, diversity_selection 0.0492, dynamic_selection 0.0495, equal_weights 0.0501, exhaustive_selection 0.0456, forward_selection 0.0462, learned_weights 0.0448, stacking 0.0462, threshold 0.0450, top_k 0.0458 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
