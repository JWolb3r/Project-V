# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38782 | 0.73671 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35705 | 0.71347 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44355 | 0.74340 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47386 | 0.77262 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44355 | 0.74340 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44355 | 0.74340 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36895 | 0.72584 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39625 | 0.74678 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44355 | 0.74340 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44355 | 0.74340 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46624 | 0.74908 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45835 | 0.76469 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44726 | 0.74563 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44355 | 0.74340 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38522 | 0.71364 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39881 | 0.75002 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49973 | 0.76773 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46315 | 0.77334 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50007 | 0.76738 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34572 | 0.72200 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37976 | 0.74064 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40487 | 0.74978 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47019 | 0.75994 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47235 | 0.76378 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48757 | 0.75127 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.13353 | -0.02455 |
| 3 | – | 8 | paired | -0.15812 | -0.04859 |
| 4 | backward_elimination | 2 | paired | -0.07697 | -0.01750 |
| 4 | best_party | 2 | paired | -0.04666 | +0.01172 |
| 4 | cost_aware | 2 | paired | -0.07697 | -0.01750 |
| 4 | diversity_selection | 2 | paired | -0.07697 | -0.01750 |
| 4 | dynamic_selection | 2 | paired | -0.15157 | -0.03506 |
| 4 | equal_weights | 2 | paired | -0.12427 | -0.01412 |
| 4 | exhaustive_selection | 2 | paired | -0.07697 | -0.01750 |
| 4 | forward_selection | 2 | paired | -0.07697 | -0.01750 |
| 4 | learned_weights | 2 | paired | -0.05428 | -0.01182 |
| 4 | stacking | 2 | paired | -0.06217 | +0.00379 |
| 4 | threshold | 2 | paired | -0.07326 | -0.01527 |
| 4 | top_k | 2 | paired | -0.07697 | -0.01750 |
| 5 | backward_elimination | 7 | paired | -0.02129 | +0.00612 |
| 5 | best_party | 7 | paired | -0.02129 | +0.00612 |
| 5 | cost_aware | 7 | paired | -0.02129 | +0.00612 |
| 5 | diversity_selection | 7 | paired | -0.02129 | +0.00612 |
| 5 | dynamic_selection | 7 | paired | -0.13613 | -0.04762 |
| 5 | equal_weights | 7 | paired | -0.12255 | -0.01124 |
| 5 | exhaustive_selection | 7 | paired | -0.02129 | +0.00612 |
| 5 | forward_selection | 7 | paired | -0.02129 | +0.00612 |
| 5 | learned_weights | 7 | paired | -0.02162 | +0.00647 |
| 5 | stacking | 7 | paired | -0.05820 | +0.01208 |
| 5 | threshold | 7 | paired | -0.02129 | +0.00612 |
| 5 | top_k | 7 | paired | -0.02129 | +0.00612 |
| 6 | – | 2 | paired | -0.17481 | -0.03890 |
| 9 | backward_elimination | 8 | paired | -0.02760 | -0.01080 |
| 9 | best_party | 8 | paired | -0.02760 | -0.01080 |
| 9 | cost_aware | 8 | paired | -0.02760 | -0.01080 |
| 9 | diversity_selection | 8 | paired | -0.02760 | -0.01080 |
| 9 | dynamic_selection | 8 | paired | -0.13541 | -0.02142 |
| 9 | equal_weights | 8 | paired | -0.11030 | -0.01228 |
| 9 | exhaustive_selection | 8 | paired | -0.02760 | -0.01080 |
| 9 | forward_selection | 8 | paired | -0.02760 | -0.01080 |
| 9 | learned_weights | 8 | paired | -0.04498 | -0.00212 |
| 9 | stacking | 8 | paired | -0.04282 | +0.00172 |
| 9 | threshold | 8 | paired | -0.02760 | -0.01080 |
| 9 | top_k | 8 | paired | -0.02760 | -0.01080 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04195 | -0.00739 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04072 | -0.00665 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15549 | -0.03735 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03185 | +0.00235 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05440 | +0.00586 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04195 | -0.00739 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11904 | -0.01255 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04195 | -0.00739 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04195 | -0.00739 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04195 | -0.00739 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04029 | -0.00249 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04195 | -0.00739 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14104 | -0.03470 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1264 | 4.3788 | – | 3788800 | – |
| 2 | – | – | 39.0193 | 5.7311 | – | – | – |
| 3 | – | – | 0.2266 | 6.2055 | – | 3371008 | – |
| 4 | – | – | 60.1615 | – | backward_elimination 7.3800, best_party 3.3054, cost_aware 6.9214, diversity_selection 7.0506, dynamic_selection 15.7089, equal_weights 16.3431, exhaustive_selection 6.5191, forward_selection 7.0757, learned_weights 16.9718, stacking 17.1370, threshold 10.5891, top_k 6.4627 | 25362432 | – |
| 5 | – | – | 52.2902 | – | backward_elimination 3.9271, best_party 3.6442, cost_aware 3.6966, diversity_selection 3.5909, dynamic_selection 18.0284, equal_weights 16.8094, exhaustive_selection 3.2894, forward_selection 3.3552, learned_weights 16.5723, stacking 15.9815, threshold 3.6586, top_k 3.5440 | 25276416 | – |
| 6 | – | – | 0.0979 | 4.9732 | – | 4059136 | – |
| 7 | – | – | 38.5054 | 5.1978 | – | – | – |
| 8 | – | – | 39.2517 | 6.5299 | – | – | – |
| 9 | – | – | 59.7807 | – | backward_elimination 3.0274, best_party 3.0927, cost_aware 4.0464, diversity_selection 6.5975, dynamic_selection 23.1787, equal_weights 21.4298, exhaustive_selection 4.0783, forward_selection 3.6415, learned_weights 23.9596, stacking 22.8542, threshold 5.2492, top_k 3.2162 | 24129536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
