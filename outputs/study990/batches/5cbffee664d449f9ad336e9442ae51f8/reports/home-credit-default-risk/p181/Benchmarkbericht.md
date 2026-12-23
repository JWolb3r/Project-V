# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49517 | 0.91360 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50150 | 0.91319 |
| 3 | home-credit-default-risk | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50150 | 0.91319 |
| 3 | home-credit-default-risk | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50150 | 0.91319 |
| 3 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50150 | 0.91319 |
| 3 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47974 | 0.91917 |
| 3 | home-credit-default-risk | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48049 | 0.91900 |
| 3 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50150 | 0.91319 |
| 3 | home-credit-default-risk | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50150 | 0.91319 |
| 3 | home-credit-default-risk | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48447 | 0.91851 |
| 3 | home-credit-default-risk | knn | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48049 | 0.91900 |
| 3 | home-credit-default-risk | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50150 | 0.91319 |
| 4 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50231 | 0.91344 |
| 4 | home-credit-default-risk | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50231 | 0.91344 |
| 4 | home-credit-default-risk | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50231 | 0.91344 |
| 4 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50231 | 0.91344 |
| 4 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48035 | 0.91919 |
| 4 | home-credit-default-risk | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48069 | 0.91898 |
| 4 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50231 | 0.91344 |
| 4 | home-credit-default-risk | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50231 | 0.91344 |
| 4 | home-credit-default-risk | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48501 | 0.91839 |
| 4 | home-credit-default-risk | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48069 | 0.91898 |
| 4 | home-credit-default-risk | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50231 | 0.91344 |
| 5 | home-credit-default-risk | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 6 | home-credit-default-risk | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50096 | 0.91282 |
| 7 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 7 | home-credit-default-risk | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 7 | home-credit-default-risk | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 7 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 7 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47954 | 0.91916 |
| 7 | home-credit-default-risk | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48050 | 0.91903 |
| 7 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 7 | home-credit-default-risk | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 7 | home-credit-default-risk | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48338 | 0.91817 |
| 7 | home-credit-default-risk | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48050 | 0.91903 |
| 7 | home-credit-default-risk | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49923 | 0.91275 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00310 | +0.00039 |
| 3 | backward_elimination | 2 | paired | +0.00323 | -0.00002 |
| 3 | best_party | 2 | paired | +0.00323 | -0.00002 |
| 3 | cost_aware | 2 | paired | +0.00323 | -0.00002 |
| 3 | diversity_selection | 2 | paired | +0.00323 | -0.00002 |
| 3 | dynamic_selection | 2 | paired | -0.01853 | +0.00597 |
| 3 | equal_weights | 2 | paired | -0.01778 | +0.00579 |
| 3 | exhaustive_selection | 2 | paired | +0.00323 | -0.00002 |
| 3 | forward_selection | 2 | paired | +0.00323 | -0.00002 |
| 3 | learned_weights | 2 | paired | -0.01380 | +0.00530 |
| 3 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 3 | threshold | 2 | paired | -0.01778 | +0.00579 |
| 3 | top_k | 2 | paired | +0.00323 | -0.00002 |
| 4 | backward_elimination | 9 | paired | +0.00288 | -0.00002 |
| 4 | best_party | 9 | paired | +0.00288 | -0.00002 |
| 4 | cost_aware | 9 | paired | +0.00288 | -0.00002 |
| 4 | diversity_selection | 9 | paired | +0.00288 | -0.00002 |
| 4 | dynamic_selection | 9 | paired | -0.01907 | +0.00574 |
| 4 | equal_weights | 9 | paired | -0.01874 | +0.00553 |
| 4 | exhaustive_selection | 9 | paired | +0.00288 | -0.00002 |
| 4 | forward_selection | 9 | paired | +0.00288 | -0.00002 |
| 4 | learned_weights | 9 | paired | -0.01441 | +0.00494 |
| 4 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 4 | threshold | 9 | paired | -0.01874 | +0.00553 |
| 4 | top_k | 9 | paired | +0.00288 | -0.00002 |
| 5 | – | 8 | paired | -0.00167 | -0.00059 |
| 6 | – | 9 | paired | +0.00154 | -0.00063 |
| 7 | backward_elimination | 8 | paired | -0.00167 | -0.00059 |
| 7 | best_party | 8 | paired | -0.00167 | -0.00059 |
| 7 | cost_aware | 8 | paired | -0.00167 | -0.00059 |
| 7 | diversity_selection | 8 | paired | -0.00167 | -0.00059 |
| 7 | dynamic_selection | 8 | paired | -0.02136 | +0.00582 |
| 7 | equal_weights | 8 | paired | -0.02040 | +0.00569 |
| 7 | exhaustive_selection | 8 | paired | -0.00167 | -0.00059 |
| 7 | forward_selection | 8 | paired | -0.00167 | -0.00059 |
| 7 | learned_weights | 8 | paired | -0.01752 | +0.00483 |
| 7 | stacking | 8 | paired | -0.02193 | +0.00593 |
| 7 | threshold | 8 | paired | -0.02040 | +0.00569 |
| 7 | top_k | 8 | paired | -0.00167 | -0.00059 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01897 | +0.00567 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00148 | -0.00021 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00148 | -0.00021 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00148 | -0.00021 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01965 | +0.00584 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00148 | -0.00021 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00148 | -0.00021 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01524 | +0.00502 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01897 | +0.00567 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00148 | -0.00021 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00108 | -0.00028 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00148 | -0.00021 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7779 | 143.4308 | – | 6918144 | – |
| 2 | – | – | 5.8618 | 264.7875 | – | – | – |
| 3 | – | – | 4.7725 | – | backward_elimination 144.1095, best_party 137.0529, cost_aware 148.4801, diversity_selection 144.2798, dynamic_selection 295.6348, equal_weights 285.5857, exhaustive_selection 141.0531, forward_selection 153.0122, learned_weights 292.9315, stacking 297.9677, threshold 286.6832, top_k 144.7084 | 35184640 | – |
| 4 | – | – | 5.7719 | – | backward_elimination 140.9908, best_party 142.0890, cost_aware 136.9570, diversity_selection 145.5881, dynamic_selection 278.1503, equal_weights 278.1816, exhaustive_selection 147.3062, forward_selection 139.5157, learned_weights 280.8928, stacking 285.8470, threshold 271.8141, top_k 143.3522 | 24367104 | – |
| 5 | – | – | 0.8719 | 145.9613 | – | 7372800 | – |
| 6 | – | – | 1.0255 | 158.8890 | – | 7622656 | – |
| 7 | – | – | 4.5832 | – | backward_elimination 150.3693, best_party 145.9581, cost_aware 145.4267, diversity_selection 142.3716, dynamic_selection 291.4231, equal_weights 301.9040, exhaustive_selection 145.8490, forward_selection 145.9674, learned_weights 295.7785, stacking 274.0409, threshold 285.0761, top_k 139.3483 | 15257600 | – |
| 8 | – | – | 6.0663 | 261.1051 | – | – | – |
| 9 | – | – | 6.5856 | 266.9013 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
