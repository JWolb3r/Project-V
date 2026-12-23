# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86546 | 0.87409 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.85162 | 0.86069 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.85162 | 0.86069 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86546 | 0.87409 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88830 | 0.89772 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86546 | 0.87409 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86546 | 0.87409 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86546 | 0.87409 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86196 | 0.87094 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87864 | 0.88794 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86546 | 0.87409 |
| 1 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86546 | 0.87409 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87240 | 0.88138 |
| 4 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87500 | 0.88509 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86452 | 0.87306 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87283 | 0.88186 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87283 | 0.88186 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86452 | 0.87306 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88521 | 0.89445 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86452 | 0.87306 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86452 | 0.87306 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86452 | 0.87306 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87459 | 0.88348 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88120 | 0.89025 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86452 | 0.87306 |
| 5 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86452 | 0.87306 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87283 | 0.88186 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86500 | 0.87348 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87240 | 0.88138 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87240 | 0.88138 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86500 | 0.87348 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88625 | 0.89537 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86500 | 0.87348 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86500 | 0.87348 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86500 | 0.87348 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87611 | 0.88489 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88313 | 0.89206 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86500 | 0.87348 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86500 | 0.87348 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00043 | -0.00090 |
| 1 | best_party | 9 | paired | -0.01427 | -0.01429 |
| 1 | cost_aware | 9 | paired | -0.01427 | -0.01429 |
| 1 | diversity_selection | 9 | paired | -0.00043 | -0.00090 |
| 1 | dynamic_selection | 9 | paired | +0.02241 | +0.02273 |
| 1 | equal_weights | 9 | paired | -0.00043 | -0.00090 |
| 1 | exhaustive_selection | 9 | paired | -0.00043 | -0.00090 |
| 1 | forward_selection | 9 | paired | -0.00043 | -0.00090 |
| 1 | learned_weights | 9 | paired | -0.00393 | -0.00404 |
| 1 | stacking | 9 | paired | +0.01275 | +0.01296 |
| 1 | threshold | 9 | paired | -0.00043 | -0.00090 |
| 1 | top_k | 9 | paired | -0.00043 | -0.00090 |
| 3 | – | 6 | paired | +0.00674 | +0.00660 |
| 4 | – | 9 | paired | +0.00911 | +0.01011 |
| 5 | backward_elimination | 2 | paired | -0.00058 | -0.00115 |
| 5 | best_party | 2 | paired | +0.00773 | +0.00765 |
| 5 | cost_aware | 2 | paired | +0.00773 | +0.00765 |
| 5 | diversity_selection | 2 | paired | -0.00058 | -0.00115 |
| 5 | dynamic_selection | 2 | paired | +0.02011 | +0.02024 |
| 5 | equal_weights | 2 | paired | -0.00058 | -0.00115 |
| 5 | exhaustive_selection | 2 | paired | -0.00058 | -0.00115 |
| 5 | forward_selection | 2 | paired | -0.00058 | -0.00115 |
| 5 | learned_weights | 2 | paired | +0.00950 | +0.00927 |
| 5 | stacking | 2 | paired | +0.01610 | +0.01604 |
| 5 | threshold | 2 | paired | -0.00058 | -0.00115 |
| 5 | top_k | 2 | paired | -0.00058 | -0.00115 |
| 7 | – | 2 | paired | +0.00773 | +0.00765 |
| 8 | backward_elimination | 6 | paired | -0.00066 | -0.00130 |
| 8 | best_party | 6 | paired | +0.00674 | +0.00660 |
| 8 | cost_aware | 6 | paired | +0.00674 | +0.00660 |
| 8 | diversity_selection | 6 | paired | -0.00066 | -0.00130 |
| 8 | dynamic_selection | 6 | paired | +0.02059 | +0.02059 |
| 8 | equal_weights | 6 | paired | -0.00066 | -0.00130 |
| 8 | exhaustive_selection | 6 | paired | -0.00066 | -0.00130 |
| 8 | forward_selection | 6 | paired | -0.00066 | -0.00130 |
| 8 | learned_weights | 6 | paired | +0.01045 | +0.01012 |
| 8 | stacking | 6 | paired | +0.01747 | +0.01729 |
| 8 | threshold | 6 | paired | -0.00066 | -0.00130 |
| 8 | top_k | 6 | paired | -0.00066 | -0.00130 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00055 | -0.00112 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00534 | +0.00512 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00006 | -0.00001 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00055 | -0.00112 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00055 | -0.00112 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00055 | -0.00112 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00055 | -0.00112 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00055 | -0.00112 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02104 | +0.02119 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00786 | +0.00812 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00006 | -0.00001 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00055 | -0.00112 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01544 | +0.01543 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9911 | – | backward_elimination 247.0989, best_party 70.5759, cost_aware 63.6340, diversity_selection 254.0454, dynamic_selection 241.4423, equal_weights 247.1356, exhaustive_selection 248.5490, forward_selection 237.1216, learned_weights 252.4978, stacking 233.9901, threshold 237.3947, top_k 246.3205 | 23650304 | – |
| 2 | – | – | 0.5375 | 191.8138 | – | – | – |
| 3 | – | – | 0.2897 | 170.4635 | – | 3203072 | – |
| 4 | – | – | 0.3068 | 172.9152 | – | 3448832 | – |
| 5 | – | – | 0.9556 | – | backward_elimination 237.6548, best_party 168.9395, cost_aware 166.2756, diversity_selection 222.4381, dynamic_selection 247.6465, equal_weights 238.1558, exhaustive_selection 240.0842, forward_selection 223.9193, learned_weights 220.1686, stacking 251.0061, threshold 240.2813, top_k 241.3557 | 24657920 | – |
| 6 | – | – | 0.4110 | 189.4368 | – | – | – |
| 7 | – | – | 0.2558 | 181.6970 | – | 3063808 | – |
| 8 | – | – | 0.8806 | – | backward_elimination 245.2759, best_party 172.1921, cost_aware 170.2284, diversity_selection 240.8971, dynamic_selection 236.4593, equal_weights 244.7558, exhaustive_selection 238.8530, forward_selection 254.5872, learned_weights 226.2942, stacking 240.5595, threshold 228.4223, top_k 238.8882 | 25530368 | – |
| 9 | – | – | 0.5468 | 213.5402 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
