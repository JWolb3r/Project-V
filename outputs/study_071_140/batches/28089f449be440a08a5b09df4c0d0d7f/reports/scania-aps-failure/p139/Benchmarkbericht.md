# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90099 | 0.99200 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90277 | 0.99206 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90277 | 0.99206 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90099 | 0.99200 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89477 | 0.99175 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90099 | 0.99200 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90099 | 0.99200 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90099 | 0.99200 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90872 | 0.99262 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90220 | 0.99206 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90099 | 0.99200 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90099 | 0.99200 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90277 | 0.99206 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88736 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89541 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90220 | 0.99206 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90728 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89541 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88363 | 0.99062 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90073 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87594 | 0.99013 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87594 | 0.99013 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90073 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88834 | 0.99131 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90073 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90073 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90073 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90229 | 0.99219 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91016 | 0.99269 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90073 | 0.99206 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90073 | 0.99206 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89266 | 0.99125 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01685 | -0.00113 |
| 1 | best_party | 2 | paired | -0.01506 | -0.00106 |
| 1 | cost_aware | 2 | paired | -0.01506 | -0.00106 |
| 1 | diversity_selection | 2 | paired | -0.01685 | -0.00113 |
| 1 | dynamic_selection | 2 | paired | -0.02306 | -0.00138 |
| 1 | equal_weights | 2 | paired | -0.01685 | -0.00113 |
| 1 | exhaustive_selection | 2 | paired | -0.01685 | -0.00113 |
| 1 | forward_selection | 2 | paired | -0.01685 | -0.00113 |
| 1 | learned_weights | 2 | paired | -0.00911 | -0.00050 |
| 1 | stacking | 2 | paired | -0.01564 | -0.00106 |
| 1 | threshold | 2 | paired | -0.01685 | -0.00113 |
| 1 | top_k | 2 | paired | -0.01685 | -0.00113 |
| 3 | – | 2 | paired | -0.01506 | -0.00106 |
| 4 | backward_elimination | 8 | paired | -0.01713 | -0.00138 |
| 4 | best_party | 8 | paired | -0.01713 | -0.00138 |
| 4 | cost_aware | 8 | paired | -0.01713 | -0.00138 |
| 4 | diversity_selection | 8 | paired | -0.01713 | -0.00138 |
| 4 | dynamic_selection | 8 | paired | -0.02244 | -0.00138 |
| 4 | equal_weights | 8 | paired | -0.01438 | -0.00087 |
| 4 | exhaustive_selection | 8 | paired | -0.01713 | -0.00138 |
| 4 | forward_selection | 8 | paired | -0.01713 | -0.00138 |
| 4 | learned_weights | 8 | paired | -0.00760 | -0.00056 |
| 4 | stacking | 8 | paired | -0.00251 | -0.00025 |
| 4 | threshold | 8 | paired | -0.01438 | -0.00087 |
| 4 | top_k | 8 | paired | -0.01713 | -0.00138 |
| 6 | – | 5 | paired | -0.03253 | -0.00250 |
| 7 | backward_elimination | 5 | paired | -0.01542 | -0.00106 |
| 7 | best_party | 5 | paired | -0.04021 | -0.00300 |
| 7 | cost_aware | 5 | paired | -0.04021 | -0.00300 |
| 7 | diversity_selection | 5 | paired | -0.01542 | -0.00106 |
| 7 | dynamic_selection | 5 | paired | -0.02782 | -0.00181 |
| 7 | equal_weights | 5 | paired | -0.01542 | -0.00106 |
| 7 | exhaustive_selection | 5 | paired | -0.01542 | -0.00106 |
| 7 | forward_selection | 5 | paired | -0.01542 | -0.00106 |
| 7 | learned_weights | 5 | paired | -0.01386 | -0.00094 |
| 7 | stacking | 5 | paired | -0.00599 | -0.00044 |
| 7 | threshold | 5 | paired | -0.01542 | -0.00106 |
| 7 | top_k | 5 | paired | -0.01542 | -0.00106 |
| 9 | – | 8 | paired | -0.01713 | -0.00138 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02414 | -0.00181 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01555 | -0.00102 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02158 | -0.00165 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02444 | -0.00152 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01555 | -0.00102 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01019 | -0.00067 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00805 | -0.00058 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02414 | -0.00181 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01647 | -0.00119 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.9056 | – | backward_elimination 0.1023, best_party 0.0347, cost_aware 0.0516, diversity_selection 0.1061, dynamic_selection 0.1089, equal_weights 0.1050, exhaustive_selection 0.1015, forward_selection 0.0996, learned_weights 0.1002, stacking 0.0993, threshold 0.1000, top_k 0.1024 | – | – |
| 2 | – | – | 3.5767 | 0.0978 | – | – | – |
| 3 | – | – | 0.0089 | 0.0437 | – | – | – |
| 4 | – | – | 3.0563 | – | backward_elimination 0.0381, best_party 0.0435, cost_aware 0.0361, diversity_selection 0.0357, dynamic_selection 0.1007, equal_weights 0.1179, exhaustive_selection 0.0360, forward_selection 0.0327, learned_weights 0.0981, stacking 0.0984, threshold 0.0998, top_k 0.0333 | – | – |
| 5 | – | – | 3.4422 | 0.0945 | – | – | – |
| 6 | – | – | 0.0090 | 0.0450 | – | – | – |
| 7 | – | – | 2.8901 | – | backward_elimination 0.0988, best_party 0.0347, cost_aware 0.0350, diversity_selection 0.0989, dynamic_selection 0.0997, equal_weights 0.0968, exhaustive_selection 0.0981, forward_selection 0.0979, learned_weights 0.1016, stacking 0.1177, threshold 0.0968, top_k 0.0936 | – | – |
| 8 | – | – | 3.6497 | 0.1096 | – | – | – |
| 9 | – | – | 0.0089 | 0.0438 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
