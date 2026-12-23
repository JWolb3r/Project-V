# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 2 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57569 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60736 | 0.89041 |
| 3 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 3 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59198 | 0.89097 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 6 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 6 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59727 | 0.89307 |
| 6 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62387 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 6 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62187 | 0.89340 |
| 7 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 8 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 9 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 9 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59190 | 0.89296 |
| 9 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61354 | 0.89163 |
| 9 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |
| 9 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60789 | 0.89130 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02257 | -0.00100 |
| 2 | – | 5 | paired | -0.03590 | +0.00011 |
| 3 | backward_elimination | 5 | paired | -0.03590 | +0.00011 |
| 3 | best_party | 5 | paired | -0.03590 | +0.00011 |
| 3 | cost_aware | 5 | paired | -0.03590 | +0.00011 |
| 3 | diversity_selection | 5 | paired | -0.03590 | +0.00011 |
| 3 | dynamic_selection | 5 | paired | -0.15895 | -0.00785 |
| 3 | equal_weights | 5 | paired | -0.15895 | -0.00785 |
| 3 | exhaustive_selection | 5 | paired | -0.03590 | +0.00011 |
| 3 | forward_selection | 5 | paired | -0.03590 | +0.00011 |
| 3 | learned_weights | 5 | paired | -0.05219 | +0.00011 |
| 3 | stacking | 5 | paired | -0.02052 | -0.00044 |
| 3 | threshold | 5 | paired | -0.03590 | +0.00011 |
| 3 | top_k | 5 | paired | -0.03590 | +0.00011 |
| 6 | backward_elimination | 7 | paired | -0.02257 | -0.00100 |
| 6 | best_party | 7 | paired | -0.02257 | -0.00100 |
| 6 | cost_aware | 7 | paired | -0.02257 | -0.00100 |
| 6 | diversity_selection | 7 | paired | -0.02257 | -0.00100 |
| 6 | dynamic_selection | 7 | paired | -0.17551 | -0.01139 |
| 6 | equal_weights | 7 | paired | -0.17551 | -0.01139 |
| 6 | exhaustive_selection | 7 | paired | -0.02257 | -0.00100 |
| 6 | forward_selection | 7 | paired | -0.02257 | -0.00100 |
| 6 | learned_weights | 7 | paired | -0.04718 | -0.00133 |
| 6 | stacking | 7 | paired | -0.02058 | -0.00100 |
| 6 | threshold | 7 | paired | -0.02257 | -0.00100 |
| 6 | top_k | 7 | paired | -0.02257 | -0.00100 |
| 8 | – | 4 | paired | -0.03727 | -0.00232 |
| 9 | backward_elimination | 4 | paired | -0.03727 | -0.00232 |
| 9 | best_party | 4 | paired | -0.03727 | -0.00232 |
| 9 | cost_aware | 4 | paired | -0.03727 | -0.00232 |
| 9 | diversity_selection | 4 | paired | -0.03727 | -0.00232 |
| 9 | dynamic_selection | 4 | paired | -0.17623 | -0.01062 |
| 9 | equal_weights | 4 | paired | -0.17623 | -0.01062 |
| 9 | exhaustive_selection | 4 | paired | -0.03727 | -0.00232 |
| 9 | forward_selection | 4 | paired | -0.03727 | -0.00232 |
| 9 | learned_weights | 4 | paired | -0.05326 | -0.00066 |
| 9 | stacking | 4 | paired | -0.03162 | -0.00199 |
| 9 | threshold | 4 | paired | -0.03727 | -0.00232 |
| 9 | top_k | 4 | paired | -0.03727 | -0.00232 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.17023 | -0.00995 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.17023 | -0.00995 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05088 | -0.00063 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02424 | -0.00114 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03191 | -0.00107 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0189 | 0.0454 | – | 118784 | – |
| 2 | – | – | 0.0155 | 0.0379 | – | 65536 | – |
| 3 | – | – | 0.8316 | – | backward_elimination 0.0381, best_party 0.0304, cost_aware 0.0454, diversity_selection 0.0403, dynamic_selection 0.2758, equal_weights 0.2323, exhaustive_selection 0.0576, forward_selection 0.0509, learned_weights 0.2424, stacking 0.2540, threshold 0.0495, top_k 0.0493 | 5337088 | – |
| 4 | – | – | 0.4479 | 0.0661 | – | – | – |
| 5 | – | – | 1.2373 | 0.0551 | – | – | – |
| 6 | – | – | 0.9445 | – | backward_elimination 0.0498, best_party 0.0473, cost_aware 0.0597, diversity_selection 0.0461, dynamic_selection 0.2222, equal_weights 0.2281, exhaustive_selection 0.0451, forward_selection 0.0537, learned_weights 0.1962, stacking 0.1885, threshold 0.0420, top_k 0.0333 | 217088 | – |
| 7 | – | – | 0.4289 | 0.0529 | – | – | – |
| 8 | – | – | 0.0210 | 0.0534 | – | 32768 | – |
| 9 | – | – | 0.7768 | – | backward_elimination 0.1050, best_party 0.0528, cost_aware 0.0429, diversity_selection 0.0395, dynamic_selection 0.2930, equal_weights 0.2926, exhaustive_selection 0.0453, forward_selection 0.0509, learned_weights 0.2150, stacking 0.1790, threshold 0.0339, top_k 0.0338 | 5902336 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
