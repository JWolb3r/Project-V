# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84172 | 0.99935 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84730 | 0.99937 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85279 | 0.99939 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84730 | 0.99937 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 4 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 5 | credit-card-fraud | random_forest | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58507 | 0.99881 |
| 6 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82726 | 0.99932 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82726 | 0.99932 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.01284 | -0.00005 |
| 1 | best_party | 6 | paired | -0.01284 | -0.00005 |
| 1 | cost_aware | 6 | paired | -0.01284 | -0.00005 |
| 1 | diversity_selection | 6 | paired | -0.01284 | -0.00005 |
| 1 | dynamic_selection | 6 | paired | -0.05499 | -0.00019 |
| 1 | equal_weights | 6 | paired | -0.04941 | -0.00018 |
| 1 | exhaustive_selection | 6 | paired | -0.01284 | -0.00005 |
| 1 | forward_selection | 6 | paired | -0.01284 | -0.00005 |
| 1 | learned_weights | 6 | paired | -0.02800 | -0.00011 |
| 1 | stacking | 6 | paired | -0.04392 | -0.00016 |
| 1 | threshold | 6 | paired | -0.04941 | -0.00018 |
| 1 | top_k | 6 | paired | -0.01284 | -0.00005 |
| 2 | backward_elimination | 4 | paired | -0.00475 | -0.00002 |
| 2 | best_party | 4 | paired | -0.00475 | -0.00002 |
| 2 | cost_aware | 4 | paired | -0.00475 | -0.00002 |
| 2 | diversity_selection | 4 | paired | -0.00475 | -0.00002 |
| 2 | dynamic_selection | 4 | paired | -0.11595 | -0.00035 |
| 2 | equal_weights | 4 | paired | -0.10259 | -0.00032 |
| 2 | exhaustive_selection | 4 | paired | -0.00475 | -0.00002 |
| 2 | forward_selection | 4 | paired | -0.00475 | -0.00002 |
| 2 | learned_weights | 4 | paired | -0.00475 | -0.00002 |
| 2 | stacking | 4 | paired | -0.02970 | -0.00011 |
| 2 | threshold | 4 | paired | -0.00475 | -0.00002 |
| 2 | top_k | 4 | paired | -0.00475 | -0.00002 |
| 5 | – | 4 | paired | -0.31640 | -0.00075 |
| 7 | backward_elimination | 3 | paired | -0.00989 | -0.00004 |
| 7 | best_party | 3 | paired | -0.00989 | -0.00004 |
| 7 | cost_aware | 3 | paired | -0.00989 | -0.00004 |
| 7 | diversity_selection | 3 | paired | -0.00989 | -0.00004 |
| 7 | dynamic_selection | 3 | paired | -0.07063 | -0.00023 |
| 7 | equal_weights | 3 | paired | -0.06462 | -0.00021 |
| 7 | exhaustive_selection | 3 | paired | -0.00989 | -0.00004 |
| 7 | forward_selection | 3 | paired | -0.00989 | -0.00004 |
| 7 | learned_weights | 3 | paired | -0.01496 | -0.00005 |
| 7 | stacking | 3 | paired | -0.06462 | -0.00021 |
| 7 | threshold | 3 | paired | -0.00989 | -0.00004 |
| 7 | top_k | 3 | paired | -0.00989 | -0.00004 |
| 8 | – | 6 | paired | -0.01284 | -0.00005 |
| 9 | – | 3 | paired | -0.00989 | -0.00004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07221 | -0.00023 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08052 | -0.00026 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01591 | -0.00006 |
| random_forest | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11304 | -0.00028 |
| random_forest | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02135 | -0.00008 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00004 |
| random_forest | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04608 | -0.00016 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 162.0998 | – | backward_elimination 0.3146, best_party 0.3846, cost_aware 0.3267, diversity_selection 0.2921, dynamic_selection 0.6803, equal_weights 0.6487, exhaustive_selection 0.4174, forward_selection 0.2923, learned_weights 0.5998, stacking 0.7939, threshold 0.6654, top_k 0.3198 | 11984896 | – |
| 2 | – | – | 146.1275 | – | backward_elimination 0.3863, best_party 0.4290, cost_aware 0.3238, diversity_selection 0.3134, dynamic_selection 0.6471, equal_weights 0.7959, exhaustive_selection 0.3691, forward_selection 0.3327, learned_weights 0.6194, stacking 0.7168, threshold 0.3412, top_k 0.3500 | 14778368 | – |
| 3 | – | – | 127.3754 | 0.5053 | – | – | – |
| 4 | – | – | 122.9255 | 0.4481 | – | – | – |
| 5 | – | – | 0.0844 | 0.4484 | – | 10649600 | – |
| 6 | – | – | 162.7032 | 0.4532 | – | – | – |
| 7 | – | – | 151.0627 | – | backward_elimination 0.3485, best_party 0.3311, cost_aware 0.3287, diversity_selection 0.3311, dynamic_selection 0.6949, equal_weights 0.8996, exhaustive_selection 0.4342, forward_selection 0.3684, learned_weights 0.7326, stacking 0.7391, threshold 0.4208, top_k 0.3336 | 11952128 | – |
| 8 | – | – | 0.0748 | 0.4259 | – | 9736192 | – |
| 9 | – | – | 0.0689 | 0.4848 | – | 10031104 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
