# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 3 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 4 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 5 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 6 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89267 | 0.90091 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89052 | 0.89886 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89411 | 0.90265 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89207 | 0.90033 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89006 | 0.89823 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89342 | 0.90164 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89206 | 0.90025 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89619 | 0.90448 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89185 | 0.90006 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89324 | 0.90144 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89547 | 0.90402 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90034 | 0.90925 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89252 | 0.90070 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89003 | 0.89816 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.00026 | -0.00033 |
| 4 | – | 1 | paired | -0.00076 | -0.00073 |
| 5 | – | 6 | paired | -0.48496 | -0.21754 |
| 7 | backward_elimination | 1 | paired | -0.00076 | -0.00073 |
| 7 | best_party | 1 | paired | -0.00076 | -0.00073 |
| 7 | cost_aware | 1 | paired | -0.00076 | -0.00073 |
| 7 | diversity_selection | 1 | paired | +0.00185 | +0.00195 |
| 7 | dynamic_selection | 1 | paired | -0.00030 | -0.00010 |
| 7 | equal_weights | 1 | paired | +0.00329 | +0.00368 |
| 7 | exhaustive_selection | 1 | paired | -0.00076 | -0.00073 |
| 7 | forward_selection | 1 | paired | -0.00076 | -0.00073 |
| 7 | learned_weights | 1 | paired | -0.00076 | -0.00073 |
| 7 | stacking | 1 | paired | +0.00125 | +0.00136 |
| 7 | threshold | 1 | paired | -0.00076 | -0.00073 |
| 7 | top_k | 1 | paired | -0.00076 | -0.00073 |
| 8 | backward_elimination | 6 | paired | +0.00036 | +0.00033 |
| 8 | best_party | 6 | paired | +0.00036 | +0.00033 |
| 8 | cost_aware | 6 | paired | +0.00036 | +0.00033 |
| 8 | diversity_selection | 6 | paired | +0.00348 | +0.00348 |
| 8 | dynamic_selection | 6 | paired | +0.00211 | +0.00209 |
| 8 | equal_weights | 6 | paired | +0.00624 | +0.00631 |
| 8 | exhaustive_selection | 6 | paired | +0.00036 | +0.00033 |
| 8 | forward_selection | 6 | paired | +0.00036 | +0.00033 |
| 8 | learned_weights | 6 | paired | +0.00036 | +0.00033 |
| 8 | stacking | 6 | paired | +0.00191 | +0.00189 |
| 8 | threshold | 6 | paired | +0.00036 | +0.00033 |
| 8 | top_k | 6 | paired | +0.00036 | +0.00033 |
| 9 | backward_elimination | 3 | paired | -0.00026 | -0.00033 |
| 9 | best_party | 3 | paired | -0.00026 | -0.00033 |
| 9 | cost_aware | 3 | paired | -0.00026 | -0.00033 |
| 9 | diversity_selection | 3 | paired | +0.00296 | +0.00294 |
| 9 | dynamic_selection | 3 | paired | +0.00518 | +0.00552 |
| 9 | equal_weights | 3 | paired | +0.01005 | +0.01075 |
| 9 | exhaustive_selection | 3 | paired | -0.00026 | -0.00033 |
| 9 | forward_selection | 3 | paired | -0.00026 | -0.00033 |
| 9 | learned_weights | 3 | paired | -0.00026 | -0.00033 |
| 9 | stacking | 3 | paired | +0.00223 | +0.00220 |
| 9 | threshold | 3 | paired | -0.00026 | -0.00033 |
| 9 | top_k | 3 | paired | -0.00026 | -0.00033 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00180 | +0.00182 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00233 | +0.00250 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16199 | -0.07287 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00022 | -0.00025 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00276 | +0.00279 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00653 | +0.00692 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3365 | 0.5335 | – | – | – |
| 2 | – | – | 0.0107 | 0.4915 | – | – | – |
| 3 | – | – | 2.2832 | 0.5183 | – | – | – |
| 4 | – | – | 0.0109 | 0.5003 | – | – | – |
| 5 | – | – | 0.0074 | 0.4216 | – | – | – |
| 6 | – | – | 2.3637 | 0.5762 | – | – | – |
| 7 | – | – | 1.9377 | – | backward_elimination 0.4832, best_party 0.4274, cost_aware 0.4550, diversity_selection 0.8116, dynamic_selection 1.1121, equal_weights 1.1134, exhaustive_selection 0.4292, forward_selection 0.4325, learned_weights 1.1165, stacking 1.1373, threshold 0.4813, top_k 0.4537 | – | – |
| 8 | – | – | 1.8814 | – | backward_elimination 0.4247, best_party 0.4625, cost_aware 0.4321, diversity_selection 0.7997, dynamic_selection 1.2167, equal_weights 1.1486, exhaustive_selection 0.4343, forward_selection 0.4483, learned_weights 1.1089, stacking 1.1300, threshold 0.4327, top_k 0.4184 | – | – |
| 9 | – | – | 1.9840 | – | backward_elimination 0.4702, best_party 0.4177, cost_aware 0.4154, diversity_selection 0.7817, dynamic_selection 1.1776, equal_weights 1.1439, exhaustive_selection 0.4314, forward_selection 0.4284, learned_weights 1.1535, stacking 1.2165, threshold 0.4843, top_k 0.4720 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
