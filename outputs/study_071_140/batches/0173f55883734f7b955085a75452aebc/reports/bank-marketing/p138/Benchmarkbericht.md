# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51139 | 0.88732 |
| 2 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51744 | 0.88787 |
| 2 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54384 | 0.89030 |
| 2 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61349 | 0.89074 |
| 2 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59636 | 0.89130 |
| 3 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50943 | 0.88411 |
| 4 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.89030 |
| 4 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.89030 |
| 4 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.89030 |
| 4 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.89030 |
| 4 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52417 | 0.88732 |
| 4 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55431 | 0.88931 |
| 4 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.89030 |
| 4 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.89030 |
| 4 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57858 | 0.89074 |
| 4 | bank-marketing | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62183 | 0.89218 |
| 4 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.58987 | 0.89273 |
| 4 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60670 | 0.89030 |
| 5 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |
| 6 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 7 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |
| 9 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |
| 9 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |
| 9 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |
| 9 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49142 | 0.88488 |
| 9 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.50659 | 0.88621 |
| 9 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |
| 9 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |
| 9 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54994 | 0.88909 |
| 9 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60813 | 0.88886 |
| 9 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53816 | 0.88787 |
| 9 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59024 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.04880 | -0.00232 |
| 2 | backward_elimination | 6 | paired | -0.04880 | -0.00232 |
| 2 | best_party | 6 | paired | -0.04880 | -0.00232 |
| 2 | cost_aware | 6 | paired | -0.04880 | -0.00232 |
| 2 | diversity_selection | 6 | paired | -0.04880 | -0.00232 |
| 2 | dynamic_selection | 6 | paired | -0.13377 | -0.00630 |
| 2 | equal_weights | 6 | paired | -0.12772 | -0.00575 |
| 2 | exhaustive_selection | 6 | paired | -0.04880 | -0.00232 |
| 2 | forward_selection | 6 | paired | -0.04880 | -0.00232 |
| 2 | learned_weights | 6 | paired | -0.10132 | -0.00332 |
| 2 | stacking | 6 | paired | -0.03167 | -0.00288 |
| 2 | threshold | 6 | paired | -0.04880 | -0.00232 |
| 2 | top_k | 6 | paired | -0.04880 | -0.00232 |
| 3 | – | 8 | paired | -0.13502 | -0.01028 |
| 4 | backward_elimination | 8 | paired | -0.03775 | -0.00409 |
| 4 | best_party | 8 | paired | -0.03775 | -0.00409 |
| 4 | cost_aware | 8 | paired | -0.03775 | -0.00409 |
| 4 | diversity_selection | 8 | paired | -0.03775 | -0.00409 |
| 4 | dynamic_selection | 8 | paired | -0.12028 | -0.00708 |
| 4 | equal_weights | 8 | paired | -0.09014 | -0.00509 |
| 4 | exhaustive_selection | 8 | paired | -0.03775 | -0.00409 |
| 4 | forward_selection | 8 | paired | -0.03775 | -0.00409 |
| 4 | learned_weights | 8 | paired | -0.06587 | -0.00365 |
| 4 | stacking | 8 | paired | -0.02262 | -0.00221 |
| 4 | threshold | 8 | paired | -0.05458 | -0.00166 |
| 4 | top_k | 8 | paired | -0.03775 | -0.00409 |
| 5 | – | 7 | paired | -0.03764 | +0.00011 |
| 9 | backward_elimination | 7 | paired | -0.03764 | +0.00011 |
| 9 | best_party | 7 | paired | -0.03764 | +0.00011 |
| 9 | cost_aware | 7 | paired | -0.03764 | +0.00011 |
| 9 | diversity_selection | 7 | paired | -0.03764 | +0.00011 |
| 9 | dynamic_selection | 7 | paired | -0.13647 | -0.00597 |
| 9 | equal_weights | 7 | paired | -0.12129 | -0.00464 |
| 9 | exhaustive_selection | 7 | paired | -0.03764 | +0.00011 |
| 9 | forward_selection | 7 | paired | -0.03764 | +0.00011 |
| 9 | learned_weights | 7 | paired | -0.07794 | -0.00177 |
| 9 | stacking | 7 | paired | -0.01975 | -0.00199 |
| 9 | threshold | 7 | paired | -0.08972 | -0.00299 |
| 9 | top_k | 7 | paired | -0.03764 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06437 | -0.00232 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04140 | -0.00210 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04140 | -0.00210 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04140 | -0.00210 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.13017 | -0.00645 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08171 | -0.00291 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04140 | -0.00210 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02468 | -0.00236 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04140 | -0.00210 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04140 | -0.00210 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04140 | -0.00210 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11305 | -0.00516 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07382 | -0.00417 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0044 | 0.0191 | – | – | – |
| 2 | – | – | 0.3034 | – | backward_elimination 0.0166, best_party 0.0148, cost_aware 0.0148, diversity_selection 0.0133, dynamic_selection 0.0456, equal_weights 0.0426, exhaustive_selection 0.0144, forward_selection 0.0133, learned_weights 0.0424, stacking 0.0420, threshold 0.0132, top_k 0.0132 | – | – |
| 3 | – | – | 0.0039 | 0.0208 | – | – | – |
| 4 | – | – | 0.2937 | – | backward_elimination 0.0164, best_party 0.0151, cost_aware 0.0146, diversity_selection 0.0144, dynamic_selection 0.0448, equal_weights 0.0429, exhaustive_selection 0.0147, forward_selection 0.0143, learned_weights 0.0438, stacking 0.0434, threshold 0.0285, top_k 0.0145 | – | – |
| 5 | – | – | 0.0043 | 0.0198 | – | – | – |
| 6 | – | – | 0.2806 | 0.0290 | – | – | – |
| 7 | – | – | 0.3253 | 0.0309 | – | – | – |
| 8 | – | – | 0.2806 | 0.0286 | – | – | – |
| 9 | – | – | 0.3095 | – | backward_elimination 0.0138, best_party 0.0139, cost_aware 0.0139, diversity_selection 0.0133, dynamic_selection 0.0431, equal_weights 0.0421, exhaustive_selection 0.0132, forward_selection 0.0145, learned_weights 0.0450, stacking 0.0432, threshold 0.0289, top_k 0.0134 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
