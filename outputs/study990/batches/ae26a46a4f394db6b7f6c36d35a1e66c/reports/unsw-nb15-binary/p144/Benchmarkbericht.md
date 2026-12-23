# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83169 | 0.84245 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89967 | 0.90836 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87339 | 0.88261 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87339 | 0.88261 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89967 | 0.90836 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90134 | 0.90992 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89967 | 0.90817 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89967 | 0.90836 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89967 | 0.90836 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87792 | 0.88673 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89737 | 0.90573 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89768 | 0.90625 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88873 | 0.89706 |
| 4 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87035 | 0.88039 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89103 | 0.89915 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89167 | 0.90079 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88820 | 0.89655 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89103 | 0.89915 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90221 | 0.91076 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89937 | 0.90785 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89103 | 0.89915 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89103 | 0.89915 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89091 | 0.89958 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89879 | 0.90712 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89937 | 0.90785 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88820 | 0.89655 |
| 6 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84609 | 0.85733 |
| 7 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89496 | 0.90297 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84609 | 0.85733 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89210 | 0.90031 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89356 | 0.90173 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90258 | 0.91085 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89948 | 0.90773 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89496 | 0.90297 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89356 | 0.90173 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89202 | 0.90015 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90046 | 0.90844 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89765 | 0.90603 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89256 | 0.90066 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.05860 | -0.05605 |
| 3 | backward_elimination | 8 | paired | +0.00972 | +0.01019 |
| 3 | best_party | 8 | paired | -0.01655 | -0.01556 |
| 3 | cost_aware | 8 | paired | -0.01655 | -0.01556 |
| 3 | diversity_selection | 8 | paired | +0.00972 | +0.01019 |
| 3 | dynamic_selection | 8 | paired | +0.01139 | +0.01175 |
| 3 | equal_weights | 8 | paired | +0.00973 | +0.01001 |
| 3 | exhaustive_selection | 8 | paired | +0.00972 | +0.01019 |
| 3 | forward_selection | 8 | paired | +0.00972 | +0.01019 |
| 3 | learned_weights | 8 | paired | -0.01202 | -0.01143 |
| 3 | stacking | 8 | paired | +0.00742 | +0.00756 |
| 3 | threshold | 8 | paired | +0.00774 | +0.00809 |
| 3 | top_k | 8 | paired | -0.00121 | -0.00110 |
| 4 | – | 8 | paired | -0.01959 | -0.01777 |
| 5 | backward_elimination | 7 | paired | +0.00075 | +0.00066 |
| 5 | best_party | 7 | paired | +0.00139 | +0.00230 |
| 5 | cost_aware | 7 | paired | -0.00208 | -0.00194 |
| 5 | diversity_selection | 7 | paired | +0.00075 | +0.00066 |
| 5 | dynamic_selection | 7 | paired | +0.01193 | +0.01226 |
| 5 | equal_weights | 7 | paired | +0.00908 | +0.00936 |
| 5 | exhaustive_selection | 7 | paired | +0.00075 | +0.00066 |
| 5 | forward_selection | 7 | paired | +0.00075 | +0.00066 |
| 5 | learned_weights | 7 | paired | +0.00062 | +0.00109 |
| 5 | stacking | 7 | paired | +0.00850 | +0.00863 |
| 5 | threshold | 7 | paired | +0.00908 | +0.00936 |
| 5 | top_k | 7 | paired | -0.00208 | -0.00194 |
| 6 | – | 2 | paired | -0.04472 | -0.04163 |
| 9 | backward_elimination | 2 | paired | +0.00414 | +0.00400 |
| 9 | best_party | 2 | paired | -0.04472 | -0.04163 |
| 9 | cost_aware | 2 | paired | +0.00128 | +0.00135 |
| 9 | diversity_selection | 2 | paired | +0.00274 | +0.00277 |
| 9 | dynamic_selection | 2 | paired | +0.01176 | +0.01189 |
| 9 | equal_weights | 2 | paired | +0.00866 | +0.00877 |
| 9 | exhaustive_selection | 2 | paired | +0.00414 | +0.00400 |
| 9 | forward_selection | 2 | paired | +0.00274 | +0.00277 |
| 9 | learned_weights | 2 | paired | +0.00120 | +0.00119 |
| 9 | stacking | 2 | paired | +0.00964 | +0.00948 |
| 9 | threshold | 2 | paired | +0.00683 | +0.00707 |
| 9 | top_k | 2 | paired | +0.00174 | +0.00169 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00788 | +0.00817 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00487 | +0.00495 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00852 | +0.00856 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00440 | +0.00454 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01996 | -0.01830 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00052 | -0.00045 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00578 | -0.00539 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04097 | -0.03848 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00340 | -0.00305 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00487 | +0.00495 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01169 | +0.01197 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00916 | +0.00938 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00440 | +0.00454 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1468 | 0.5778 | – | 3178496 | – |
| 2 | – | – | 4.9147 | 2.0033 | – | – | – |
| 3 | – | – | 6.8616 | – | backward_elimination 3.3997, best_party 0.7122, cost_aware 0.6501, diversity_selection 4.1990, dynamic_selection 5.0675, equal_weights 4.9562, exhaustive_selection 3.2619, forward_selection 3.3935, learned_weights 4.9698, stacking 4.6909, threshold 3.0206, top_k 1.5644 | 25063424 | – |
| 4 | – | – | 0.1307 | 0.6624 | – | 3194880 | – |
| 5 | – | – | 5.2740 | – | backward_elimination 3.6621, best_party 0.6658, cost_aware 1.4395, diversity_selection 2.3969, dynamic_selection 4.9307, equal_weights 5.3449, exhaustive_selection 3.0783, forward_selection 3.0966, learned_weights 3.8750, stacking 3.5027, threshold 3.2739, top_k 1.0410 | 23379968 | – |
| 6 | – | – | 0.0890 | 0.9952 | – | 2990080 | – |
| 7 | – | – | 4.6906 | 2.3547 | – | – | – |
| 8 | – | – | 6.5345 | 2.6391 | – | – | – |
| 9 | – | – | 6.6569 | – | backward_elimination 2.9513, best_party 0.7587, cost_aware 1.7132, diversity_selection 3.1688, dynamic_selection 4.5936, equal_weights 4.9150, exhaustive_selection 2.7707, forward_selection 3.2638, learned_weights 5.0986, stacking 4.5440, threshold 3.5548, top_k 1.6868 | 25096192 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
