# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83391 | 0.98744 |
| 5 | scania-aps-failure | knn | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82035 | 0.98713 |
| 5 | scania-aps-failure | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82152 | 0.98719 |
| 5 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83847 | 0.98794 |
| 5 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84963 | 0.98850 |
| 5 | scania-aps-failure | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82152 | 0.98719 |
| 5 | scania-aps-failure | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.98738 |
| 6 | scania-aps-failure | knn | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82511 | 0.98669 |
| 6 | scania-aps-failure | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82511 | 0.98669 |
| 6 | scania-aps-failure | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82511 | 0.98669 |
| 6 | scania-aps-failure | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82511 | 0.98669 |
| 6 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78765 | 0.98506 |
| 6 | scania-aps-failure | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81193 | 0.98625 |
| 6 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82511 | 0.98669 |
| 6 | scania-aps-failure | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82511 | 0.98669 |
| 6 | scania-aps-failure | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83747 | 0.98738 |
| 6 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84319 | 0.98769 |
| 6 | scania-aps-failure | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81193 | 0.98625 |
| 6 | scania-aps-failure | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82511 | 0.98669 |
| 7 | scania-aps-failure | knn | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82386 | 0.98731 |
| 7 | scania-aps-failure | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82386 | 0.98731 |
| 7 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 7 | scania-aps-failure | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 7 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84561 | 0.98806 |
| 7 | scania-aps-failure | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82386 | 0.98731 |
| 7 | scania-aps-failure | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82283 | 0.98681 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.80763 | 0.98575 |
| 9 | scania-aps-failure | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83338 | 0.98744 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 2 | paired | -0.00178 | -0.00031 |
| 5 | backward_elimination | 2 | paired | -0.00503 | -0.00038 |
| 5 | best_party | 2 | paired | -0.00503 | -0.00038 |
| 5 | cost_aware | 2 | paired | -0.00503 | -0.00038 |
| 5 | diversity_selection | 2 | paired | -0.00503 | -0.00038 |
| 5 | dynamic_selection | 2 | paired | -0.01534 | -0.00062 |
| 5 | equal_weights | 2 | paired | -0.01417 | -0.00056 |
| 5 | exhaustive_selection | 2 | paired | -0.00503 | -0.00038 |
| 5 | forward_selection | 2 | paired | -0.00503 | -0.00038 |
| 5 | learned_weights | 2 | paired | +0.00278 | +0.00019 |
| 5 | stacking | 2 | paired | +0.01394 | +0.00075 |
| 5 | threshold | 2 | paired | -0.01417 | -0.00056 |
| 5 | top_k | 2 | paired | -0.00503 | -0.00038 |
| 6 | backward_elimination | 1 | paired | -0.00702 | -0.00031 |
| 6 | best_party | 1 | paired | -0.00702 | -0.00031 |
| 6 | cost_aware | 1 | paired | -0.00702 | -0.00031 |
| 6 | diversity_selection | 1 | paired | -0.00702 | -0.00031 |
| 6 | dynamic_selection | 1 | paired | -0.04448 | -0.00194 |
| 6 | equal_weights | 1 | paired | -0.02019 | -0.00075 |
| 6 | exhaustive_selection | 1 | paired | -0.00702 | -0.00031 |
| 6 | forward_selection | 1 | paired | -0.00702 | -0.00031 |
| 6 | learned_weights | 1 | paired | +0.00535 | +0.00038 |
| 6 | stacking | 1 | paired | +0.01107 | +0.00069 |
| 6 | threshold | 1 | paired | -0.02019 | -0.00075 |
| 6 | top_k | 1 | paired | -0.00702 | -0.00031 |
| 7 | backward_elimination | 3 | paired | -0.00999 | -0.00056 |
| 7 | best_party | 3 | paired | -0.00999 | -0.00056 |
| 7 | cost_aware | 3 | paired | -0.00999 | -0.00056 |
| 7 | diversity_selection | 3 | paired | -0.00999 | -0.00056 |
| 7 | dynamic_selection | 3 | paired | -0.00897 | -0.00006 |
| 7 | equal_weights | 3 | paired | -0.00897 | -0.00006 |
| 7 | exhaustive_selection | 3 | paired | -0.00999 | -0.00056 |
| 7 | forward_selection | 3 | paired | -0.00999 | -0.00056 |
| 7 | learned_weights | 3 | paired | -0.00161 | +0.00000 |
| 7 | stacking | 3 | paired | +0.01279 | +0.00069 |
| 7 | threshold | 3 | paired | -0.00897 | -0.00006 |
| 7 | top_k | 3 | paired | -0.00999 | -0.00056 |
| 8 | – | 1 | paired | -0.02450 | -0.00125 |
| 9 | – | 3 | paired | +0.00056 | +0.00006 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01444 | -0.00046 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02293 | -0.00087 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00217 | +0.00019 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01260 | +0.00071 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00735 | -0.00042 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00857 | -0.00050 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01444 | -0.00046 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9726 | 9.7966 | – | – | – |
| 2 | – | – | 1.0624 | 11.2721 | – | – | – |
| 3 | – | – | 1.0764 | 13.2295 | – | – | – |
| 4 | – | – | 0.2786 | 6.0418 | – | 3686400 | – |
| 5 | – | – | 2.2995 | – | backward_elimination 7.6582, best_party 6.6554, cost_aware 8.8788, diversity_selection 6.5903, dynamic_selection 12.9420, equal_weights 12.3238, exhaustive_selection 6.1471, forward_selection 6.0365, learned_weights 13.1392, stacking 10.2692, threshold 10.8764, top_k 5.1841 | 23093248 | – |
| 6 | – | – | 2.6770 | – | backward_elimination 7.1980, best_party 7.5726, cost_aware 6.5700, diversity_selection 6.4439, dynamic_selection 15.9451, equal_weights 16.1643, exhaustive_selection 8.4545, forward_selection 8.6105, learned_weights 16.0001, stacking 14.6112, threshold 17.1861, top_k 6.3580 | 24121344 | – |
| 7 | – | – | 2.5042 | – | backward_elimination 6.2669, best_party 6.1211, cost_aware 5.9453, diversity_selection 7.2202, dynamic_selection 14.8223, equal_weights 15.0801, exhaustive_selection 7.0179, forward_selection 8.1750, learned_weights 12.2327, stacking 12.1158, threshold 14.2074, top_k 8.7891 | 23986176 | – |
| 8 | – | – | 0.2450 | 7.1053 | – | 3407872 | – |
| 9 | – | – | 0.3414 | 6.0875 | – | 3751936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
