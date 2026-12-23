# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81557 | 0.98625 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82342 | 0.98675 |
| 6 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83622 | 0.98775 |
| 6 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81728 | 0.98713 |
| 6 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83622 | 0.98775 |
| 6 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83970 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83789 | 0.98787 |
| 6 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85389 | 0.98856 |
| 6 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83622 | 0.98775 |
| 6 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83970 | 0.98762 |
| 7 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80573 | 0.98575 |
| 8 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84458 | 0.98838 |
| 8 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84146 | 0.98787 |
| 8 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84146 | 0.98787 |
| 8 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84146 | 0.98787 |
| 8 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82150 | 0.98725 |
| 8 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84458 | 0.98838 |
| 8 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84458 | 0.98838 |
| 8 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84146 | 0.98787 |
| 8 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84508 | 0.98838 |
| 8 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85232 | 0.98869 |
| 8 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84458 | 0.98838 |
| 8 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84458 | 0.98838 |
| 9 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82960 | 0.98756 |
| 9 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81557 | 0.98625 |
| 9 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81557 | 0.98625 |
| 9 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81557 | 0.98625 |
| 9 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80888 | 0.98662 |
| 9 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82960 | 0.98756 |
| 9 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82960 | 0.98756 |
| 9 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81557 | 0.98625 |
| 9 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82847 | 0.98750 |
| 9 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86012 | 0.98900 |
| 9 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82960 | 0.98756 |
| 9 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82960 | 0.98756 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01725 | -0.00113 |
| 5 | – | 3 | paired | -0.01227 | -0.00100 |
| 6 | backward_elimination | 1 | paired | +0.00409 | +0.00075 |
| 6 | best_party | 1 | paired | +0.00757 | +0.00062 |
| 6 | cost_aware | 1 | paired | +0.00757 | +0.00062 |
| 6 | diversity_selection | 1 | paired | +0.00757 | +0.00062 |
| 6 | dynamic_selection | 1 | paired | -0.01485 | +0.00013 |
| 6 | equal_weights | 1 | paired | +0.00409 | +0.00075 |
| 6 | exhaustive_selection | 1 | paired | +0.00757 | +0.00062 |
| 6 | forward_selection | 1 | paired | +0.00757 | +0.00062 |
| 6 | learned_weights | 1 | paired | +0.00577 | +0.00087 |
| 6 | stacking | 1 | paired | +0.02176 | +0.00156 |
| 6 | threshold | 1 | paired | +0.00409 | +0.00075 |
| 6 | top_k | 1 | paired | +0.00757 | +0.00062 |
| 7 | – | 1 | paired | -0.02639 | -0.00125 |
| 8 | backward_elimination | 3 | paired | +0.00888 | +0.00062 |
| 8 | best_party | 3 | paired | +0.00577 | +0.00012 |
| 8 | cost_aware | 3 | paired | +0.00577 | +0.00012 |
| 8 | diversity_selection | 3 | paired | +0.00577 | +0.00012 |
| 8 | dynamic_selection | 3 | paired | -0.01420 | -0.00050 |
| 8 | equal_weights | 3 | paired | +0.00888 | +0.00062 |
| 8 | exhaustive_selection | 3 | paired | +0.00888 | +0.00062 |
| 8 | forward_selection | 3 | paired | +0.00577 | +0.00012 |
| 8 | learned_weights | 3 | paired | +0.00938 | +0.00062 |
| 8 | stacking | 3 | paired | +0.01662 | +0.00094 |
| 8 | threshold | 3 | paired | +0.00888 | +0.00062 |
| 8 | top_k | 3 | paired | +0.00888 | +0.00062 |
| 9 | backward_elimination | 4 | paired | -0.00322 | +0.00019 |
| 9 | best_party | 4 | paired | -0.01725 | -0.00113 |
| 9 | cost_aware | 4 | paired | -0.01725 | -0.00113 |
| 9 | diversity_selection | 4 | paired | -0.01725 | -0.00113 |
| 9 | dynamic_selection | 4 | paired | -0.02394 | -0.00075 |
| 9 | equal_weights | 4 | paired | -0.00322 | +0.00019 |
| 9 | exhaustive_selection | 4 | paired | -0.00322 | +0.00019 |
| 9 | forward_selection | 4 | paired | -0.01725 | -0.00113 |
| 9 | learned_weights | 4 | paired | -0.00436 | +0.00013 |
| 9 | stacking | 4 | paired | +0.02730 | +0.00162 |
| 9 | threshold | 4 | paired | -0.00322 | +0.00019 |
| 9 | top_k | 4 | paired | -0.00322 | +0.00019 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00441 | +0.00048 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02190 | +0.00138 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00441 | +0.00048 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01766 | -0.00038 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00130 | -0.00013 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00360 | +0.00054 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01864 | -0.00113 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00325 | +0.00052 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00325 | +0.00052 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00325 | +0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5884 | 15.1628 | – | – | – |
| 2 | – | – | 0.3031 | 6.1141 | – | 4710400 | – |
| 3 | – | – | 1.4618 | 14.1973 | – | – | – |
| 4 | – | – | 1.4141 | 12.3522 | – | – | – |
| 5 | – | – | 0.3400 | 7.1375 | – | 4247552 | – |
| 6 | – | – | 2.9991 | – | backward_elimination 14.4843, best_party 5.1411, cost_aware 6.9553, diversity_selection 6.9674, dynamic_selection 16.5200, equal_weights 17.7715, exhaustive_selection 7.0634, forward_selection 5.4486, learned_weights 18.9554, stacking 16.2023, threshold 18.8694, top_k 5.4293 | 23810048 | – |
| 7 | – | – | 0.2511 | 5.9161 | – | 5111808 | – |
| 8 | – | – | 2.9010 | – | backward_elimination 18.5921, best_party 7.0141, cost_aware 7.0019, diversity_selection 6.0352, dynamic_selection 17.7413, equal_weights 16.7256, exhaustive_selection 16.2721, forward_selection 5.1979, learned_weights 15.0178, stacking 16.0307, threshold 15.1995, top_k 16.9981 | 23654400 | – |
| 9 | – | – | 2.9032 | – | backward_elimination 16.8420, best_party 5.6851, cost_aware 5.9770, diversity_selection 5.4731, dynamic_selection 18.7885, equal_weights 15.6093, exhaustive_selection 16.3684, forward_selection 5.1413, learned_weights 16.6103, stacking 20.2220, threshold 16.8170, top_k 16.8054 | 24285184 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
