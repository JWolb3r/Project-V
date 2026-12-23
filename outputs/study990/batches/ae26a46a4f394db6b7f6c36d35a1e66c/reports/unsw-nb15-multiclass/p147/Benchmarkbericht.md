# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43658 | 0.74449 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47446 | 0.74806 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47446 | 0.74806 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43658 | 0.74449 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35459 | 0.71746 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37305 | 0.74191 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43658 | 0.74449 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43658 | 0.74449 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44937 | 0.74509 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44838 | 0.76347 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43658 | 0.74449 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43658 | 0.74449 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30294 | 0.66755 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45255 | 0.77435 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38250 | 0.73530 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39835 | 0.74711 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48748 | 0.74920 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47254 | 0.76573 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48772 | 0.74720 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38987 | 0.72831 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44528 | 0.74611 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43553 | 0.74105 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47311 | 0.75077 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44528 | 0.74611 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38535 | 0.71446 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40564 | 0.74234 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44528 | 0.74611 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44528 | 0.74611 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44969 | 0.75018 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44410 | 0.76242 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47311 | 0.75077 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47311 | 0.75077 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.08394 | -0.01641 |
| 1 | best_party | 4 | paired | -0.04606 | -0.01284 |
| 1 | cost_aware | 4 | paired | -0.04606 | -0.01284 |
| 1 | diversity_selection | 4 | paired | -0.08394 | -0.01641 |
| 1 | dynamic_selection | 4 | paired | -0.16593 | -0.04344 |
| 1 | equal_weights | 4 | paired | -0.14747 | -0.01899 |
| 1 | exhaustive_selection | 4 | paired | -0.08394 | -0.01641 |
| 1 | forward_selection | 4 | paired | -0.08394 | -0.01641 |
| 1 | learned_weights | 4 | paired | -0.07115 | -0.01581 |
| 1 | stacking | 4 | paired | -0.07214 | +0.00257 |
| 1 | threshold | 4 | paired | -0.08394 | -0.01641 |
| 1 | top_k | 4 | paired | -0.08394 | -0.01641 |
| 2 | – | 4 | paired | -0.21759 | -0.09335 |
| 3 | – | 9 | paired | -0.06262 | +0.01229 |
| 5 | backward_elimination | 9 | paired | -0.02745 | -0.01486 |
| 5 | best_party | 9 | paired | -0.02745 | -0.01486 |
| 5 | cost_aware | 9 | paired | -0.02745 | -0.01486 |
| 5 | diversity_selection | 9 | paired | -0.02745 | -0.01486 |
| 5 | dynamic_selection | 9 | paired | -0.13267 | -0.02676 |
| 5 | equal_weights | 9 | paired | -0.11682 | -0.01495 |
| 5 | exhaustive_selection | 9 | paired | -0.02745 | -0.01486 |
| 5 | forward_selection | 9 | paired | -0.02745 | -0.01486 |
| 5 | learned_weights | 9 | paired | -0.02769 | -0.01287 |
| 5 | stacking | 9 | paired | -0.04263 | +0.00367 |
| 5 | threshold | 9 | paired | -0.02745 | -0.01486 |
| 5 | top_k | 9 | paired | -0.02745 | -0.01486 |
| 6 | – | 7 | paired | -0.13148 | -0.03295 |
| 8 | backward_elimination | 7 | paired | -0.07607 | -0.01515 |
| 8 | best_party | 7 | paired | -0.08582 | -0.02021 |
| 8 | cost_aware | 7 | paired | -0.04825 | -0.01049 |
| 8 | diversity_selection | 7 | paired | -0.07607 | -0.01515 |
| 8 | dynamic_selection | 7 | paired | -0.13600 | -0.04679 |
| 8 | equal_weights | 7 | paired | -0.11571 | -0.01892 |
| 8 | exhaustive_selection | 7 | paired | -0.07607 | -0.01515 |
| 8 | forward_selection | 7 | paired | -0.07607 | -0.01515 |
| 8 | learned_weights | 7 | paired | -0.07166 | -0.01108 |
| 8 | stacking | 7 | paired | -0.07726 | +0.00116 |
| 8 | threshold | 7 | paired | -0.04825 | -0.01049 |
| 8 | top_k | 7 | paired | -0.04825 | -0.01049 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05321 | -0.01392 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05683 | -0.01325 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.12667 | -0.01762 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14487 | -0.03900 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06249 | -0.01548 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06249 | -0.01548 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06249 | -0.01548 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05321 | -0.01392 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06401 | +0.00247 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13723 | -0.03800 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04058 | -0.01273 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06249 | -0.01548 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05311 | -0.01597 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 63.0192 | – | backward_elimination 10.3239, best_party 4.3536, cost_aware 5.1481, diversity_selection 8.1657, dynamic_selection 23.1031, equal_weights 26.4419, exhaustive_selection 10.4679, forward_selection 9.4390, learned_weights 20.7826, stacking 23.3946, threshold 8.9564, top_k 8.1574 | 25468928 | – |
| 2 | – | – | 0.1507 | 5.1198 | – | 4128768 | – |
| 3 | – | – | 0.1446 | 4.5427 | – | 4567040 | – |
| 4 | – | – | 40.9522 | 5.9226 | – | – | – |
| 5 | – | – | 66.1250 | – | backward_elimination 4.6485, best_party 5.4637, cost_aware 4.4630, diversity_selection 4.1361, dynamic_selection 26.1036, equal_weights 21.0688, exhaustive_selection 3.3677, forward_selection 4.5058, learned_weights 20.4273, stacking 22.4635, threshold 4.4880, top_k 4.6018 | 24780800 | – |
| 6 | – | – | 0.1597 | 4.8261 | – | 4603904 | – |
| 7 | – | – | 38.2755 | 5.7624 | – | – | – |
| 8 | – | – | 62.1183 | – | backward_elimination 14.2846, best_party 4.6608, cost_aware 8.7446, diversity_selection 13.1298, dynamic_selection 25.5591, equal_weights 22.4967, exhaustive_selection 16.4594, forward_selection 14.3731, learned_weights 21.2594, stacking 18.9175, threshold 7.2054, top_k 8.6670 | 26103808 | – |
| 9 | – | – | 40.5309 | 5.9120 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
