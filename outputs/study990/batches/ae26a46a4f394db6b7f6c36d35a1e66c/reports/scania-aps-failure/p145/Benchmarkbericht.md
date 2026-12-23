# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86321 | 0.98906 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89854 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89573 | 0.99162 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89573 | 0.99162 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89854 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89158 | 0.99150 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89698 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89854 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89854 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90408 | 0.99225 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91198 | 0.99269 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89698 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89854 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90500 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90458 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90069 | 0.99200 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90069 | 0.99200 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88378 | 0.99100 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90345 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90069 | 0.99200 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90069 | 0.99200 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90591 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91285 | 0.99275 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90345 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89914 | 0.99187 |
| 5 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86966 | 0.98975 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90535 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89542 | 0.99138 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89542 | 0.99138 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89219 | 0.99162 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90421 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90535 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90443 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90709 | 0.99244 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90421 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89573 | 0.99162 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.05294 | -0.00406 |
| 3 | backward_elimination | 8 | paired | -0.01126 | -0.00075 |
| 3 | best_party | 8 | paired | -0.01407 | -0.00100 |
| 3 | cost_aware | 8 | paired | -0.01407 | -0.00100 |
| 3 | diversity_selection | 8 | paired | -0.01126 | -0.00075 |
| 3 | dynamic_selection | 8 | paired | -0.01821 | -0.00112 |
| 3 | equal_weights | 8 | paired | -0.01282 | -0.00087 |
| 3 | exhaustive_selection | 8 | paired | -0.01126 | -0.00075 |
| 3 | forward_selection | 8 | paired | -0.01126 | -0.00075 |
| 3 | learned_weights | 8 | paired | -0.00571 | -0.00038 |
| 3 | stacking | 8 | paired | +0.00218 | +0.00006 |
| 3 | threshold | 8 | paired | -0.01282 | -0.00087 |
| 3 | top_k | 8 | paired | -0.01126 | -0.00075 |
| 4 | backward_elimination | 6 | paired | -0.01116 | -0.00081 |
| 4 | best_party | 6 | paired | -0.01157 | -0.00094 |
| 4 | cost_aware | 6 | paired | -0.01546 | -0.00113 |
| 4 | diversity_selection | 6 | paired | -0.01546 | -0.00113 |
| 4 | dynamic_selection | 6 | paired | -0.03237 | -0.00213 |
| 4 | equal_weights | 6 | paired | -0.01270 | -0.00094 |
| 4 | exhaustive_selection | 6 | paired | -0.01546 | -0.00113 |
| 4 | forward_selection | 6 | paired | -0.01546 | -0.00113 |
| 4 | learned_weights | 6 | paired | -0.01025 | -0.00075 |
| 4 | stacking | 6 | paired | -0.00330 | -0.00038 |
| 4 | threshold | 6 | paired | -0.01270 | -0.00094 |
| 4 | top_k | 6 | paired | -0.01701 | -0.00125 |
| 5 | – | 1 | paired | -0.04818 | -0.00338 |
| 7 | backward_elimination | 1 | paired | -0.01249 | -0.00075 |
| 7 | best_party | 1 | paired | -0.02241 | -0.00175 |
| 7 | cost_aware | 1 | paired | -0.02241 | -0.00175 |
| 7 | diversity_selection | 1 | paired | -0.01588 | -0.00100 |
| 7 | dynamic_selection | 1 | paired | -0.02565 | -0.00150 |
| 7 | equal_weights | 1 | paired | -0.01363 | -0.00075 |
| 7 | exhaustive_selection | 1 | paired | -0.01249 | -0.00075 |
| 7 | forward_selection | 1 | paired | -0.01588 | -0.00100 |
| 7 | learned_weights | 1 | paired | -0.01340 | -0.00081 |
| 7 | stacking | 1 | paired | -0.01074 | -0.00069 |
| 7 | threshold | 1 | paired | -0.01363 | -0.00075 |
| 7 | top_k | 1 | paired | -0.01588 | -0.00100 |
| 9 | – | 8 | paired | -0.01407 | -0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01305 | -0.00085 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02541 | -0.00158 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01305 | -0.00085 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01602 | -0.00123 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01731 | -0.00129 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00088 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01420 | -0.00096 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01163 | -0.00077 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00979 | -0.00065 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00395 | -0.00033 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01420 | -0.00096 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01472 | -0.00100 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03839 | -0.00281 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.5971 | 0.1957 | – | – | – |
| 2 | – | – | 0.0448 | 0.1200 | – | 3846144 | – |
| 3 | – | – | 6.9537 | – | backward_elimination 0.2635, best_party 0.0598, cost_aware 0.1854, diversity_selection 0.1083, dynamic_selection 0.3186, equal_weights 0.2719, exhaustive_selection 0.1424, forward_selection 0.1426, learned_weights 0.3445, stacking 0.3518, threshold 0.2920, top_k 0.1201 | 19755008 | – |
| 4 | – | – | 7.2864 | – | backward_elimination 0.2091, best_party 0.0584, cost_aware 0.1114, diversity_selection 0.1181, dynamic_selection 0.2875, equal_weights 0.2843, exhaustive_selection 0.1086, forward_selection 0.1067, learned_weights 0.3863, stacking 0.3349, threshold 0.2575, top_k 0.1714 | 23781376 | – |
| 5 | – | – | 0.0404 | 0.1933 | – | 3772416 | – |
| 6 | – | – | 8.3324 | 0.3670 | – | – | – |
| 7 | – | – | 6.2764 | – | backward_elimination 0.1997, best_party 0.0826, cost_aware 0.0705, diversity_selection 0.2867, dynamic_selection 0.4539, equal_weights 0.2846, exhaustive_selection 0.1628, forward_selection 0.2179, learned_weights 0.3971, stacking 0.2988, threshold 0.3187, top_k 0.2850 | 21860352 | – |
| 8 | – | – | 7.5034 | 0.2440 | – | – | – |
| 9 | – | – | 0.0426 | 0.1585 | – | 2408448 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
