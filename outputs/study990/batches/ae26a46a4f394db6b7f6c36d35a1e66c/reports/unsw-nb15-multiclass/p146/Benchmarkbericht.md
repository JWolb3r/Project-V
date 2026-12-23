# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31270 | 0.66904 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50893 | 0.76112 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50966 | 0.76649 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50966 | 0.76649 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50893 | 0.76112 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.37144 | 0.70719 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38802 | 0.72815 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50893 | 0.76112 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50893 | 0.76112 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51013 | 0.76723 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48029 | 0.77484 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50893 | 0.76112 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50893 | 0.76112 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51226 | 0.75875 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51226 | 0.75875 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51226 | 0.75875 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49777 | 0.75759 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.37998 | 0.71997 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41668 | 0.74483 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51226 | 0.75875 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51226 | 0.75875 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51027 | 0.75874 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46903 | 0.76668 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49777 | 0.75759 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51226 | 0.75875 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48820 | 0.74945 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48820 | 0.74945 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48820 | 0.74945 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49137 | 0.75579 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.37960 | 0.72020 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41710 | 0.75086 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48820 | 0.74945 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48820 | 0.74945 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48097 | 0.75248 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46487 | 0.76543 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48820 | 0.74945 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48820 | 0.74945 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47977 | 0.74890 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31155 | 0.66961 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.20247 | -0.09302 |
| 2 | backward_elimination | 7 | paired | -0.01243 | -0.00014 |
| 2 | best_party | 7 | paired | -0.01170 | +0.00523 |
| 2 | cost_aware | 7 | paired | -0.01170 | +0.00523 |
| 2 | diversity_selection | 7 | paired | -0.01243 | -0.00014 |
| 2 | dynamic_selection | 7 | paired | -0.14991 | -0.05407 |
| 2 | equal_weights | 7 | paired | -0.13334 | -0.03311 |
| 2 | exhaustive_selection | 7 | paired | -0.01243 | -0.00014 |
| 2 | forward_selection | 7 | paired | -0.01243 | -0.00014 |
| 2 | learned_weights | 7 | paired | -0.01122 | +0.00597 |
| 2 | stacking | 7 | paired | -0.04106 | +0.01358 |
| 2 | threshold | 7 | paired | -0.01243 | -0.00014 |
| 2 | top_k | 7 | paired | -0.01243 | -0.00014 |
| 4 | backward_elimination | 3 | paired | -0.00827 | -0.00215 |
| 4 | best_party | 3 | paired | -0.00827 | -0.00215 |
| 4 | cost_aware | 3 | paired | -0.00827 | -0.00215 |
| 4 | diversity_selection | 3 | paired | -0.02275 | -0.00331 |
| 4 | dynamic_selection | 3 | paired | -0.14054 | -0.04093 |
| 4 | equal_weights | 3 | paired | -0.10384 | -0.01607 |
| 4 | exhaustive_selection | 3 | paired | -0.00827 | -0.00215 |
| 4 | forward_selection | 3 | paired | -0.00827 | -0.00215 |
| 4 | learned_weights | 3 | paired | -0.01025 | -0.00216 |
| 4 | stacking | 3 | paired | -0.05149 | +0.00578 |
| 4 | threshold | 3 | paired | -0.02275 | -0.00331 |
| 4 | top_k | 3 | paired | -0.00827 | -0.00215 |
| 5 | backward_elimination | 8 | paired | -0.02697 | -0.01262 |
| 5 | best_party | 8 | paired | -0.02697 | -0.01262 |
| 5 | cost_aware | 8 | paired | -0.02697 | -0.01262 |
| 5 | diversity_selection | 8 | paired | -0.02380 | -0.00627 |
| 5 | dynamic_selection | 8 | paired | -0.13557 | -0.04186 |
| 5 | equal_weights | 8 | paired | -0.09807 | -0.01120 |
| 5 | exhaustive_selection | 8 | paired | -0.02697 | -0.01262 |
| 5 | forward_selection | 8 | paired | -0.02697 | -0.01262 |
| 5 | learned_weights | 8 | paired | -0.03420 | -0.00959 |
| 5 | stacking | 8 | paired | -0.05030 | +0.00336 |
| 5 | threshold | 8 | paired | -0.02697 | -0.01262 |
| 5 | top_k | 8 | paired | -0.02697 | -0.01262 |
| 6 | – | 7 | paired | -0.04158 | -0.01236 |
| 9 | – | 3 | paired | -0.20897 | -0.09129 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01589 | -0.00497 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01589 | -0.00497 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01565 | -0.00318 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02072 | -0.00536 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01966 | -0.00324 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01589 | -0.00497 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14201 | -0.04562 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04762 | +0.00758 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01565 | -0.00318 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01589 | -0.00497 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15101 | -0.06556 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11175 | -0.02013 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.00193 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1724 | 3.7741 | – | 3866624 | – |
| 2 | – | – | 65.9148 | – | backward_elimination 9.6018, best_party 4.2486, cost_aware 4.9233, diversity_selection 7.7550, dynamic_selection 19.4745, equal_weights 20.7879, exhaustive_selection 8.8170, forward_selection 10.9400, learned_weights 19.1785, stacking 18.8390, threshold 8.4028, top_k 8.4263 | 27320320 | – |
| 3 | – | – | 42.1112 | 6.1539 | – | – | – |
| 4 | – | – | 64.6309 | – | backward_elimination 3.9924, best_party 3.8580, cost_aware 4.8561, diversity_selection 8.9759, dynamic_selection 20.7795, equal_weights 19.8029, exhaustive_selection 4.8444, forward_selection 3.8503, learned_weights 19.3602, stacking 18.7455, threshold 8.2023, top_k 5.9819 | 25694208 | – |
| 5 | – | – | 63.3767 | – | backward_elimination 2.6036, best_party 3.4296, cost_aware 2.8999, diversity_selection 9.1027, dynamic_selection 21.8696, equal_weights 19.4268, exhaustive_selection 3.3526, forward_selection 4.9066, learned_weights 16.9898, stacking 20.7639, threshold 3.6626, top_k 3.3713 | 25489408 | – |
| 6 | – | – | 0.2177 | 4.8646 | – | 4579328 | – |
| 7 | – | – | 40.5399 | 5.2392 | – | – | – |
| 8 | – | – | 44.7557 | 6.1950 | – | – | – |
| 9 | – | – | 0.1707 | 3.8006 | – | 4272128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
