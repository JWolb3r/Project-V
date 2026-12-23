# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81978 | 0.98706 |
| 4 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81671 | 0.98631 |
| 4 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81671 | 0.98631 |
| 4 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81671 | 0.98631 |
| 4 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77961 | 0.98538 |
| 4 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81978 | 0.98706 |
| 4 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82446 | 0.98725 |
| 4 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81671 | 0.98631 |
| 4 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82444 | 0.98731 |
| 4 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85517 | 0.98875 |
| 4 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81978 | 0.98706 |
| 4 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81978 | 0.98706 |
| 5 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80634 | 0.98538 |
| 6 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83920 | 0.98762 |
| 7 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83355 | 0.98775 |
| 7 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82675 | 0.98681 |
| 7 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82675 | 0.98681 |
| 7 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82675 | 0.98681 |
| 7 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79390 | 0.98587 |
| 7 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83355 | 0.98775 |
| 7 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83463 | 0.98775 |
| 7 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82675 | 0.98681 |
| 7 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83409 | 0.98775 |
| 7 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86830 | 0.98944 |
| 7 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83355 | 0.98775 |
| 7 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83463 | 0.98775 |
| 8 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82442 | 0.98744 |
| 8 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84359 | 0.98800 |
| 8 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84359 | 0.98800 |
| 8 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83416 | 0.98787 |
| 8 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80105 | 0.98644 |
| 8 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82442 | 0.98744 |
| 8 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83416 | 0.98787 |
| 8 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83416 | 0.98787 |
| 8 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82791 | 0.98769 |
| 8 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86909 | 0.98931 |
| 8 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82442 | 0.98744 |
| 8 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83136 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78027 | 0.98444 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | backward_elimination | 2 | paired | -0.01591 | -0.00069 |
| 4 | best_party | 2 | paired | -0.01899 | -0.00144 |
| 4 | cost_aware | 2 | paired | -0.01899 | -0.00144 |
| 4 | diversity_selection | 2 | paired | -0.01899 | -0.00144 |
| 4 | dynamic_selection | 2 | paired | -0.05608 | -0.00238 |
| 4 | equal_weights | 2 | paired | -0.01591 | -0.00069 |
| 4 | exhaustive_selection | 2 | paired | -0.01124 | -0.00050 |
| 4 | forward_selection | 2 | paired | -0.01899 | -0.00144 |
| 4 | learned_weights | 2 | paired | -0.01125 | -0.00044 |
| 4 | stacking | 2 | paired | +0.01948 | +0.00100 |
| 4 | threshold | 2 | paired | -0.01591 | -0.00069 |
| 4 | top_k | 2 | paired | -0.01591 | -0.00069 |
| 5 | – | 1 | paired | -0.02579 | -0.00162 |
| 6 | – | 2 | paired | +0.00351 | -0.00013 |
| 7 | backward_elimination | 1 | paired | +0.00142 | +0.00075 |
| 7 | best_party | 1 | paired | -0.00538 | -0.00019 |
| 7 | cost_aware | 1 | paired | -0.00538 | -0.00019 |
| 7 | diversity_selection | 1 | paired | -0.00538 | -0.00019 |
| 7 | dynamic_selection | 1 | paired | -0.03823 | -0.00113 |
| 7 | equal_weights | 1 | paired | +0.00142 | +0.00075 |
| 7 | exhaustive_selection | 1 | paired | +0.00250 | +0.00075 |
| 7 | forward_selection | 1 | paired | -0.00538 | -0.00019 |
| 7 | learned_weights | 1 | paired | +0.00196 | +0.00075 |
| 7 | stacking | 1 | paired | +0.03617 | +0.00244 |
| 7 | threshold | 1 | paired | +0.00142 | +0.00075 |
| 7 | top_k | 1 | paired | +0.00250 | +0.00075 |
| 8 | backward_elimination | 3 | paired | -0.00840 | +0.00006 |
| 8 | best_party | 3 | paired | +0.01076 | +0.00062 |
| 8 | cost_aware | 3 | paired | +0.01076 | +0.00062 |
| 8 | diversity_selection | 3 | paired | +0.00134 | +0.00050 |
| 8 | dynamic_selection | 3 | paired | -0.03177 | -0.00094 |
| 8 | equal_weights | 3 | paired | -0.00840 | +0.00006 |
| 8 | exhaustive_selection | 3 | paired | +0.00134 | +0.00050 |
| 8 | forward_selection | 3 | paired | +0.00134 | +0.00050 |
| 8 | learned_weights | 3 | paired | -0.00491 | +0.00031 |
| 8 | stacking | 3 | paired | +0.03626 | +0.00194 |
| 8 | threshold | 3 | paired | -0.00840 | +0.00006 |
| 8 | top_k | 3 | paired | -0.00146 | +0.00044 |
| 9 | – | 3 | paired | -0.05255 | -0.00294 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04203 | -0.00148 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00453 | -0.00033 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00247 | +0.00025 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00473 | +0.00021 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03064 | +0.00179 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00496 | +0.00017 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00763 | +0.00004 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00767 | -0.00038 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02495 | -0.00156 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00767 | -0.00038 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00453 | -0.00033 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00763 | +0.00004 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00763 | +0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1329 | 13.4313 | – | – | – |
| 2 | – | – | 2.6403 | 13.4194 | – | – | – |
| 3 | – | – | 1.2019 | 15.9567 | – | – | – |
| 4 | – | – | 4.3485 | – | backward_elimination 30.6352, best_party 6.3361, cost_aware 4.9795, diversity_selection 6.2079, dynamic_selection 28.6519, equal_weights 28.5660, exhaustive_selection 15.1303, forward_selection 5.7277, learned_weights 25.7991, stacking 30.3153, threshold 29.3165, top_k 33.2366 | 24051712 | – |
| 5 | – | – | 0.1863 | 5.4827 | – | 4718592 | – |
| 6 | – | – | 0.2285 | 6.0241 | – | 4739072 | – |
| 7 | – | – | 133.0072 | – | backward_elimination 24.5562, best_party 8.5797, cost_aware 5.4672, diversity_selection 5.5312, dynamic_selection 29.1051, equal_weights 30.6698, exhaustive_selection 19.2784, forward_selection 4.3799, learned_weights 28.0386, stacking 29.3556, threshold 27.3199, top_k 19.0886 | 22392832 | – |
| 8 | – | – | 3.2635 | – | backward_elimination 29.6701, best_party 6.3059, cost_aware 4.8376, diversity_selection 17.9721, dynamic_selection 29.3854, equal_weights 30.9799, exhaustive_selection 13.8322, forward_selection 11.8279, learned_weights 16.9687, stacking 14.8407, threshold 16.8087, top_k 9.6865 | 23326720 | – |
| 9 | – | – | 0.1109 | 5.1041 | – | 4067328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
