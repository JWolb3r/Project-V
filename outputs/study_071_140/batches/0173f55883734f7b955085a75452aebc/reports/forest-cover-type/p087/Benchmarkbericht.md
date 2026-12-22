# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39536 | 0.62763 |
| 1 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33798 | 0.67416 |
| 1 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39013 | 0.69450 |
| 1 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39013 | 0.69450 |
| 1 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44525 | 0.71711 |
| 1 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30422 | 0.67689 |
| 1 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39536 | 0.62763 |
| 1 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39013 | 0.69450 |
| 1 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35086 | 0.68236 |
| 1 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64493 | 0.75193 |
| 1 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39013 | 0.69450 |
| 1 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39013 | 0.69450 |
| 2 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37697 | 0.61882 |
| 2 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34744 | 0.67550 |
| 2 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36739 | 0.68473 |
| 2 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36739 | 0.68473 |
| 2 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41263 | 0.72056 |
| 2 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30893 | 0.68274 |
| 2 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37697 | 0.61882 |
| 2 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.36739 | 0.68473 |
| 2 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34707 | 0.67781 |
| 2 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64513 | 0.75679 |
| 2 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35031 | 0.69130 |
| 2 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35555 | 0.69839 |
| 3 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25020 | 0.53370 |
| 4 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37623 | 0.68799 |
| 4 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35059 | 0.67521 |
| 4 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37375 | 0.68919 |
| 4 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37623 | 0.68799 |
| 4 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40883 | 0.71675 |
| 4 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30163 | 0.68400 |
| 4 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37623 | 0.68799 |
| 4 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37623 | 0.68799 |
| 4 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34724 | 0.67996 |
| 4 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63958 | 0.75720 |
| 4 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33525 | 0.70573 |
| 4 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35059 | 0.67521 |
| 5 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 6 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27282 | 0.54086 |
| 7 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 9 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34744 | 0.67550 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.25726 | -0.15084 |
| 1 | best_party | 8 | paired | -0.31464 | -0.10431 |
| 1 | cost_aware | 8 | paired | -0.26249 | -0.08397 |
| 1 | diversity_selection | 8 | paired | -0.26249 | -0.08397 |
| 1 | dynamic_selection | 8 | paired | -0.20737 | -0.06136 |
| 1 | equal_weights | 8 | paired | -0.34840 | -0.10157 |
| 1 | exhaustive_selection | 8 | paired | -0.25726 | -0.15084 |
| 1 | forward_selection | 8 | paired | -0.26249 | -0.08397 |
| 1 | learned_weights | 8 | paired | -0.30176 | -0.09611 |
| 1 | stacking | 8 | paired | -0.00769 | -0.02654 |
| 1 | threshold | 8 | paired | -0.26249 | -0.08397 |
| 1 | top_k | 8 | paired | -0.26249 | -0.08397 |
| 2 | backward_elimination | 7 | paired | -0.27352 | -0.16363 |
| 2 | best_party | 7 | paired | -0.30304 | -0.10695 |
| 2 | cost_aware | 7 | paired | -0.28310 | -0.09772 |
| 2 | diversity_selection | 7 | paired | -0.28310 | -0.09772 |
| 2 | dynamic_selection | 7 | paired | -0.23786 | -0.06189 |
| 2 | equal_weights | 7 | paired | -0.34155 | -0.09971 |
| 2 | exhaustive_selection | 7 | paired | -0.27352 | -0.16363 |
| 2 | forward_selection | 7 | paired | -0.28310 | -0.09772 |
| 2 | learned_weights | 7 | paired | -0.30342 | -0.10464 |
| 2 | stacking | 7 | paired | -0.00535 | -0.02566 |
| 2 | threshold | 7 | paired | -0.30017 | -0.09115 |
| 2 | top_k | 7 | paired | -0.29493 | -0.08406 |
| 3 | – | 5 | paired | -0.40014 | -0.25145 |
| 4 | backward_elimination | 5 | paired | -0.27411 | -0.09716 |
| 4 | best_party | 5 | paired | -0.29975 | -0.10994 |
| 4 | cost_aware | 5 | paired | -0.27659 | -0.09595 |
| 4 | diversity_selection | 5 | paired | -0.27411 | -0.09716 |
| 4 | dynamic_selection | 5 | paired | -0.24151 | -0.06840 |
| 4 | equal_weights | 5 | paired | -0.34871 | -0.10114 |
| 4 | exhaustive_selection | 5 | paired | -0.27411 | -0.09716 |
| 4 | forward_selection | 5 | paired | -0.27411 | -0.09716 |
| 4 | learned_weights | 5 | paired | -0.30310 | -0.10519 |
| 4 | stacking | 5 | paired | -0.01076 | -0.02794 |
| 4 | threshold | 5 | paired | -0.31508 | -0.07941 |
| 4 | top_k | 5 | paired | -0.29975 | -0.10994 |
| 6 | – | 8 | paired | -0.37980 | -0.23760 |
| 9 | – | 7 | paired | -0.30304 | -0.10695 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.28572 | -0.09265 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22891 | -0.06388 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.27323 | -0.09295 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.30276 | -0.10198 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.30581 | -0.10707 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.27406 | -0.09254 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.26830 | -0.13721 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.27323 | -0.09295 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00793 | -0.02671 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.29258 | -0.08484 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.26830 | -0.13721 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.34622 | -0.10081 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.36099 | -0.19867 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 82.7443 | – | backward_elimination 1.8138, best_party 0.9340, cost_aware 2.6373, diversity_selection 2.6299, dynamic_selection 4.5884, equal_weights 4.8402, exhaustive_selection 2.0416, forward_selection 2.7077, learned_weights 4.4325, stacking 4.6064, threshold 2.8583, top_k 2.9322 | – | – |
| 2 | – | – | 83.2541 | – | backward_elimination 2.1362, best_party 0.9836, cost_aware 1.9280, diversity_selection 1.6927, dynamic_selection 4.4351, equal_weights 4.2471, exhaustive_selection 2.0649, forward_selection 1.8565, learned_weights 4.4048, stacking 4.1358, threshold 2.3280, top_k 1.5788 | – | – |
| 3 | – | – | 0.0828 | 0.7623 | – | – | – |
| 4 | – | – | 81.5363 | – | backward_elimination 2.3529, best_party 0.7456, cost_aware 1.6183, diversity_selection 2.3621, dynamic_selection 4.0250, equal_weights 4.0036, exhaustive_selection 2.3629, forward_selection 2.4181, learned_weights 4.0367, stacking 4.0603, threshold 1.7796, top_k 0.7431 | – | – |
| 5 | – | – | 29.8447 | 1.0629 | – | – | – |
| 6 | – | – | 0.1225 | 0.8136 | – | – | – |
| 7 | – | – | 29.4391 | 1.0713 | – | – | – |
| 8 | – | – | 30.0774 | 1.0493 | – | – | – |
| 9 | – | – | 0.0800 | 0.9599 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
