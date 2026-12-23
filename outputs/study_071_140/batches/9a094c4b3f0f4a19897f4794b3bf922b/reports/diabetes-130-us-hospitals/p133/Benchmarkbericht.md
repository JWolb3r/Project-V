# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31810 | 0.55037 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26427 | 0.54484 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29720 | 0.56426 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31457 | 0.57121 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36559 | 0.58545 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40195 | 0.59047 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37233 | 0.57658 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24702 | 0.54081 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29335 | 0.56315 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30726 | 0.56922 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38226 | 0.58689 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40051 | 0.59153 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38892 | 0.58581 |
| 6 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29491 | 0.56249 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28093 | 0.55627 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38222 | 0.58847 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40722 | 0.59371 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 8 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38297 | 0.58774 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.07566 | -0.04192 |
| 2 | – | 9 | paired | -0.13174 | -0.04536 |
| 3 | backward_elimination | 7 | paired | -0.02143 | -0.01572 |
| 3 | best_party | 7 | paired | -0.02143 | -0.01572 |
| 3 | cost_aware | 7 | paired | -0.02143 | -0.01572 |
| 3 | diversity_selection | 7 | paired | -0.02143 | -0.01572 |
| 3 | dynamic_selection | 7 | paired | -0.09655 | -0.02803 |
| 3 | equal_weights | 7 | paired | -0.07919 | -0.02108 |
| 3 | exhaustive_selection | 7 | paired | -0.02143 | -0.01572 |
| 3 | forward_selection | 7 | paired | -0.02143 | -0.01572 |
| 3 | learned_weights | 7 | paired | -0.02817 | -0.00685 |
| 3 | stacking | 7 | paired | +0.00819 | -0.00182 |
| 3 | threshold | 7 | paired | -0.02143 | -0.01572 |
| 3 | top_k | 7 | paired | -0.02143 | -0.01572 |
| 4 | – | 6 | paired | -0.14851 | -0.04795 |
| 5 | backward_elimination | 9 | paired | -0.00709 | -0.00439 |
| 5 | best_party | 9 | paired | -0.00709 | -0.00439 |
| 5 | cost_aware | 9 | paired | -0.00709 | -0.00439 |
| 5 | diversity_selection | 9 | paired | -0.00709 | -0.00439 |
| 5 | dynamic_selection | 9 | paired | -0.10266 | -0.02705 |
| 5 | equal_weights | 9 | paired | -0.08875 | -0.02098 |
| 5 | exhaustive_selection | 9 | paired | -0.00709 | -0.00439 |
| 5 | forward_selection | 9 | paired | -0.00709 | -0.00439 |
| 5 | learned_weights | 9 | paired | -0.01375 | -0.00331 |
| 5 | stacking | 9 | paired | +0.00450 | +0.00133 |
| 5 | threshold | 9 | paired | -0.00709 | -0.00439 |
| 5 | top_k | 9 | paired | -0.00709 | -0.00439 |
| 8 | backward_elimination | 6 | paired | -0.01255 | -0.00103 |
| 8 | best_party | 6 | paired | -0.01255 | -0.00103 |
| 8 | cost_aware | 6 | paired | -0.01255 | -0.00103 |
| 8 | diversity_selection | 6 | paired | -0.01255 | -0.00103 |
| 8 | dynamic_selection | 6 | paired | -0.10062 | -0.02628 |
| 8 | equal_weights | 6 | paired | -0.11460 | -0.03249 |
| 8 | exhaustive_selection | 6 | paired | -0.01255 | -0.00103 |
| 8 | forward_selection | 6 | paired | -0.01255 | -0.00103 |
| 8 | learned_weights | 6 | paired | -0.01330 | -0.00029 |
| 8 | stacking | 6 | paired | +0.01169 | +0.00494 |
| 8 | threshold | 6 | paired | -0.01255 | -0.00103 |
| 8 | top_k | 6 | paired | -0.01255 | -0.00103 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00813 | +0.00148 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01841 | -0.00348 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11864 | -0.04508 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09994 | -0.02712 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.00705 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09418 | -0.02485 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0155 | 0.2351 | – | – | – |
| 2 | – | – | 0.0168 | 0.1924 | – | – | – |
| 3 | – | – | 11.3229 | – | backward_elimination 0.1694, best_party 0.1613, cost_aware 0.1555, diversity_selection 0.1524, dynamic_selection 0.5313, equal_weights 0.4976, exhaustive_selection 0.1546, forward_selection 0.1555, learned_weights 0.5244, stacking 0.6058, threshold 0.2197, top_k 0.1858 | – | – |
| 4 | – | – | 0.0164 | 0.1850 | – | – | – |
| 5 | – | – | 10.6437 | – | backward_elimination 0.1977, best_party 0.1867, cost_aware 0.1825, diversity_selection 0.1687, dynamic_selection 0.4933, equal_weights 0.5515, exhaustive_selection 0.1626, forward_selection 0.1851, learned_weights 0.5731, stacking 0.5944, threshold 0.1848, top_k 0.2090 | – | – |
| 6 | – | – | 12.5194 | 0.2973 | – | – | – |
| 7 | – | – | 12.9573 | 0.3225 | – | – | – |
| 8 | – | – | 10.6325 | – | backward_elimination 0.1641, best_party 0.1562, cost_aware 0.1578, diversity_selection 0.1505, dynamic_selection 0.4844, equal_weights 0.4915, exhaustive_selection 0.1487, forward_selection 0.1513, learned_weights 0.4902, stacking 0.5414, threshold 0.1642, top_k 0.1523 | – | – |
| 9 | – | – | 12.7329 | 0.3023 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
