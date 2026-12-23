# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38554 | 0.72390 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44284 | 0.73175 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44284 | 0.73175 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44284 | 0.73175 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32025 | 0.68840 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35031 | 0.71093 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44284 | 0.73175 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44284 | 0.73175 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41821 | 0.74301 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42167 | 0.75069 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42093 | 0.74112 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44284 | 0.73175 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30114 | 0.65157 |
| 4 | unsw-nb15-multiclass | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34911 | 0.65385 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39670 | 0.71521 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34911 | 0.65385 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39670 | 0.71521 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39670 | 0.71521 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34252 | 0.68524 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38808 | 0.71918 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39670 | 0.71521 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39670 | 0.71521 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39852 | 0.71802 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42715 | 0.74963 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39879 | 0.71530 |
| 5 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39887 | 0.72531 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33486 | 0.69130 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37592 | 0.72329 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46694 | 0.75050 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42706 | 0.75334 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48142 | 0.74927 |
| 7 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30151 | 0.64910 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00113 | +0.00506 |
| 1 | best_party | 7 | paired | +0.05617 | +0.01291 |
| 1 | cost_aware | 7 | paired | +0.05617 | +0.01291 |
| 1 | diversity_selection | 7 | paired | +0.05617 | +0.01291 |
| 1 | dynamic_selection | 7 | paired | -0.06642 | -0.03043 |
| 1 | equal_weights | 7 | paired | -0.03636 | -0.00790 |
| 1 | exhaustive_selection | 7 | paired | +0.05617 | +0.01291 |
| 1 | forward_selection | 7 | paired | +0.05617 | +0.01291 |
| 1 | learned_weights | 7 | paired | +0.03154 | +0.02418 |
| 1 | stacking | 7 | paired | +0.03499 | +0.03186 |
| 1 | threshold | 7 | paired | +0.03426 | +0.02228 |
| 1 | top_k | 7 | paired | +0.05617 | +0.01291 |
| 3 | – | 7 | paired | -0.08553 | -0.06726 |
| 4 | – | 2 | paired | -0.04218 | -0.06495 |
| 5 | backward_elimination | 2 | paired | +0.00541 | -0.00359 |
| 5 | best_party | 2 | paired | -0.04218 | -0.06495 |
| 5 | cost_aware | 2 | paired | +0.00541 | -0.00359 |
| 5 | diversity_selection | 2 | paired | +0.00541 | -0.00359 |
| 5 | dynamic_selection | 2 | paired | -0.04877 | -0.03356 |
| 5 | equal_weights | 2 | paired | -0.00322 | +0.00038 |
| 5 | exhaustive_selection | 2 | paired | +0.00541 | -0.00359 |
| 5 | forward_selection | 2 | paired | +0.00541 | -0.00359 |
| 5 | learned_weights | 2 | paired | +0.00723 | -0.00078 |
| 5 | stacking | 2 | paired | +0.03586 | +0.03083 |
| 5 | threshold | 2 | paired | +0.00750 | -0.00350 |
| 5 | top_k | 2 | paired | +0.00758 | +0.00651 |
| 6 | backward_elimination | 8 | paired | +0.09687 | +0.03100 |
| 6 | best_party | 8 | paired | +0.09687 | +0.03100 |
| 6 | cost_aware | 8 | paired | +0.09687 | +0.03100 |
| 6 | diversity_selection | 8 | paired | +0.09687 | +0.03100 |
| 6 | dynamic_selection | 8 | paired | -0.04969 | -0.02696 |
| 6 | equal_weights | 8 | paired | -0.00863 | +0.00502 |
| 6 | exhaustive_selection | 8 | paired | +0.09687 | +0.03100 |
| 6 | forward_selection | 8 | paired | +0.09687 | +0.03100 |
| 6 | learned_weights | 8 | paired | +0.08239 | +0.03224 |
| 6 | stacking | 8 | paired | +0.04251 | +0.03508 |
| 6 | threshold | 8 | paired | +0.09687 | +0.03100 |
| 6 | top_k | 8 | paired | +0.09687 | +0.03100 |
| 9 | – | 8 | paired | -0.08304 | -0.06917 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03779 | +0.03259 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05354 | +0.01681 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05282 | +0.01344 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05282 | +0.01344 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03695 | -0.00701 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04621 | +0.01660 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03372 | +0.01082 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04039 | +0.01855 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05282 | +0.01344 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01607 | -0.00083 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05496 | -0.03032 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05282 | +0.01344 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07025 | -0.06713 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5402 | – | backward_elimination 332.5952, best_party 8.1644, cost_aware 8.2570, diversity_selection 9.3926, dynamic_selection 435.7325, equal_weights 457.6385, exhaustive_selection 4.9812, forward_selection 3.4232, learned_weights 345.5544, stacking 349.2740, threshold 221.5684, top_k 10.2511 | 27009024 | – |
| 2 | – | – | 1.1546 | 270.0367 | – | – | – |
| 3 | – | – | 0.1517 | 17.9851 | – | 3940352 | – |
| 4 | – | – | 0.1344 | 13.2707 | – | 2736128 | – |
| 5 | – | – | 3.0906 | – | backward_elimination 327.3898, best_party 19.1377, cost_aware 320.5763, diversity_selection 303.2291, dynamic_selection 327.4059, equal_weights 318.3026, exhaustive_selection 286.5325, forward_selection 288.2180, learned_weights 316.7631, stacking 321.1019, threshold 91.0407, top_k 301.9810 | 24936448 | – |
| 6 | – | – | 2.3939 | – | backward_elimination 217.1386, best_party 218.0422, cost_aware 217.3002, diversity_selection 213.9770, dynamic_selection 323.4812, equal_weights 322.8082, exhaustive_selection 216.0418, forward_selection 227.7367, learned_weights 323.9140, stacking 320.2980, threshold 214.8879, top_k 216.5072 | 24150016 | – |
| 7 | – | – | 0.6295 | 269.3507 | – | – | – |
| 8 | – | – | 1.1316 | 281.7655 | – | – | – |
| 9 | – | – | 0.1328 | 14.2572 | – | 3502080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
