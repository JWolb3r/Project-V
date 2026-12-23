# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.72277 |
| 2 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49580 | 0.65966 |
| 2 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55128 | 0.71033 |
| 2 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.72277 |
| 2 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55948 | 0.72422 |
| 2 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.72277 |
| 2 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.72277 |
| 2 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.72277 |
| 2 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53964 | 0.70960 |
| 2 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65526 | 0.75057 |
| 2 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.72277 |
| 2 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.72277 |
| 3 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56491 | 0.72269 |
| 3 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53460 | 0.66863 |
| 3 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55129 | 0.70006 |
| 3 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56491 | 0.72269 |
| 3 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56796 | 0.72398 |
| 3 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56491 | 0.72269 |
| 3 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56491 | 0.72269 |
| 3 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56491 | 0.72269 |
| 3 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56733 | 0.71938 |
| 3 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65503 | 0.74887 |
| 3 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53460 | 0.66863 |
| 3 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56491 | 0.72269 |
| 4 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49580 | 0.65966 |
| 5 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55660 | 0.72075 |
| 5 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50047 | 0.65498 |
| 5 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54274 | 0.70168 |
| 5 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55660 | 0.72075 |
| 5 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55842 | 0.72325 |
| 5 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55660 | 0.72075 |
| 5 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55660 | 0.72075 |
| 5 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55660 | 0.72075 |
| 5 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53770 | 0.70208 |
| 5 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65763 | 0.74806 |
| 5 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54274 | 0.70168 |
| 5 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55660 | 0.72075 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46195 | 0.63049 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50047 | 0.65498 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.10600 | -0.03192 |
| 2 | best_party | 8 | paired | -0.16652 | -0.09502 |
| 2 | cost_aware | 8 | paired | -0.11104 | -0.04436 |
| 2 | diversity_selection | 8 | paired | -0.10600 | -0.03192 |
| 2 | dynamic_selection | 8 | paired | -0.10283 | -0.03046 |
| 2 | equal_weights | 8 | paired | -0.10600 | -0.03192 |
| 2 | exhaustive_selection | 8 | paired | -0.10600 | -0.03192 |
| 2 | forward_selection | 8 | paired | -0.10600 | -0.03192 |
| 2 | learned_weights | 8 | paired | -0.12268 | -0.04509 |
| 2 | stacking | 8 | paired | -0.00706 | -0.00412 |
| 2 | threshold | 8 | paired | -0.10600 | -0.03192 |
| 2 | top_k | 8 | paired | -0.10600 | -0.03192 |
| 3 | backward_elimination | 6 | paired | -0.10594 | -0.03483 |
| 3 | best_party | 6 | paired | -0.13626 | -0.08888 |
| 3 | cost_aware | 6 | paired | -0.11956 | -0.05745 |
| 3 | diversity_selection | 6 | paired | -0.10594 | -0.03483 |
| 3 | dynamic_selection | 6 | paired | -0.10289 | -0.03353 |
| 3 | equal_weights | 6 | paired | -0.10594 | -0.03483 |
| 3 | exhaustive_selection | 6 | paired | -0.10594 | -0.03483 |
| 3 | forward_selection | 6 | paired | -0.10594 | -0.03483 |
| 3 | learned_weights | 6 | paired | -0.10352 | -0.03814 |
| 3 | stacking | 6 | paired | -0.01582 | -0.00865 |
| 3 | threshold | 6 | paired | -0.13626 | -0.08888 |
| 3 | top_k | 6 | paired | -0.10594 | -0.03483 |
| 4 | – | 8 | paired | -0.16652 | -0.09502 |
| 5 | backward_elimination | 1 | paired | -0.10768 | -0.03143 |
| 5 | best_party | 1 | paired | -0.16381 | -0.09720 |
| 5 | cost_aware | 1 | paired | -0.12154 | -0.05050 |
| 5 | diversity_selection | 1 | paired | -0.10768 | -0.03143 |
| 5 | dynamic_selection | 1 | paired | -0.10586 | -0.02893 |
| 5 | equal_weights | 1 | paired | -0.10768 | -0.03143 |
| 5 | exhaustive_selection | 1 | paired | -0.10768 | -0.03143 |
| 5 | forward_selection | 1 | paired | -0.10768 | -0.03143 |
| 5 | learned_weights | 1 | paired | -0.12658 | -0.05010 |
| 5 | stacking | 1 | paired | -0.00665 | -0.00412 |
| 5 | threshold | 1 | paired | -0.12154 | -0.05050 |
| 5 | top_k | 1 | paired | -0.10768 | -0.03143 |
| 7 | – | 6 | paired | -0.20891 | -0.12702 |
| 9 | – | 1 | paired | -0.16381 | -0.09720 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12126 | -0.05710 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11759 | -0.04444 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10386 | -0.03097 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00985 | -0.00563 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10654 | -0.03272 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15553 | -0.09370 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17975 | -0.10642 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11738 | -0.05077 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.2174 | 0.0513 | – | – | – |
| 2 | – | – | 7.3594 | – | backward_elimination 0.0581, best_party 0.0171, cost_aware 0.0326, diversity_selection 0.0487, dynamic_selection 0.0665, equal_weights 0.0487, exhaustive_selection 0.0484, forward_selection 0.0490, learned_weights 0.0483, stacking 0.0486, threshold 0.0481, top_k 0.0480 | – | – |
| 3 | – | – | 6.8849 | – | backward_elimination 0.0486, best_party 0.0167, cost_aware 0.0320, diversity_selection 0.0475, dynamic_selection 0.0495, equal_weights 0.0478, exhaustive_selection 0.0628, forward_selection 0.0531, learned_weights 0.0486, stacking 0.0489, threshold 0.0165, top_k 0.0478 | – | – |
| 4 | – | – | 0.0056 | 0.0282 | – | – | – |
| 5 | – | – | 9.7639 | – | backward_elimination 0.0490, best_party 0.0170, cost_aware 0.0333, diversity_selection 0.0486, dynamic_selection 0.0506, equal_weights 0.0487, exhaustive_selection 0.0490, forward_selection 0.0483, learned_weights 0.0483, stacking 0.0491, threshold 0.0325, top_k 0.0488 | – | – |
| 6 | – | – | 12.4990 | 0.0453 | – | – | – |
| 7 | – | – | 0.0055 | 0.0262 | – | – | – |
| 8 | – | – | 13.5841 | 0.0445 | – | – | – |
| 9 | – | – | 0.0059 | 0.0282 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
