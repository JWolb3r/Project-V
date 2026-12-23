# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89696 | 0.99162 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89965 | 0.99169 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89965 | 0.99169 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89965 | 0.99169 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89965 | 0.99169 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89980 | 0.99200 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91235 | 0.99275 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89965 | 0.99169 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89965 | 0.99169 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91147 | 0.99269 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90916 | 0.99256 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91235 | 0.99275 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89965 | 0.99169 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90591 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89909 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89909 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90591 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89856 | 0.99194 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90591 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90591 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90591 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90465 | 0.99225 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90563 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90591 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90591 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91883 | 0.99306 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91883 | 0.99306 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91883 | 0.99306 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89161 | 0.99144 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91571 | 0.99294 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90408 | 0.99225 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90272 | 0.99200 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.01284 | -0.00100 |
| 3 | backward_elimination | 6 | paired | -0.01651 | -0.00144 |
| 3 | best_party | 6 | paired | -0.01651 | -0.00144 |
| 3 | cost_aware | 6 | paired | -0.01651 | -0.00144 |
| 3 | diversity_selection | 6 | paired | -0.01651 | -0.00144 |
| 3 | dynamic_selection | 6 | paired | -0.01636 | -0.00113 |
| 3 | equal_weights | 6 | paired | -0.00381 | -0.00038 |
| 3 | exhaustive_selection | 6 | paired | -0.01651 | -0.00144 |
| 3 | forward_selection | 6 | paired | -0.01651 | -0.00144 |
| 3 | learned_weights | 6 | paired | -0.00469 | -0.00044 |
| 3 | stacking | 6 | paired | -0.00699 | -0.00056 |
| 3 | threshold | 6 | paired | -0.00381 | -0.00038 |
| 3 | top_k | 6 | paired | -0.01651 | -0.00144 |
| 4 | backward_elimination | 9 | paired | -0.00389 | -0.00025 |
| 4 | best_party | 9 | paired | -0.01070 | -0.00087 |
| 4 | cost_aware | 9 | paired | -0.01070 | -0.00087 |
| 4 | diversity_selection | 9 | paired | -0.00389 | -0.00025 |
| 4 | dynamic_selection | 9 | paired | -0.01123 | -0.00069 |
| 4 | equal_weights | 9 | paired | -0.00389 | -0.00025 |
| 4 | exhaustive_selection | 9 | paired | -0.00389 | -0.00025 |
| 4 | forward_selection | 9 | paired | -0.00389 | -0.00025 |
| 4 | learned_weights | 9 | paired | -0.00515 | -0.00038 |
| 4 | stacking | 9 | paired | -0.00416 | -0.00025 |
| 4 | threshold | 9 | paired | -0.00389 | -0.00025 |
| 4 | top_k | 9 | paired | -0.00389 | -0.00025 |
| 5 | – | 1 | paired | +0.00099 | -0.00006 |
| 7 | backward_elimination | 1 | paired | -0.01200 | -0.00081 |
| 7 | best_party | 1 | paired | +0.00099 | -0.00006 |
| 7 | cost_aware | 1 | paired | +0.00099 | -0.00006 |
| 7 | diversity_selection | 1 | paired | -0.01200 | -0.00081 |
| 7 | dynamic_selection | 1 | paired | -0.02622 | -0.00169 |
| 7 | equal_weights | 1 | paired | -0.01200 | -0.00081 |
| 7 | exhaustive_selection | 1 | paired | -0.01200 | -0.00081 |
| 7 | forward_selection | 1 | paired | -0.01200 | -0.00081 |
| 7 | learned_weights | 1 | paired | -0.00212 | -0.00019 |
| 7 | stacking | 1 | paired | -0.01375 | -0.00088 |
| 7 | threshold | 1 | paired | -0.01200 | -0.00081 |
| 7 | top_k | 1 | paired | -0.01200 | -0.00081 |
| 8 | – | 6 | paired | -0.01344 | -0.00113 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00874 | -0.00079 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01794 | -0.00117 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00656 | -0.00048 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00399 | -0.00033 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00874 | -0.00079 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00656 | -0.00048 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00830 | -0.00056 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00843 | -0.00073 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.2160 | 0.1009 | – | – | – |
| 2 | – | – | 0.0105 | 0.0505 | – | – | – |
| 3 | – | – | 2.6958 | – | backward_elimination 0.0420, best_party 0.0409, cost_aware 0.0408, diversity_selection 0.0415, dynamic_selection 0.0835, equal_weights 0.0865, exhaustive_selection 0.0414, forward_selection 0.0414, learned_weights 0.0808, stacking 0.0808, threshold 0.0811, top_k 0.0406 | – | – |
| 4 | – | – | 2.6894 | – | backward_elimination 0.0811, best_party 0.0408, cost_aware 0.0405, diversity_selection 0.0824, dynamic_selection 0.0894, equal_weights 0.0854, exhaustive_selection 0.0846, forward_selection 0.0829, learned_weights 0.0812, stacking 0.0868, threshold 0.0941, top_k 0.0837 | – | – |
| 5 | – | – | 0.0102 | 0.0506 | – | – | – |
| 6 | – | – | 3.6011 | 0.0967 | – | – | – |
| 7 | – | – | 2.8314 | – | backward_elimination 0.0809, best_party 0.0406, cost_aware 0.0402, diversity_selection 0.0802, dynamic_selection 0.0846, equal_weights 0.0804, exhaustive_selection 0.0805, forward_selection 0.0811, learned_weights 0.0810, stacking 0.0805, threshold 0.0804, top_k 0.0984 | – | – |
| 8 | – | – | 0.0096 | 0.0468 | – | – | – |
| 9 | – | – | 3.4090 | 0.0827 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
