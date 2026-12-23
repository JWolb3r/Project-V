# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82398 | 0.98675 |
| 1 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82398 | 0.98675 |
| 1 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82398 | 0.98675 |
| 1 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82398 | 0.98675 |
| 1 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81877 | 0.98675 |
| 1 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82110 | 0.98681 |
| 1 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82398 | 0.98675 |
| 1 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82398 | 0.98675 |
| 1 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83504 | 0.98756 |
| 1 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85035 | 0.98838 |
| 1 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82110 | 0.98681 |
| 1 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82398 | 0.98675 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79364 | 0.98494 |
| 6 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84026 | 0.98769 |
| 7 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 7 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 7 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 7 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 7 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81487 | 0.98700 |
| 7 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81613 | 0.98700 |
| 7 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 7 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 7 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83125 | 0.98750 |
| 7 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84416 | 0.98806 |
| 7 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81613 | 0.98700 |
| 7 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 8 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84008 | 0.98800 |
| 9 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82509 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82509 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82509 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82509 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82028 | 0.98725 |
| 9 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82207 | 0.98731 |
| 9 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82509 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82509 | 0.98687 |
| 9 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83858 | 0.98806 |
| 9 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84858 | 0.98844 |
| 9 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82207 | 0.98731 |
| 9 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82509 | 0.98687 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00814 | -0.00025 |
| 1 | best_party | 2 | paired | -0.00814 | -0.00025 |
| 1 | cost_aware | 2 | paired | -0.00814 | -0.00025 |
| 1 | diversity_selection | 2 | paired | -0.00814 | -0.00025 |
| 1 | dynamic_selection | 2 | paired | -0.01336 | -0.00025 |
| 1 | equal_weights | 2 | paired | -0.01103 | -0.00019 |
| 1 | exhaustive_selection | 2 | paired | -0.00814 | -0.00025 |
| 1 | forward_selection | 2 | paired | -0.00814 | -0.00025 |
| 1 | learned_weights | 2 | paired | +0.00291 | +0.00056 |
| 1 | stacking | 2 | paired | +0.01822 | +0.00138 |
| 1 | threshold | 2 | paired | -0.01103 | -0.00019 |
| 1 | top_k | 2 | paired | -0.00814 | -0.00025 |
| 5 | – | 4 | paired | -0.03918 | -0.00244 |
| 6 | – | 2 | paired | +0.00813 | +0.00069 |
| 7 | backward_elimination | 4 | paired | +0.01422 | +0.00100 |
| 7 | best_party | 4 | paired | +0.01422 | +0.00100 |
| 7 | cost_aware | 4 | paired | +0.01422 | +0.00100 |
| 7 | diversity_selection | 4 | paired | +0.01422 | +0.00100 |
| 7 | dynamic_selection | 4 | paired | -0.01795 | -0.00038 |
| 7 | equal_weights | 4 | paired | -0.01669 | -0.00038 |
| 7 | exhaustive_selection | 4 | paired | +0.01422 | +0.00100 |
| 7 | forward_selection | 4 | paired | +0.01422 | +0.00100 |
| 7 | learned_weights | 4 | paired | -0.00157 | +0.00013 |
| 7 | stacking | 4 | paired | +0.01134 | +0.00069 |
| 7 | threshold | 4 | paired | -0.01669 | -0.00038 |
| 7 | top_k | 4 | paired | +0.01422 | +0.00100 |
| 8 | – | 3 | paired | +0.00438 | +0.00025 |
| 9 | backward_elimination | 3 | paired | -0.01061 | -0.00088 |
| 9 | best_party | 3 | paired | -0.01061 | -0.00088 |
| 9 | cost_aware | 3 | paired | -0.01061 | -0.00088 |
| 9 | diversity_selection | 3 | paired | -0.01061 | -0.00088 |
| 9 | dynamic_selection | 3 | paired | -0.01541 | -0.00050 |
| 9 | equal_weights | 3 | paired | -0.01362 | -0.00044 |
| 9 | exhaustive_selection | 3 | paired | -0.01061 | -0.00088 |
| 9 | forward_selection | 3 | paired | -0.01061 | -0.00088 |
| 9 | learned_weights | 3 | paired | +0.00289 | +0.00031 |
| 9 | stacking | 3 | paired | +0.01288 | +0.00069 |
| 9 | threshold | 3 | paired | -0.01362 | -0.00044 |
| 9 | top_k | 3 | paired | -0.01061 | -0.00088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00033 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01415 | +0.00092 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00141 | +0.00033 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01378 | -0.00033 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01557 | -0.00038 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00889 | -0.00050 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00151 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.7504 | – | backward_elimination 7.5536, best_party 6.4895, cost_aware 6.6187, diversity_selection 8.4701, dynamic_selection 14.2372, equal_weights 14.2354, exhaustive_selection 7.1924, forward_selection 7.7307, learned_weights 15.7422, stacking 12.4497, threshold 13.0182, top_k 7.7341 | 24494080 | – |
| 2 | – | – | 0.9568 | 9.2580 | – | – | – |
| 3 | – | – | 1.5585 | 12.6922 | – | – | – |
| 4 | – | – | 1.1142 | 13.3004 | – | – | – |
| 5 | – | – | 0.3612 | 6.3399 | – | 4665344 | – |
| 6 | – | – | 0.5305 | 7.0539 | – | 3842048 | – |
| 7 | – | – | 2.7973 | – | backward_elimination 6.0306, best_party 6.8164, cost_aware 8.0704, diversity_selection 8.1118, dynamic_selection 16.8606, equal_weights 13.3462, exhaustive_selection 8.5875, forward_selection 8.9679, learned_weights 14.1551, stacking 16.6114, threshold 15.2270, top_k 6.0965 | 24666112 | – |
| 8 | – | – | 0.3799 | 7.1837 | – | 4927488 | – |
| 9 | – | – | 2.9925 | – | backward_elimination 6.0348, best_party 5.9888, cost_aware 9.0422, diversity_selection 6.1714, dynamic_selection 16.5884, equal_weights 17.9409, exhaustive_selection 8.9301, forward_selection 7.4304, learned_weights 13.4184, stacking 15.2304, threshold 13.9354, top_k 8.7008 | 23703552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
