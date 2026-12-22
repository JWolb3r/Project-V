# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 1 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 1 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 1 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 1 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49950 | 0.88555 |
| 1 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56369 | 0.89063 |
| 1 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 1 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 1 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61639 | 0.89351 |
| 1 | bank-marketing | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62791 | 0.89273 |
| 1 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61032 | 0.89461 |
| 1 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 2 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47370 | 0.88334 |
| 3 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48691 | 0.88466 |
| 3 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60069 | 0.89307 |
| 3 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62759 | 0.89174 |
| 3 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 3 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61656 | 0.89240 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62057 | 0.89119 |
| 7 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 7 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 7 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 7 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 7 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47374 | 0.88345 |
| 7 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48873 | 0.88477 |
| 7 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 7 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 7 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57636 | 0.89041 |
| 7 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63393 | 0.89052 |
| 7 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 7 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61335 | 0.89063 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.02387 | -0.00321 |
| 1 | best_party | 8 | paired | -0.02387 | -0.00321 |
| 1 | cost_aware | 8 | paired | -0.02387 | -0.00321 |
| 1 | diversity_selection | 8 | paired | -0.02387 | -0.00321 |
| 1 | dynamic_selection | 8 | paired | -0.14494 | -0.00885 |
| 1 | equal_weights | 8 | paired | -0.08075 | -0.00376 |
| 1 | exhaustive_selection | 8 | paired | -0.02387 | -0.00321 |
| 1 | forward_selection | 8 | paired | -0.02387 | -0.00321 |
| 1 | learned_weights | 8 | paired | -0.02806 | -0.00088 |
| 1 | stacking | 8 | paired | -0.01654 | -0.00166 |
| 1 | threshold | 8 | paired | -0.03412 | +0.00022 |
| 1 | top_k | 8 | paired | -0.02387 | -0.00321 |
| 2 | – | 4 | paired | -0.02860 | -0.00122 |
| 3 | backward_elimination | 4 | paired | -0.02860 | -0.00122 |
| 3 | best_party | 4 | paired | -0.02860 | -0.00122 |
| 3 | cost_aware | 4 | paired | -0.02860 | -0.00122 |
| 3 | diversity_selection | 4 | paired | -0.02860 | -0.00122 |
| 3 | dynamic_selection | 4 | paired | -0.17146 | -0.01028 |
| 3 | equal_weights | 4 | paired | -0.15825 | -0.00896 |
| 3 | exhaustive_selection | 4 | paired | -0.02860 | -0.00122 |
| 3 | forward_selection | 4 | paired | -0.02860 | -0.00122 |
| 3 | learned_weights | 4 | paired | -0.04447 | -0.00055 |
| 3 | stacking | 4 | paired | -0.01757 | -0.00188 |
| 3 | threshold | 4 | paired | -0.02860 | -0.00122 |
| 3 | top_k | 4 | paired | -0.02860 | -0.00122 |
| 6 | – | 8 | paired | -0.02387 | -0.00321 |
| 7 | backward_elimination | 5 | paired | -0.01453 | -0.00022 |
| 7 | best_party | 5 | paired | -0.01453 | -0.00022 |
| 7 | cost_aware | 5 | paired | -0.01453 | -0.00022 |
| 7 | diversity_selection | 5 | paired | -0.01453 | -0.00022 |
| 7 | dynamic_selection | 5 | paired | -0.15414 | -0.00741 |
| 7 | equal_weights | 5 | paired | -0.13915 | -0.00608 |
| 7 | exhaustive_selection | 5 | paired | -0.01453 | -0.00022 |
| 7 | forward_selection | 5 | paired | -0.01453 | -0.00022 |
| 7 | learned_weights | 5 | paired | -0.05152 | -0.00044 |
| 7 | stacking | 5 | paired | +0.00605 | -0.00033 |
| 7 | threshold | 5 | paired | -0.01453 | -0.00022 |
| 7 | top_k | 5 | paired | -0.01453 | -0.00022 |
| 9 | – | 5 | paired | -0.01453 | -0.00022 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.15685 | -0.00885 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.12605 | -0.00627 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00935 | -0.00129 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04135 | -0.00063 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02234 | -0.00155 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02575 | -0.00041 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3000 | – | backward_elimination 0.0217, best_party 0.0189, cost_aware 0.0194, diversity_selection 0.0191, dynamic_selection 0.0533, equal_weights 0.0532, exhaustive_selection 0.0197, forward_selection 0.0191, learned_weights 0.0521, stacking 0.0525, threshold 0.0364, top_k 0.0190 | – | – |
| 2 | – | – | 0.0047 | 0.0253 | – | – | – |
| 3 | – | – | 0.3095 | – | backward_elimination 0.0214, best_party 0.0199, cost_aware 0.0202, diversity_selection 0.0210, dynamic_selection 0.0575, equal_weights 0.0595, exhaustive_selection 0.0231, forward_selection 0.0206, learned_weights 0.0554, stacking 0.0552, threshold 0.0191, top_k 0.0191 | – | – |
| 4 | – | – | 0.2843 | 0.0291 | – | – | – |
| 5 | – | – | 0.3015 | 0.0284 | – | – | – |
| 6 | – | – | 0.0046 | 0.0245 | – | – | – |
| 7 | – | – | 0.3236 | – | backward_elimination 0.0210, best_party 0.0207, cost_aware 0.0206, diversity_selection 0.0207, dynamic_selection 0.0554, equal_weights 0.0547, exhaustive_selection 0.0206, forward_selection 0.0206, learned_weights 0.0544, stacking 0.0550, threshold 0.0215, top_k 0.0245 | – | – |
| 8 | – | – | 0.2835 | 0.0298 | – | – | – |
| 9 | – | – | 0.0052 | 0.0275 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
