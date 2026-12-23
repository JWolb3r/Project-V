# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89965 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89965 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89965 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89965 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89980 | 0.99200 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91235 | 0.99275 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89965 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89965 | 0.99169 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91147 | 0.99269 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90916 | 0.99256 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91235 | 0.99275 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89965 | 0.99169 |
| 3 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89696 | 0.99162 |
| 4 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91883 | 0.99306 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90591 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89909 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89909 | 0.99175 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90591 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89856 | 0.99194 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90591 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90591 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90591 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90465 | 0.99225 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90563 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90591 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90591 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90272 | 0.99200 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91883 | 0.99306 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91883 | 0.99306 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89161 | 0.99144 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.91571 | 0.99294 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90408 | 0.99225 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.01651 | -0.00144 |
| 2 | best_party | 5 | paired | -0.01651 | -0.00144 |
| 2 | cost_aware | 5 | paired | -0.01651 | -0.00144 |
| 2 | diversity_selection | 5 | paired | -0.01651 | -0.00144 |
| 2 | dynamic_selection | 5 | paired | -0.01636 | -0.00113 |
| 2 | equal_weights | 5 | paired | -0.00381 | -0.00038 |
| 2 | exhaustive_selection | 5 | paired | -0.01651 | -0.00144 |
| 2 | forward_selection | 5 | paired | -0.01651 | -0.00144 |
| 2 | learned_weights | 5 | paired | -0.00469 | -0.00044 |
| 2 | stacking | 5 | paired | -0.00699 | -0.00056 |
| 2 | threshold | 5 | paired | -0.00381 | -0.00038 |
| 2 | top_k | 5 | paired | -0.01651 | -0.00144 |
| 3 | – | 9 | paired | -0.01284 | -0.00100 |
| 4 | – | 1 | paired | +0.00099 | -0.00006 |
| 6 | backward_elimination | 9 | paired | -0.00389 | -0.00025 |
| 6 | best_party | 9 | paired | -0.01070 | -0.00087 |
| 6 | cost_aware | 9 | paired | -0.01070 | -0.00087 |
| 6 | diversity_selection | 9 | paired | -0.00389 | -0.00025 |
| 6 | dynamic_selection | 9 | paired | -0.01123 | -0.00069 |
| 6 | equal_weights | 9 | paired | -0.00389 | -0.00025 |
| 6 | exhaustive_selection | 9 | paired | -0.00389 | -0.00025 |
| 6 | forward_selection | 9 | paired | -0.00389 | -0.00025 |
| 6 | learned_weights | 9 | paired | -0.00515 | -0.00038 |
| 6 | stacking | 9 | paired | -0.00416 | -0.00025 |
| 6 | threshold | 9 | paired | -0.00389 | -0.00025 |
| 6 | top_k | 9 | paired | -0.00389 | -0.00025 |
| 7 | – | 5 | paired | -0.01344 | -0.00113 |
| 8 | backward_elimination | 1 | paired | -0.01200 | -0.00081 |
| 8 | best_party | 1 | paired | +0.00099 | -0.00006 |
| 8 | cost_aware | 1 | paired | +0.00099 | -0.00006 |
| 8 | diversity_selection | 1 | paired | -0.01200 | -0.00081 |
| 8 | dynamic_selection | 1 | paired | -0.02622 | -0.00169 |
| 8 | equal_weights | 1 | paired | -0.01200 | -0.00081 |
| 8 | exhaustive_selection | 1 | paired | -0.01200 | -0.00081 |
| 8 | forward_selection | 1 | paired | -0.01200 | -0.00081 |
| 8 | learned_weights | 1 | paired | -0.00212 | -0.00019 |
| 8 | stacking | 1 | paired | -0.01375 | -0.00088 |
| 8 | threshold | 1 | paired | -0.01200 | -0.00081 |
| 8 | top_k | 1 | paired | -0.01200 | -0.00081 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00656 | -0.00048 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01794 | -0.00117 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00843 | -0.00073 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00874 | -0.00079 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00399 | -0.00033 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00830 | -0.00056 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00874 | -0.00079 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00656 | -0.00048 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01080 | -0.00083 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.2316 | 0.1001 | – | – | – |
| 2 | – | – | 2.7052 | – | backward_elimination 0.0578, best_party 0.0409, cost_aware 0.0405, diversity_selection 0.0410, dynamic_selection 0.0846, equal_weights 0.0879, exhaustive_selection 0.0421, forward_selection 0.0421, learned_weights 0.0814, stacking 0.0813, threshold 0.0807, top_k 0.0412 | – | – |
| 3 | – | – | 0.0103 | 0.0506 | – | – | – |
| 4 | – | – | 0.0101 | 0.0501 | – | – | – |
| 5 | – | – | 3.6170 | 0.0946 | – | – | – |
| 6 | – | – | 2.6917 | – | backward_elimination 0.0815, best_party 0.0405, cost_aware 0.0455, diversity_selection 0.0836, dynamic_selection 0.0891, equal_weights 0.0812, exhaustive_selection 0.0975, forward_selection 0.0808, learned_weights 0.0863, stacking 0.0891, threshold 0.0813, top_k 0.0807 | – | – |
| 7 | – | – | 0.0093 | 0.0468 | – | – | – |
| 8 | – | – | 2.8336 | – | backward_elimination 0.0963, best_party 0.0405, cost_aware 0.0404, diversity_selection 0.0824, dynamic_selection 0.0810, equal_weights 0.0796, exhaustive_selection 0.0804, forward_selection 0.0802, learned_weights 0.0800, stacking 0.0799, threshold 0.0802, top_k 0.0801 | – | – |
| 9 | – | – | 3.4203 | 0.0805 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
