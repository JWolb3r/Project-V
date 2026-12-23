# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84634 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79555 | 0.98606 |
| 4 | scania-aps-failure | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83583 | 0.98794 |
| 4 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84634 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85447 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83811 | 0.98813 |
| 4 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87084 | 0.98975 |
| 4 | scania-aps-failure | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83195 | 0.98787 |
| 4 | scania-aps-failure | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85447 | 0.98862 |
| 5 | scania-aps-failure | knn | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83248 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83970 | 0.98762 |
| 5 | scania-aps-failure | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85362 | 0.98887 |
| 5 | scania-aps-failure | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83789 | 0.98787 |
| 5 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80992 | 0.98681 |
| 5 | scania-aps-failure | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83248 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83248 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85362 | 0.98887 |
| 5 | scania-aps-failure | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84525 | 0.98850 |
| 5 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88227 | 0.99038 |
| 5 | scania-aps-failure | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83248 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83248 | 0.98781 |
| 6 | scania-aps-failure | knn | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84138 | 0.98825 |
| 6 | scania-aps-failure | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81766 | 0.98662 |
| 6 | scania-aps-failure | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81766 | 0.98662 |
| 6 | scania-aps-failure | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83795 | 0.98794 |
| 6 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79952 | 0.98619 |
| 6 | scania-aps-failure | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83185 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83795 | 0.98794 |
| 6 | scania-aps-failure | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83795 | 0.98794 |
| 6 | scania-aps-failure | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83917 | 0.98813 |
| 6 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87121 | 0.98962 |
| 6 | scania-aps-failure | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83185 | 0.98762 |
| 6 | scania-aps-failure | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84138 | 0.98825 |
| 7 | scania-aps-failure | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79699 | 0.98494 |
| 8 | scania-aps-failure | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81686 | 0.98687 |
| 9 | scania-aps-failure | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81509 | 0.98613 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | backward_elimination | 2 | paired | +0.01065 | +0.00081 |
| 4 | best_party | 2 | paired | +0.01877 | +0.00087 |
| 4 | cost_aware | 2 | paired | +0.01877 | +0.00087 |
| 4 | diversity_selection | 2 | paired | +0.01877 | +0.00087 |
| 4 | dynamic_selection | 2 | paired | -0.04014 | -0.00169 |
| 4 | equal_weights | 2 | paired | +0.00013 | +0.00019 |
| 4 | exhaustive_selection | 2 | paired | +0.01065 | +0.00081 |
| 4 | forward_selection | 2 | paired | +0.01877 | +0.00087 |
| 4 | learned_weights | 2 | paired | +0.00242 | +0.00038 |
| 4 | stacking | 2 | paired | +0.03515 | +0.00200 |
| 4 | threshold | 2 | paired | -0.00375 | +0.00012 |
| 4 | top_k | 2 | paired | +0.01877 | +0.00087 |
| 5 | backward_elimination | 3 | paired | -0.00034 | +0.00044 |
| 5 | best_party | 3 | paired | +0.00688 | +0.00025 |
| 5 | cost_aware | 3 | paired | +0.02079 | +0.00150 |
| 5 | diversity_selection | 3 | paired | +0.00507 | +0.00050 |
| 5 | dynamic_selection | 3 | paired | -0.02290 | -0.00056 |
| 5 | equal_weights | 3 | paired | -0.00034 | +0.00044 |
| 5 | exhaustive_selection | 3 | paired | -0.00034 | +0.00044 |
| 5 | forward_selection | 3 | paired | +0.02079 | +0.00150 |
| 5 | learned_weights | 3 | paired | +0.01243 | +0.00113 |
| 5 | stacking | 3 | paired | +0.04945 | +0.00300 |
| 5 | threshold | 3 | paired | -0.00034 | +0.00044 |
| 5 | top_k | 3 | paired | -0.00034 | +0.00044 |
| 6 | backward_elimination | 1 | paired | +0.00925 | +0.00125 |
| 6 | best_party | 1 | paired | -0.01446 | -0.00038 |
| 6 | cost_aware | 1 | paired | -0.01446 | -0.00038 |
| 6 | diversity_selection | 1 | paired | +0.00582 | +0.00094 |
| 6 | dynamic_selection | 1 | paired | -0.03261 | -0.00081 |
| 6 | equal_weights | 1 | paired | -0.00028 | +0.00062 |
| 6 | exhaustive_selection | 1 | paired | +0.00582 | +0.00094 |
| 6 | forward_selection | 1 | paired | +0.00582 | +0.00094 |
| 6 | learned_weights | 1 | paired | +0.00704 | +0.00113 |
| 6 | stacking | 1 | paired | +0.03908 | +0.00262 |
| 6 | threshold | 1 | paired | -0.00028 | +0.00062 |
| 6 | top_k | 1 | paired | +0.00925 | +0.00125 |
| 7 | – | 2 | paired | -0.03871 | -0.00281 |
| 8 | – | 3 | paired | -0.01596 | -0.00050 |
| 9 | – | 1 | paired | -0.01704 | -0.00087 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00730 | +0.00088 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00923 | +0.00085 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01513 | +0.00110 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00538 | +0.00073 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00989 | +0.00077 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00373 | +0.00025 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00146 | +0.00040 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00016 | +0.00042 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03189 | -0.00102 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00652 | +0.00083 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04123 | +0.00254 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02390 | -0.00140 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00837 | +0.00067 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4795 | 15.9549 | – | – | – |
| 2 | – | – | 2.5120 | 19.2741 | – | – | – |
| 3 | – | – | 0.9777 | 14.2231 | – | – | – |
| 4 | – | – | 3.5181 | – | backward_elimination 16.7356, best_party 6.0159, cost_aware 6.9556, diversity_selection 4.4705, dynamic_selection 29.5119, equal_weights 25.3473, exhaustive_selection 20.0950, forward_selection 4.6682, learned_weights 28.7047, stacking 32.0018, threshold 28.4748, top_k 4.4891 | 24035328 | – |
| 5 | – | – | 3.6677 | – | backward_elimination 29.4230, best_party 6.6443, cost_aware 19.0059, diversity_selection 18.6572, dynamic_selection 27.8266, equal_weights 30.1061, exhaustive_selection 30.0362, forward_selection 16.9871, learned_weights 30.8719, stacking 26.4132, threshold 25.5496, top_k 33.0388 | 23920640 | – |
| 6 | – | – | 4.1370 | – | backward_elimination 18.7537, best_party 5.3182, cost_aware 4.4660, diversity_selection 13.4193, dynamic_selection 25.3589, equal_weights 31.5960, exhaustive_selection 18.9829, forward_selection 16.7767, learned_weights 30.2718, stacking 27.8117, threshold 29.9540, top_k 17.0304 | 23937024 | – |
| 7 | – | – | 0.1650 | 6.8144 | – | 3309568 | – |
| 8 | – | – | 0.2363 | 4.6615 | – | 3276800 | – |
| 9 | – | – | 0.1545 | 5.7769 | – | 4108288 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
