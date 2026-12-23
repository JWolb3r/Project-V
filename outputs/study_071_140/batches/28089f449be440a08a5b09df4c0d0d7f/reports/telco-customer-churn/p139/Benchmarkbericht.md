# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66484 | 0.78424 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69176 | 0.79063 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70730 | 0.79134 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70741 | 0.79276 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71121 | 0.79347 |
| 5 | telco-customer-churn | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68082 | 0.78708 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70490 | 0.79418 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72022 | 0.79844 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70490 | 0.79418 |
| 6 | telco-customer-churn | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73025 | 0.80128 |
| 7 | telco-customer-churn | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71051 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67482 | 0.79205 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69165 | 0.79205 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71724 | 0.79418 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71488 | 0.79915 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71004 | 0.79418 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72417 | 0.79560 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.00785 | +0.00639 |
| 3 | – | 4 | paired | -0.02191 | -0.01845 |
| 5 | backward_elimination | 9 | paired | +0.00797 | +0.00142 |
| 5 | best_party | 9 | paired | +0.00797 | +0.00142 |
| 5 | cost_aware | 9 | paired | +0.00797 | +0.00142 |
| 5 | diversity_selection | 9 | paired | +0.00797 | +0.00142 |
| 5 | dynamic_selection | 9 | paired | -0.03770 | -0.00213 |
| 5 | equal_weights | 9 | paired | -0.01078 | +0.00426 |
| 5 | exhaustive_selection | 9 | paired | +0.00797 | +0.00142 |
| 5 | forward_selection | 9 | paired | +0.00797 | +0.00142 |
| 5 | learned_weights | 9 | paired | +0.00476 | +0.00497 |
| 5 | stacking | 9 | paired | +0.00487 | +0.00639 |
| 5 | threshold | 9 | paired | +0.00867 | +0.00710 |
| 5 | top_k | 9 | paired | +0.00797 | +0.00142 |
| 6 | backward_elimination | 2 | paired | +0.00785 | +0.00639 |
| 6 | best_party | 2 | paired | +0.00785 | +0.00639 |
| 6 | cost_aware | 2 | paired | +0.00785 | +0.00639 |
| 6 | diversity_selection | 2 | paired | +0.00785 | +0.00639 |
| 6 | dynamic_selection | 2 | paired | -0.04159 | -0.00781 |
| 6 | equal_weights | 2 | paired | -0.01750 | -0.00071 |
| 6 | exhaustive_selection | 2 | paired | +0.00785 | +0.00639 |
| 6 | forward_selection | 2 | paired | +0.00785 | +0.00639 |
| 6 | learned_weights | 2 | paired | -0.00218 | +0.00355 |
| 6 | stacking | 2 | paired | -0.00636 | +0.00355 |
| 6 | threshold | 2 | paired | -0.01750 | -0.00071 |
| 6 | top_k | 2 | paired | +0.00785 | +0.00639 |
| 7 | – | 9 | paired | +0.00797 | +0.00142 |
| 8 | backward_elimination | 4 | paired | -0.02191 | -0.01845 |
| 8 | best_party | 4 | paired | -0.02191 | -0.01845 |
| 8 | cost_aware | 4 | paired | -0.02191 | -0.01845 |
| 8 | diversity_selection | 4 | paired | -0.02191 | -0.01845 |
| 8 | dynamic_selection | 4 | paired | -0.07126 | -0.02200 |
| 8 | equal_weights | 4 | paired | -0.05443 | -0.02200 |
| 8 | exhaustive_selection | 4 | paired | -0.02191 | -0.01845 |
| 8 | forward_selection | 4 | paired | -0.02191 | -0.01845 |
| 8 | learned_weights | 4 | paired | -0.02884 | -0.01987 |
| 8 | stacking | 4 | paired | -0.03120 | -0.01490 |
| 8 | threshold | 4 | paired | -0.03604 | -0.01987 |
| 8 | top_k | 4 | paired | -0.02191 | -0.01845 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00876 | -0.00379 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05018 | -0.01065 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01090 | -0.00166 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00203 | -0.00355 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01496 | -0.00449 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02757 | -0.00615 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0036 | 0.0092 | – | – | – |
| 2 | – | – | 0.0884 | 0.0124 | – | – | – |
| 3 | – | – | 0.0037 | 0.0095 | – | – | – |
| 4 | – | – | 0.0886 | 0.0134 | – | – | – |
| 5 | – | – | 0.0988 | – | backward_elimination 0.0079, best_party 0.0071, cost_aware 0.0068, diversity_selection 0.0072, dynamic_selection 0.0216, equal_weights 0.0203, exhaustive_selection 0.0071, forward_selection 0.0067, learned_weights 0.0219, stacking 0.0206, threshold 0.0135, top_k 0.0073 | – | – |
| 6 | – | – | 0.1012 | – | backward_elimination 0.0071, best_party 0.0073, cost_aware 0.0068, diversity_selection 0.0067, dynamic_selection 0.0206, equal_weights 0.0199, exhaustive_selection 0.0069, forward_selection 0.0069, learned_weights 0.0205, stacking 0.0212, threshold 0.0212, top_k 0.0070 | – | – |
| 7 | – | – | 0.0035 | 0.0084 | – | – | – |
| 8 | – | – | 0.1063 | – | backward_elimination 0.0077, best_party 0.0077, cost_aware 0.0078, diversity_selection 0.0074, dynamic_selection 0.0231, equal_weights 0.0222, exhaustive_selection 0.0077, forward_selection 0.0073, learned_weights 0.0232, stacking 0.0229, threshold 0.0154, top_k 0.0094 | – | – |
| 9 | – | – | 0.0911 | 0.0113 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
