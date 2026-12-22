# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.52116 | 0.91888 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51685 | 0.91901 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 4 | home-credit-default-risk | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48830 | 0.91942 |
| 5 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 6 | home-credit-default-risk | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48215 | 0.91922 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48421 | 0.91948 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48421 | 0.91948 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48421 | 0.91948 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48421 | 0.91948 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48421 | 0.91948 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48421 | 0.91948 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.52120 | 0.91916 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48421 | 0.91948 |
| 8 | home-credit-default-risk | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48233 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00810 | -0.00018 |
| 1 | best_party | 5 | paired | -0.00810 | -0.00018 |
| 1 | cost_aware | 5 | paired | -0.00810 | -0.00018 |
| 1 | diversity_selection | 5 | paired | -0.00810 | -0.00018 |
| 1 | dynamic_selection | 5 | paired | -0.01743 | -0.00033 |
| 1 | equal_weights | 5 | paired | -0.01722 | -0.00031 |
| 1 | exhaustive_selection | 5 | paired | -0.00810 | -0.00018 |
| 1 | forward_selection | 5 | paired | -0.00810 | -0.00018 |
| 1 | learned_weights | 5 | paired | -0.01702 | -0.00029 |
| 1 | stacking | 5 | paired | +0.02476 | -0.00072 |
| 1 | threshold | 5 | paired | -0.01722 | -0.00031 |
| 1 | top_k | 5 | paired | -0.00810 | -0.00018 |
| 3 | backward_elimination | 2 | paired | -0.01319 | -0.00052 |
| 3 | best_party | 2 | paired | -0.01319 | -0.00052 |
| 3 | cost_aware | 2 | paired | -0.01319 | -0.00052 |
| 3 | diversity_selection | 2 | paired | -0.01319 | -0.00052 |
| 3 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 3 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 3 | exhaustive_selection | 2 | paired | -0.01319 | -0.00052 |
| 3 | forward_selection | 2 | paired | -0.01319 | -0.00052 |
| 3 | learned_weights | 2 | paired | -0.01616 | -0.00046 |
| 3 | stacking | 2 | paired | +0.02152 | -0.00073 |
| 3 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 3 | top_k | 2 | paired | -0.01319 | -0.00052 |
| 4 | – | 5 | paired | -0.00810 | -0.00018 |
| 6 | – | 2 | paired | -0.01319 | -0.00052 |
| 7 | backward_elimination | 9 | paired | -0.01283 | +0.00010 |
| 7 | best_party | 9 | paired | -0.01283 | +0.00010 |
| 7 | cost_aware | 9 | paired | -0.01283 | +0.00010 |
| 7 | diversity_selection | 9 | paired | -0.01283 | +0.00010 |
| 7 | dynamic_selection | 9 | paired | -0.01808 | -0.00011 |
| 7 | equal_weights | 9 | paired | -0.01767 | -0.00008 |
| 7 | exhaustive_selection | 9 | paired | -0.01283 | +0.00010 |
| 7 | forward_selection | 9 | paired | -0.01283 | +0.00010 |
| 7 | learned_weights | 9 | paired | -0.01767 | -0.00008 |
| 7 | stacking | 9 | paired | +0.02415 | -0.00023 |
| 7 | threshold | 9 | paired | -0.01767 | -0.00008 |
| 7 | top_k | 9 | paired | -0.01283 | +0.00010 |
| 8 | – | 9 | paired | -0.01471 | -0.00021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01695 | -0.00028 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00020 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00020 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00020 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01709 | -0.00029 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00020 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02348 | -0.00056 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00020 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01200 | -0.00030 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00020 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01709 | -0.00029 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01137 | -0.00020 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.2537 | – | backward_elimination 0.2550, best_party 0.3010, cost_aware 0.2507, diversity_selection 0.2443, dynamic_selection 0.4300, equal_weights 0.4126, exhaustive_selection 0.1963, forward_selection 0.2161, learned_weights 0.4551, stacking 0.4319, threshold 0.4600, top_k 0.2378 | – | – |
| 2 | – | – | 8.8347 | 0.3386 | – | – | – |
| 3 | – | – | 7.3024 | – | backward_elimination 0.2355, best_party 0.2331, cost_aware 0.2467, diversity_selection 0.2690, dynamic_selection 0.4639, equal_weights 0.5262, exhaustive_selection 0.2462, forward_selection 0.2535, learned_weights 0.4667, stacking 0.5431, threshold 0.4740, top_k 0.2434 | – | – |
| 4 | – | – | 0.0211 | 0.3174 | – | – | – |
| 5 | – | – | 8.6405 | 0.3452 | – | – | – |
| 6 | – | – | 0.0269 | 0.3583 | – | – | – |
| 7 | – | – | 7.7776 | – | backward_elimination 0.2126, best_party 0.2205, cost_aware 0.2286, diversity_selection 0.2190, dynamic_selection 0.4770, equal_weights 0.4905, exhaustive_selection 0.2172, forward_selection 0.2230, learned_weights 0.4769, stacking 0.4468, threshold 0.4427, top_k 0.2016 | – | – |
| 8 | – | – | 0.0229 | 0.3562 | – | – | – |
| 9 | – | – | 8.5707 | 0.3523 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
