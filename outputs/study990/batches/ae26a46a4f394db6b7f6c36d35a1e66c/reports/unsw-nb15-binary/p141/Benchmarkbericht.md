# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 3 | unsw-nb15-binary | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87904 | 0.89109 |
| 4 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89867 | 0.90673 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90249 | 0.91075 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89867 | 0.90673 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89867 | 0.90673 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90354 | 0.91199 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90265 | 0.91112 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89867 | 0.90673 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89867 | 0.90673 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90091 | 0.90903 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90414 | 0.91226 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90265 | 0.91112 |
| 5 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89867 | 0.90673 |
| 6 | unsw-nb15-binary | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90249 | 0.91075 |
| 7 | unsw-nb15-binary | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87379 | 0.88741 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89970 | 0.90823 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89634 | 0.90496 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89634 | 0.90496 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89970 | 0.90823 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90375 | 0.91304 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90177 | 0.91117 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89970 | 0.90823 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89970 | 0.90823 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89633 | 0.90489 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90536 | 0.91364 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90177 | 0.91117 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89970 | 0.90823 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89682 | 0.90539 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90044 | 0.90907 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89682 | 0.90539 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89682 | 0.90539 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90338 | 0.91171 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90443 | 0.91268 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89682 | 0.90539 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89682 | 0.90539 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90081 | 0.90906 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90096 | 0.90939 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90443 | 0.91268 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89682 | 0.90539 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.01124 | -0.00741 |
| 5 | backward_elimination | 4 | paired | +0.00873 | +0.00857 |
| 5 | best_party | 4 | paired | +0.01254 | +0.01258 |
| 5 | cost_aware | 4 | paired | +0.00873 | +0.00857 |
| 5 | diversity_selection | 4 | paired | +0.00873 | +0.00857 |
| 5 | dynamic_selection | 4 | paired | +0.01360 | +0.01383 |
| 5 | equal_weights | 4 | paired | +0.01271 | +0.01295 |
| 5 | exhaustive_selection | 4 | paired | +0.00873 | +0.00857 |
| 5 | forward_selection | 4 | paired | +0.00873 | +0.00857 |
| 5 | learned_weights | 4 | paired | +0.01097 | +0.01086 |
| 5 | stacking | 4 | paired | +0.01420 | +0.01410 |
| 5 | threshold | 4 | paired | +0.01271 | +0.01295 |
| 5 | top_k | 4 | paired | +0.00873 | +0.00857 |
| 6 | – | 4 | paired | +0.01254 | +0.01258 |
| 7 | – | 1 | paired | -0.01703 | -0.01155 |
| 8 | backward_elimination | 1 | paired | +0.00888 | +0.00927 |
| 8 | best_party | 1 | paired | +0.00552 | +0.00599 |
| 8 | cost_aware | 1 | paired | +0.00552 | +0.00599 |
| 8 | diversity_selection | 1 | paired | +0.00888 | +0.00927 |
| 8 | dynamic_selection | 1 | paired | +0.01294 | +0.01408 |
| 8 | equal_weights | 1 | paired | +0.01095 | +0.01220 |
| 8 | exhaustive_selection | 1 | paired | +0.00888 | +0.00927 |
| 8 | forward_selection | 1 | paired | +0.00888 | +0.00927 |
| 8 | learned_weights | 1 | paired | +0.00551 | +0.00593 |
| 8 | stacking | 1 | paired | +0.01454 | +0.01468 |
| 8 | threshold | 1 | paired | +0.01095 | +0.01220 |
| 8 | top_k | 1 | paired | +0.00888 | +0.00927 |
| 9 | backward_elimination | 2 | paired | +0.00654 | +0.00690 |
| 9 | best_party | 2 | paired | +0.01016 | +0.01058 |
| 9 | cost_aware | 2 | paired | +0.00654 | +0.00690 |
| 9 | diversity_selection | 2 | paired | +0.00654 | +0.00690 |
| 9 | dynamic_selection | 2 | paired | +0.01309 | +0.01322 |
| 9 | equal_weights | 2 | paired | +0.01414 | +0.01419 |
| 9 | exhaustive_selection | 2 | paired | +0.00654 | +0.00690 |
| 9 | forward_selection | 2 | paired | +0.00654 | +0.00690 |
| 9 | learned_weights | 2 | paired | +0.01053 | +0.01056 |
| 9 | stacking | 2 | paired | +0.01067 | +0.01090 |
| 9 | threshold | 2 | paired | +0.01414 | +0.01419 |
| 9 | top_k | 2 | paired | +0.00654 | +0.00690 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01260 | +0.01312 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00805 | +0.00824 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00524 | -0.00213 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01321 | +0.01371 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00805 | +0.00824 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00805 | +0.00824 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00900 | +0.00912 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00941 | +0.00972 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00693 | +0.00715 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01314 | +0.01323 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00805 | +0.00824 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01260 | +0.01312 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00805 | +0.00824 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4196 | 2.4210 | – | – | – |
| 2 | – | – | 5.8076 | 1.9805 | – | – | – |
| 3 | – | – | 0.1255 | 1.6257 | – | 4874240 | – |
| 4 | – | – | 6.9920 | 2.1806 | – | – | – |
| 5 | – | – | 6.4881 | – | backward_elimination 2.5623, best_party 1.4607, cost_aware 2.7242, diversity_selection 2.7143, dynamic_selection 8.2059, equal_weights 7.4046, exhaustive_selection 2.4029, forward_selection 2.8865, learned_weights 6.8123, stacking 7.1004, threshold 8.5767, top_k 3.3198 | 25952256 | – |
| 6 | – | – | 0.0814 | 1.9450 | – | 2617344 | – |
| 7 | – | – | 0.0669 | 1.4133 | – | 2715648 | – |
| 8 | – | – | 5.9114 | – | backward_elimination 6.3082, best_party 1.6093, cost_aware 2.2072, diversity_selection 4.6782, dynamic_selection 8.7626, equal_weights 6.4801, exhaustive_selection 4.5332, forward_selection 4.5498, learned_weights 7.2818, stacking 7.7093, threshold 6.7915, top_k 3.5876 | 23154688 | – |
| 9 | – | – | 6.9874 | – | backward_elimination 2.3893, best_party 1.1575, cost_aware 2.7351, diversity_selection 2.8519, dynamic_selection 9.1960, equal_weights 7.7290, exhaustive_selection 3.0596, forward_selection 3.1630, learned_weights 7.6002, stacking 7.4153, threshold 7.0186, top_k 2.9611 | 23846912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
