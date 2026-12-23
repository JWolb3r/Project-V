# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28875 | 0.55742 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28875 | 0.55742 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28875 | 0.55742 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28875 | 0.55742 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25299 | 0.54884 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26216 | 0.55200 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28875 | 0.55742 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28875 | 0.55742 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27554 | 0.55554 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38374 | 0.58609 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26216 | 0.55200 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28875 | 0.55742 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26113 | 0.54903 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27028 | 0.55197 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38948 | 0.58955 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.31860 | 0.56728 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26946 | 0.54751 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.24216 | 0.54578 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26253 | 0.55224 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32884 | 0.57233 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38347 | 0.58620 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33151 | 0.57169 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27579 | 0.55426 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | +0.01847 | +0.00168 |
| 4 | backward_elimination | 1 | paired | -0.00690 | -0.00399 |
| 4 | best_party | 1 | paired | -0.00690 | -0.00399 |
| 4 | cost_aware | 1 | paired | -0.00690 | -0.00399 |
| 4 | diversity_selection | 1 | paired | -0.00690 | -0.00399 |
| 4 | dynamic_selection | 1 | paired | -0.04266 | -0.01256 |
| 4 | equal_weights | 1 | paired | -0.03349 | -0.00941 |
| 4 | exhaustive_selection | 1 | paired | -0.00690 | -0.00399 |
| 4 | forward_selection | 1 | paired | -0.00690 | -0.00399 |
| 4 | learned_weights | 1 | paired | -0.02011 | -0.00586 |
| 4 | stacking | 1 | paired | +0.08809 | +0.02468 |
| 4 | threshold | 1 | paired | -0.03349 | -0.00941 |
| 4 | top_k | 1 | paired | -0.00690 | -0.00399 |
| 5 | backward_elimination | 8 | paired | +0.01234 | +0.00294 |
| 5 | best_party | 8 | paired | +0.01234 | +0.00294 |
| 5 | cost_aware | 8 | paired | +0.01234 | +0.00294 |
| 5 | diversity_selection | 8 | paired | +0.01234 | +0.00294 |
| 5 | dynamic_selection | 8 | paired | -0.04513 | -0.01532 |
| 5 | equal_weights | 8 | paired | -0.03598 | -0.01238 |
| 5 | exhaustive_selection | 8 | paired | +0.01234 | +0.00294 |
| 5 | forward_selection | 8 | paired | +0.01234 | +0.00294 |
| 5 | learned_weights | 8 | paired | +0.01234 | +0.00294 |
| 5 | stacking | 8 | paired | +0.08322 | +0.02520 |
| 5 | threshold | 8 | paired | +0.01234 | +0.00294 |
| 5 | top_k | 8 | paired | +0.01234 | +0.00294 |
| 6 | – | 8 | paired | -0.03680 | -0.01683 |
| 7 | backward_elimination | 2 | paired | +0.01847 | +0.00168 |
| 7 | best_party | 2 | paired | +0.01847 | +0.00168 |
| 7 | cost_aware | 2 | paired | +0.01847 | +0.00168 |
| 7 | diversity_selection | 2 | paired | +0.01847 | +0.00168 |
| 7 | dynamic_selection | 2 | paired | -0.07088 | -0.02423 |
| 7 | equal_weights | 2 | paired | -0.05051 | -0.01777 |
| 7 | exhaustive_selection | 2 | paired | +0.01847 | +0.00168 |
| 7 | forward_selection | 2 | paired | +0.01847 | +0.00168 |
| 7 | learned_weights | 2 | paired | +0.01580 | +0.00232 |
| 7 | stacking | 2 | paired | +0.07043 | +0.01619 |
| 7 | threshold | 2 | paired | +0.01847 | +0.00168 |
| 7 | top_k | 2 | paired | +0.01847 | +0.00168 |
| 9 | – | 1 | paired | -0.01986 | -0.00714 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00797 | +0.00021 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05289 | -0.01737 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00797 | +0.00021 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00797 | +0.00021 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00089 | -0.00160 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00797 | +0.00021 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00797 | +0.00021 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00797 | +0.00021 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00268 | -0.00020 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08058 | +0.02202 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01273 | -0.00743 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00797 | +0.00021 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04000 | -0.01319 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.9984 | 0.8012 | – | – | – |
| 2 | – | – | 15.9986 | 0.8189 | – | – | – |
| 3 | – | – | 0.1180 | 0.5216 | – | 12922880 | – |
| 4 | – | – | 14.8710 | – | backward_elimination 0.4812, best_party 0.4409, cost_aware 0.4528, diversity_selection 0.4598, dynamic_selection 0.9283, equal_weights 1.0385, exhaustive_selection 0.4571, forward_selection 0.4606, learned_weights 0.9135, stacking 0.8720, threshold 0.9457, top_k 0.4483 | 91168768 | – |
| 5 | – | – | 18.6921 | – | backward_elimination 0.4061, best_party 0.4438, cost_aware 0.5084, diversity_selection 0.4488, dynamic_selection 1.0933, equal_weights 0.9556, exhaustive_selection 0.4385, forward_selection 0.4472, learned_weights 0.9683, stacking 1.0666, threshold 0.4509, top_k 0.4534 | 97361920 | – |
| 6 | – | – | 0.1632 | 0.5566 | – | 14028800 | – |
| 7 | – | – | 16.3283 | – | backward_elimination 0.4683, best_party 0.5714, cost_aware 0.4659, diversity_selection 0.5101, dynamic_selection 1.0731, equal_weights 0.9439, exhaustive_selection 0.4593, forward_selection 0.4840, learned_weights 0.9681, stacking 0.8964, threshold 0.4299, top_k 0.4317 | 91541504 | – |
| 8 | – | – | 17.1069 | 0.8632 | – | – | – |
| 9 | – | – | 0.1028 | 0.5055 | – | 13721600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
