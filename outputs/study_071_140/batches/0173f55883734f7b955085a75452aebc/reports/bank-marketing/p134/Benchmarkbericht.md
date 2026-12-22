# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 1 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 1 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 1 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 1 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48499 | 0.88433 |
| 1 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49683 | 0.88533 |
| 1 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 1 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 1 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61632 | 0.89262 |
| 1 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62573 | 0.89141 |
| 1 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 1 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62492 | 0.89229 |
| 2 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 3 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 4 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47466 | 0.88345 |
| 5 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47370 | 0.88334 |
| 5 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.58840 | 0.89196 |
| 5 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61165 | 0.89008 |
| 5 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61715 | 0.89329 |
| 6 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 6 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 6 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 6 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 6 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48878 | 0.88488 |
| 6 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50300 | 0.88577 |
| 6 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 6 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 6 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59965 | 0.89218 |
| 6 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61978 | 0.89174 |
| 6 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 6 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62514 | 0.89285 |
| 7 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50730 | 0.88322 |
| 8 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50116 | 0.88090 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01953 | -0.00210 |
| 1 | best_party | 9 | paired | -0.01953 | -0.00210 |
| 1 | cost_aware | 9 | paired | -0.01953 | -0.00210 |
| 1 | diversity_selection | 9 | paired | -0.01953 | -0.00210 |
| 1 | dynamic_selection | 9 | paired | -0.15946 | -0.01006 |
| 1 | equal_weights | 9 | paired | -0.14762 | -0.00907 |
| 1 | exhaustive_selection | 9 | paired | -0.01953 | -0.00210 |
| 1 | forward_selection | 9 | paired | -0.01953 | -0.00210 |
| 1 | learned_weights | 9 | paired | -0.02813 | -0.00177 |
| 1 | stacking | 9 | paired | -0.01872 | -0.00299 |
| 1 | threshold | 9 | paired | -0.01953 | -0.00210 |
| 1 | top_k | 9 | paired | -0.01953 | -0.00210 |
| 2 | – | 4 | paired | -0.01073 | +0.00243 |
| 5 | backward_elimination | 4 | paired | -0.01073 | +0.00243 |
| 5 | best_party | 4 | paired | -0.01073 | +0.00243 |
| 5 | cost_aware | 4 | paired | -0.01073 | +0.00243 |
| 5 | diversity_selection | 4 | paired | -0.01073 | +0.00243 |
| 5 | dynamic_selection | 4 | paired | -0.15322 | -0.00741 |
| 5 | equal_weights | 4 | paired | -0.15418 | -0.00752 |
| 5 | exhaustive_selection | 4 | paired | -0.01073 | +0.00243 |
| 5 | forward_selection | 4 | paired | -0.01073 | +0.00243 |
| 5 | learned_weights | 4 | paired | -0.03948 | +0.00111 |
| 5 | stacking | 4 | paired | -0.01623 | -0.00077 |
| 5 | threshold | 4 | paired | -0.01073 | +0.00243 |
| 5 | top_k | 4 | paired | -0.01073 | +0.00243 |
| 6 | backward_elimination | 3 | paired | -0.02002 | -0.00077 |
| 6 | best_party | 3 | paired | -0.02002 | -0.00077 |
| 6 | cost_aware | 3 | paired | -0.02002 | -0.00077 |
| 6 | diversity_selection | 3 | paired | -0.02002 | -0.00077 |
| 6 | dynamic_selection | 3 | paired | -0.15638 | -0.00874 |
| 6 | equal_weights | 3 | paired | -0.14216 | -0.00785 |
| 6 | exhaustive_selection | 3 | paired | -0.02002 | -0.00077 |
| 6 | forward_selection | 3 | paired | -0.02002 | -0.00077 |
| 6 | learned_weights | 3 | paired | -0.04551 | -0.00144 |
| 6 | stacking | 3 | paired | -0.02538 | -0.00188 |
| 6 | threshold | 3 | paired | -0.02002 | -0.00077 |
| 6 | top_k | 3 | paired | -0.02002 | -0.00077 |
| 7 | – | 3 | paired | -0.13786 | -0.01039 |
| 8 | – | 9 | paired | -0.14329 | -0.01349 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15635 | -0.00874 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02011 | -0.00188 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09730 | -0.00715 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03771 | -0.00070 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14798 | -0.00815 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01676 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2988 | – | backward_elimination 0.0192, best_party 0.0172, cost_aware 0.0167, diversity_selection 0.0169, dynamic_selection 0.0450, equal_weights 0.0433, exhaustive_selection 0.0164, forward_selection 0.0162, learned_weights 0.0428, stacking 0.0430, threshold 0.0166, top_k 0.0157 | – | – |
| 2 | – | – | 0.0040 | 0.0202 | – | – | – |
| 3 | – | – | 0.2832 | 0.0293 | – | – | – |
| 4 | – | – | 0.3219 | 0.0317 | – | – | – |
| 5 | – | – | 0.3147 | – | backward_elimination 0.0159, best_party 0.0151, cost_aware 0.0150, diversity_selection 0.0155, dynamic_selection 0.0434, equal_weights 0.0429, exhaustive_selection 0.0151, forward_selection 0.0155, learned_weights 0.0437, stacking 0.0425, threshold 0.0149, top_k 0.0163 | – | – |
| 6 | – | – | 0.2961 | – | backward_elimination 0.0178, best_party 0.0159, cost_aware 0.0165, diversity_selection 0.0171, dynamic_selection 0.0433, equal_weights 0.0429, exhaustive_selection 0.0157, forward_selection 0.0157, learned_weights 0.0445, stacking 0.0445, threshold 0.0167, top_k 0.0163 | – | – |
| 7 | – | – | 0.0041 | 0.0180 | – | – | – |
| 8 | – | – | 0.0040 | 0.0177 | – | – | – |
| 9 | – | – | 0.2746 | 0.0294 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
