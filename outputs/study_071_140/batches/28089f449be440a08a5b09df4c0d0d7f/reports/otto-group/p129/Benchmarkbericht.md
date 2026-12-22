# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71277 | 0.78305 |
| 2 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69634 | 0.76705 |
| 2 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69634 | 0.76705 |
| 2 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71277 | 0.78305 |
| 2 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70946 | 0.78127 |
| 2 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71277 | 0.78305 |
| 2 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71277 | 0.78305 |
| 2 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71277 | 0.78305 |
| 2 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70330 | 0.77271 |
| 2 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74738 | 0.79759 |
| 2 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69634 | 0.76705 |
| 2 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71277 | 0.78305 |
| 3 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69810 | 0.76834 |
| 4 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71308 | 0.78200 |
| 4 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69038 | 0.76099 |
| 4 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69038 | 0.76099 |
| 4 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71308 | 0.78200 |
| 4 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69647 | 0.77440 |
| 4 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71308 | 0.78200 |
| 4 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71308 | 0.78200 |
| 4 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71308 | 0.78200 |
| 4 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69506 | 0.76511 |
| 4 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74630 | 0.79129 |
| 4 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69038 | 0.76099 |
| 4 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71308 | 0.78200 |
| 5 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 6 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69038 | 0.76099 |
| 7 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69634 | 0.76705 |
| 8 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 9 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71063 | 0.77925 |
| 9 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69810 | 0.76834 |
| 9 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69810 | 0.76834 |
| 9 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71063 | 0.77925 |
| 9 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71131 | 0.78184 |
| 9 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71063 | 0.77925 |
| 9 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71063 | 0.77925 |
| 9 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71063 | 0.77925 |
| 9 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70142 | 0.77165 |
| 9 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74841 | 0.79598 |
| 9 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69810 | 0.76834 |
| 9 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71063 | 0.77925 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.03505 | -0.01721 |
| 2 | best_party | 8 | paired | -0.05148 | -0.03321 |
| 2 | cost_aware | 8 | paired | -0.05148 | -0.03321 |
| 2 | diversity_selection | 8 | paired | -0.03505 | -0.01721 |
| 2 | dynamic_selection | 8 | paired | -0.03837 | -0.01899 |
| 2 | equal_weights | 8 | paired | -0.03505 | -0.01721 |
| 2 | exhaustive_selection | 8 | paired | -0.03505 | -0.01721 |
| 2 | forward_selection | 8 | paired | -0.03505 | -0.01721 |
| 2 | learned_weights | 8 | paired | -0.04452 | -0.02755 |
| 2 | stacking | 8 | paired | -0.00044 | -0.00267 |
| 2 | threshold | 8 | paired | -0.05148 | -0.03321 |
| 2 | top_k | 8 | paired | -0.03505 | -0.01721 |
| 3 | – | 5 | paired | -0.04835 | -0.03070 |
| 4 | backward_elimination | 1 | paired | -0.03291 | -0.01592 |
| 4 | best_party | 1 | paired | -0.05561 | -0.03693 |
| 4 | cost_aware | 1 | paired | -0.05561 | -0.03693 |
| 4 | diversity_selection | 1 | paired | -0.03291 | -0.01592 |
| 4 | dynamic_selection | 1 | paired | -0.04952 | -0.02351 |
| 4 | equal_weights | 1 | paired | -0.03291 | -0.01592 |
| 4 | exhaustive_selection | 1 | paired | -0.03291 | -0.01592 |
| 4 | forward_selection | 1 | paired | -0.03291 | -0.01592 |
| 4 | learned_weights | 1 | paired | -0.05093 | -0.03281 |
| 4 | stacking | 1 | paired | +0.00031 | -0.00663 |
| 4 | threshold | 1 | paired | -0.05561 | -0.03693 |
| 4 | top_k | 1 | paired | -0.03291 | -0.01592 |
| 6 | – | 1 | paired | -0.05561 | -0.03693 |
| 7 | – | 8 | paired | -0.05148 | -0.03321 |
| 9 | backward_elimination | 5 | paired | -0.03583 | -0.01980 |
| 9 | best_party | 5 | paired | -0.04835 | -0.03070 |
| 9 | cost_aware | 5 | paired | -0.04835 | -0.03070 |
| 9 | diversity_selection | 5 | paired | -0.03583 | -0.01980 |
| 9 | dynamic_selection | 5 | paired | -0.03515 | -0.01721 |
| 9 | equal_weights | 5 | paired | -0.03583 | -0.01980 |
| 9 | exhaustive_selection | 5 | paired | -0.03583 | -0.01980 |
| 9 | forward_selection | 5 | paired | -0.03583 | -0.01980 |
| 9 | learned_weights | 5 | paired | -0.04504 | -0.02739 |
| 9 | stacking | 5 | paired | +0.00196 | -0.00307 |
| 9 | threshold | 5 | paired | -0.04835 | -0.03070 |
| 9 | top_k | 5 | paired | -0.03583 | -0.01980 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00061 | -0.00412 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04101 | -0.01990 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05181 | -0.03361 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04683 | -0.02925 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03460 | -0.01764 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.6726 | 0.1291 | – | – | – |
| 2 | – | – | 5.0512 | – | backward_elimination 0.2080, best_party 0.1042, cost_aware 0.1055, diversity_selection 0.2052, dynamic_selection 0.2142, equal_weights 0.2317, exhaustive_selection 0.2130, forward_selection 0.2070, learned_weights 0.2014, stacking 0.2110, threshold 0.1069, top_k 0.1936 | – | – |
| 3 | – | – | 0.0274 | 0.2523 | – | – | – |
| 4 | – | – | 4.9449 | – | backward_elimination 0.1921, best_party 0.0969, cost_aware 0.0971, diversity_selection 0.1935, dynamic_selection 0.1985, equal_weights 0.1940, exhaustive_selection 0.1934, forward_selection 0.2276, learned_weights 0.2045, stacking 0.2004, threshold 0.0998, top_k 0.1992 | – | – |
| 5 | – | – | 5.3208 | 0.1489 | – | – | – |
| 6 | – | – | 0.0186 | 0.1100 | – | – | – |
| 7 | – | – | 0.0180 | 0.1195 | – | – | – |
| 8 | – | – | 5.1570 | 0.1409 | – | – | – |
| 9 | – | – | 5.9779 | – | backward_elimination 0.1987, best_party 0.1079, cost_aware 0.1068, diversity_selection 0.2072, dynamic_selection 0.2147, equal_weights 0.2112, exhaustive_selection 0.2138, forward_selection 0.2107, learned_weights 0.2128, stacking 0.2044, threshold 0.1009, top_k 0.1961 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
