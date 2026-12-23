# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 1 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 1 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 1 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 1 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46984 | 0.88289 |
| 1 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48306 | 0.88400 |
| 1 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 1 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 1 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53317 | 0.88909 |
| 1 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61735 | 0.89262 |
| 1 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59316 | 0.89406 |
| 1 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 2 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 3 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 4 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 4 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 4 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 4 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 4 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48858 | 0.88444 |
| 4 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51138 | 0.88599 |
| 4 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 4 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 4 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52104 | 0.88732 |
| 4 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61437 | 0.89063 |
| 4 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57056 | 0.89030 |
| 4 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60935 | 0.89163 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60191 | 0.89174 |
| 6 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60191 | 0.89174 |
| 6 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60191 | 0.89174 |
| 6 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60191 | 0.89174 |
| 6 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 6 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47750 | 0.88367 |
| 6 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60191 | 0.89174 |
| 6 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60191 | 0.89174 |
| 6 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49591 | 0.88522 |
| 6 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61119 | 0.89141 |
| 6 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58284 | 0.89185 |
| 6 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60191 | 0.89174 |
| 7 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58598 | 0.89085 |
| 8 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60962 | 0.89141 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.03483 | -0.00299 |
| 1 | best_party | 9 | paired | -0.03483 | -0.00299 |
| 1 | cost_aware | 9 | paired | -0.03483 | -0.00299 |
| 1 | diversity_selection | 9 | paired | -0.03483 | -0.00299 |
| 1 | dynamic_selection | 9 | paired | -0.17461 | -0.01150 |
| 1 | equal_weights | 9 | paired | -0.16139 | -0.01039 |
| 1 | exhaustive_selection | 9 | paired | -0.03483 | -0.00299 |
| 1 | forward_selection | 9 | paired | -0.03483 | -0.00299 |
| 1 | learned_weights | 9 | paired | -0.11128 | -0.00531 |
| 1 | stacking | 9 | paired | -0.02710 | -0.00177 |
| 1 | threshold | 9 | paired | -0.05128 | -0.00033 |
| 1 | top_k | 9 | paired | -0.03483 | -0.00299 |
| 2 | – | 3 | paired | -0.03581 | -0.00199 |
| 4 | backward_elimination | 3 | paired | -0.03581 | -0.00199 |
| 4 | best_party | 3 | paired | -0.03581 | -0.00199 |
| 4 | cost_aware | 3 | paired | -0.03581 | -0.00199 |
| 4 | diversity_selection | 3 | paired | -0.03581 | -0.00199 |
| 4 | dynamic_selection | 3 | paired | -0.15658 | -0.00918 |
| 4 | equal_weights | 3 | paired | -0.13378 | -0.00763 |
| 4 | exhaustive_selection | 3 | paired | -0.03581 | -0.00199 |
| 4 | forward_selection | 3 | paired | -0.03581 | -0.00199 |
| 4 | learned_weights | 3 | paired | -0.12412 | -0.00630 |
| 4 | stacking | 3 | paired | -0.03079 | -0.00299 |
| 4 | threshold | 3 | paired | -0.07460 | -0.00332 |
| 4 | top_k | 3 | paired | -0.03581 | -0.00199 |
| 6 | backward_elimination | 5 | paired | -0.02597 | +0.00088 |
| 6 | best_party | 5 | paired | -0.02597 | +0.00088 |
| 6 | cost_aware | 5 | paired | -0.02597 | +0.00088 |
| 6 | diversity_selection | 5 | paired | -0.02597 | +0.00088 |
| 6 | dynamic_selection | 5 | paired | -0.15895 | -0.00785 |
| 6 | equal_weights | 5 | paired | -0.15038 | -0.00719 |
| 6 | exhaustive_selection | 5 | paired | -0.02597 | +0.00088 |
| 6 | forward_selection | 5 | paired | -0.02597 | +0.00088 |
| 6 | learned_weights | 5 | paired | -0.13197 | -0.00564 |
| 6 | stacking | 5 | paired | -0.01669 | +0.00055 |
| 6 | threshold | 5 | paired | -0.04504 | +0.00100 |
| 6 | top_k | 5 | paired | -0.02597 | +0.00088 |
| 7 | – | 5 | paired | -0.04190 | +0.00000 |
| 8 | – | 9 | paired | -0.03483 | -0.00299 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05697 | -0.00088 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.16338 | -0.00951 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03220 | -0.00136 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03220 | -0.00136 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03220 | -0.00136 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03751 | -0.00166 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03220 | -0.00136 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02486 | -0.00140 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.12246 | -0.00575 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03220 | -0.00136 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03220 | -0.00136 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03220 | -0.00136 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14851 | -0.00840 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7807 | – | backward_elimination 0.0368, best_party 0.0493, cost_aware 0.0484, diversity_selection 0.0527, dynamic_selection 0.2669, equal_weights 0.2309, exhaustive_selection 0.0427, forward_selection 0.0453, learned_weights 0.2428, stacking 0.2119, threshold 0.0742, top_k 0.0458 | 5197824 | – |
| 2 | – | – | 0.0159 | 0.0427 | – | 647168 | – |
| 3 | – | – | 0.4246 | 0.0557 | – | – | – |
| 4 | – | – | 0.8390 | – | backward_elimination 0.0559, best_party 0.0496, cost_aware 0.0775, diversity_selection 0.0858, dynamic_selection 0.2155, equal_weights 0.1972, exhaustive_selection 0.0403, forward_selection 0.0443, learned_weights 0.2630, stacking 0.2112, threshold 0.1218, top_k 0.0400 | 5648384 | – |
| 5 | – | – | 1.3666 | 0.0794 | – | – | – |
| 6 | – | – | 0.9429 | – | backward_elimination 0.0997, best_party 0.1011, cost_aware 0.0808, diversity_selection 0.0430, dynamic_selection 0.1794, equal_weights 0.2291, exhaustive_selection 0.0596, forward_selection 0.0506, learned_weights 0.3577, stacking 0.2215, threshold 0.0686, top_k 0.0858 | 5709824 | – |
| 7 | – | – | 0.0160 | 0.0417 | – | 524288 | – |
| 8 | – | – | 0.0316 | 0.0507 | – | 36864 | – |
| 9 | – | – | 0.4089 | 0.0514 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
