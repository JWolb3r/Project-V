# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53722 | 0.70542 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.37255 | 0.66507 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59766 | 0.71808 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62796 | 0.73796 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58815 | 0.70601 |
| 4 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 4 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 4 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 4 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 4 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68083 | 0.80510 |
| 4 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.37532 | 0.64616 |
| 4 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 4 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 4 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79210 | 0.86704 |
| 4 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79736 | 0.87102 |
| 4 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 4 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79106 | 0.86678 |
| 5 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78646 | 0.86508 |
| 5 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42473 | 0.75631 |
| 5 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82806 | 0.88177 |
| 5 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84285 | 0.88772 |
| 5 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 5 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82818 | 0.88152 |
| 6 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22777 | 0.47857 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23364 | 0.47273 |
| 9 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11488 | 0.49024 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.27642 | -0.21420 |
| 3 | best_party | 2 | paired | -0.27642 | -0.21420 |
| 3 | cost_aware | 2 | paired | -0.27642 | -0.21420 |
| 3 | diversity_selection | 2 | paired | -0.27642 | -0.21420 |
| 3 | dynamic_selection | 2 | paired | -0.32734 | -0.21480 |
| 3 | equal_weights | 2 | paired | -0.49202 | -0.25515 |
| 3 | exhaustive_selection | 2 | paired | -0.27642 | -0.21420 |
| 3 | forward_selection | 2 | paired | -0.27642 | -0.21420 |
| 3 | learned_weights | 2 | paired | -0.26690 | -0.20214 |
| 3 | stacking | 2 | paired | -0.23661 | -0.18226 |
| 3 | threshold | 2 | paired | -0.27642 | -0.21420 |
| 3 | top_k | 2 | paired | -0.27642 | -0.21420 |
| 4 | backward_elimination | 7 | paired | -0.07526 | -0.05394 |
| 4 | best_party | 7 | paired | -0.07526 | -0.05394 |
| 4 | cost_aware | 7 | paired | -0.07526 | -0.05394 |
| 4 | diversity_selection | 7 | paired | -0.07526 | -0.05394 |
| 4 | dynamic_selection | 7 | paired | -0.18549 | -0.11562 |
| 4 | equal_weights | 7 | paired | -0.49100 | -0.27455 |
| 4 | exhaustive_selection | 7 | paired | -0.07526 | -0.05394 |
| 4 | forward_selection | 7 | paired | -0.07526 | -0.05394 |
| 4 | learned_weights | 7 | paired | -0.07422 | -0.05367 |
| 4 | stacking | 7 | paired | -0.06896 | -0.04970 |
| 4 | threshold | 7 | paired | -0.07526 | -0.05394 |
| 4 | top_k | 7 | paired | -0.07526 | -0.05394 |
| 5 | backward_elimination | 1 | paired | -0.03645 | -0.04056 |
| 5 | best_party | 1 | paired | -0.03645 | -0.04056 |
| 5 | cost_aware | 1 | paired | -0.03645 | -0.04056 |
| 5 | diversity_selection | 1 | paired | -0.03645 | -0.04056 |
| 5 | dynamic_selection | 1 | paired | -0.07816 | -0.05700 |
| 5 | equal_weights | 1 | paired | -0.43990 | -0.16576 |
| 5 | exhaustive_selection | 1 | paired | -0.03645 | -0.04056 |
| 5 | forward_selection | 1 | paired | -0.03645 | -0.04056 |
| 5 | learned_weights | 1 | paired | -0.03656 | -0.04031 |
| 5 | stacking | 1 | paired | -0.02178 | -0.03435 |
| 5 | threshold | 1 | paired | -0.03645 | -0.04056 |
| 5 | top_k | 1 | paired | -0.03645 | -0.04056 |
| 6 | – | 1 | paired | -0.63686 | -0.44351 |
| 8 | – | 2 | paired | -0.63093 | -0.44748 |
| 9 | – | 7 | paired | -0.75144 | -0.43048 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.47431 | -0.23182 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10912 | -0.08877 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.67308 | -0.44049 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12590 | -0.09871 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12938 | -0.10290 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19700 | -0.12914 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.9066 | 393.6466 | – | – | – |
| 2 | – | – | 1.5899 | 193.1108 | – | – | – |
| 3 | – | – | 6.5376 | – | backward_elimination 567.8461, best_party 580.5840, cost_aware 587.1604, diversity_selection 592.1311, dynamic_selection 3600.7051, equal_weights 3560.1994, exhaustive_selection 593.4830, forward_selection 583.6008, learned_weights 3624.1223, stacking 3603.4999, threshold 581.1667, top_k 585.1276 | 20455424 | – |
| 4 | – | – | 12.6865 | – | backward_elimination 246.4374, best_party 247.1593, cost_aware 244.7077, diversity_selection 249.7389, dynamic_selection 3419.1394, equal_weights 3414.5963, exhaustive_selection 243.0002, forward_selection 243.2462, learned_weights 3429.0048, stacking 3381.4832, threshold 240.4605, top_k 241.9140 | 18923520 | – |
| 5 | – | – | 10.6772 | – | backward_elimination 779.1626, best_party 791.1586, cost_aware 781.9788, diversity_selection 783.4157, dynamic_selection 3719.7193, equal_weights 3288.4578, exhaustive_selection 1119.5746, forward_selection 1304.7906, learned_weights 4637.7696, stacking 4348.9628, threshold 854.5843, top_k 838.2936 | 18960384 | – |
| 6 | – | – | 0.4913 | 814.4106 | – | 16400384 | – |
| 7 | – | – | 2.3925 | 438.5567 | – | – | – |
| 8 | – | – | 0.6329 | 731.1532 | – | 16392192 | – |
| 9 | – | – | 0.2159 | 738.9425 | – | 15749120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
