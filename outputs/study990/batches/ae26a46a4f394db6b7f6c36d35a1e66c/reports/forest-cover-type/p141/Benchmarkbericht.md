# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45092 | 0.71866 |
| 2 | forest-cover-type | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33550 | 0.67097 |
| 2 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62357 | 0.74513 |
| 2 | forest-cover-type | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 2 | forest-cover-type | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50432 | 0.70319 |
| 3 | forest-cover-type | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30536 | 0.56721 |
| 4 | forest-cover-type | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24288 | 0.54753 |
| 5 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42377 | 0.71125 |
| 5 | forest-cover-type | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30185 | 0.67568 |
| 5 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49844 | 0.68374 |
| 5 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64583 | 0.74595 |
| 5 | forest-cover-type | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 5 | forest-cover-type | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49714 | 0.68168 |
| 6 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 7 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 8 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49026 | 0.71751 |
| 8 | forest-cover-type | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46437 | 0.69745 |
| 8 | forest-cover-type | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49026 | 0.71751 |
| 8 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49026 | 0.71751 |
| 8 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48683 | 0.73028 |
| 8 | forest-cover-type | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35622 | 0.69011 |
| 8 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49026 | 0.71751 |
| 8 | forest-cover-type | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49026 | 0.71751 |
| 8 | forest-cover-type | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46805 | 0.70032 |
| 8 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66376 | 0.75769 |
| 8 | forest-cover-type | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46437 | 0.69745 |
| 8 | forest-cover-type | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49409 | 0.71488 |
| 9 | forest-cover-type | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36017 | 0.59188 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.24354 | -0.10954 |
| 2 | best_party | 1 | paired | -0.24354 | -0.10954 |
| 2 | cost_aware | 1 | paired | -0.24354 | -0.10954 |
| 2 | diversity_selection | 1 | paired | -0.24354 | -0.10954 |
| 2 | dynamic_selection | 1 | paired | -0.29693 | -0.09407 |
| 2 | equal_weights | 1 | paired | -0.41236 | -0.14176 |
| 2 | exhaustive_selection | 1 | paired | -0.24354 | -0.10954 |
| 2 | forward_selection | 1 | paired | -0.24354 | -0.10954 |
| 2 | learned_weights | 1 | paired | -0.24354 | -0.10954 |
| 2 | stacking | 1 | paired | -0.12429 | -0.06761 |
| 2 | threshold | 1 | paired | -0.24354 | -0.10954 |
| 2 | top_k | 1 | paired | -0.24354 | -0.10954 |
| 3 | – | 1 | paired | -0.44250 | -0.24553 |
| 4 | – | 7 | paired | -0.50795 | -0.26355 |
| 5 | backward_elimination | 6 | paired | -0.25543 | -0.12674 |
| 5 | best_party | 6 | paired | -0.25543 | -0.12674 |
| 5 | cost_aware | 6 | paired | -0.25543 | -0.12674 |
| 5 | diversity_selection | 6 | paired | -0.25543 | -0.12674 |
| 5 | dynamic_selection | 6 | paired | -0.32880 | -0.09717 |
| 5 | equal_weights | 6 | paired | -0.45072 | -0.13274 |
| 5 | exhaustive_selection | 6 | paired | -0.25543 | -0.12674 |
| 5 | forward_selection | 6 | paired | -0.25543 | -0.12674 |
| 5 | learned_weights | 6 | paired | -0.25413 | -0.12468 |
| 5 | stacking | 6 | paired | -0.10674 | -0.06247 |
| 5 | threshold | 6 | paired | -0.25543 | -0.12674 |
| 5 | top_k | 6 | paired | -0.25543 | -0.12674 |
| 8 | backward_elimination | 7 | paired | -0.26058 | -0.09357 |
| 8 | best_party | 7 | paired | -0.28647 | -0.11363 |
| 8 | cost_aware | 7 | paired | -0.26058 | -0.09357 |
| 8 | diversity_selection | 7 | paired | -0.26058 | -0.09357 |
| 8 | dynamic_selection | 7 | paired | -0.26401 | -0.08080 |
| 8 | equal_weights | 7 | paired | -0.39462 | -0.12097 |
| 8 | exhaustive_selection | 7 | paired | -0.26058 | -0.09357 |
| 8 | forward_selection | 7 | paired | -0.26058 | -0.09357 |
| 8 | learned_weights | 7 | paired | -0.28279 | -0.11076 |
| 8 | stacking | 7 | paired | -0.08707 | -0.05339 |
| 8 | threshold | 7 | paired | -0.28647 | -0.11363 |
| 8 | top_k | 7 | paired | -0.25674 | -0.09620 |
| 9 | – | 6 | paired | -0.39239 | -0.21654 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25190 | -0.11083 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26181 | -0.11664 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.44761 | -0.24187 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26015 | -0.11499 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26181 | -0.11664 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.41923 | -0.13182 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25318 | -0.10995 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29658 | -0.09068 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10603 | -0.06115 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 39.3524 | 1.7927 | – | – | – |
| 2 | – | – | 101.0990 | – | backward_elimination 1.4111, best_party 1.5489, cost_aware 1.6903, diversity_selection 1.4762, dynamic_selection 7.5149, equal_weights 7.3903, exhaustive_selection 1.5635, forward_selection 1.3553, learned_weights 7.0817, stacking 7.1744, threshold 1.2442, top_k 1.4526 | 18706432 | – |
| 3 | – | – | 0.2041 | 1.8128 | – | 12275712 | – |
| 4 | – | – | 0.1961 | 1.5703 | – | 12013568 | – |
| 5 | – | – | 97.7682 | – | backward_elimination 1.3812, best_party 1.4485, cost_aware 1.4699, diversity_selection 1.4250, dynamic_selection 6.9527, equal_weights 6.6102, exhaustive_selection 1.3747, forward_selection 1.3467, learned_weights 7.1190, stacking 7.1298, threshold 1.4406, top_k 1.4639 | 18362368 | – |
| 6 | – | – | 39.6696 | 1.8475 | – | – | – |
| 7 | – | – | 39.1557 | 2.4091 | – | – | – |
| 8 | – | – | 115.5822 | – | backward_elimination 2.5225, best_party 1.4233, cost_aware 2.7958, diversity_selection 2.5832, dynamic_selection 6.3861, equal_weights 6.3374, exhaustive_selection 2.4229, forward_selection 2.8973, learned_weights 5.8957, stacking 6.4018, threshold 1.3537, top_k 4.2306 | 18948096 | – |
| 9 | – | – | 0.1913 | 1.7439 | – | 14950400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
