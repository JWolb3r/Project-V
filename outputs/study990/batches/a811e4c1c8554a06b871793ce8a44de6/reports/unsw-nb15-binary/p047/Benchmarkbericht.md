# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68979 | 0.69072 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24689 | 0.32230 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53799 | 0.54213 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69018 | 0.69112 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53804 | 0.54217 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39717 | 0.42477 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24402 | 0.32056 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68636 | 0.68719 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24402 | 0.32056 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62765 | 0.62767 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68742 | 0.68828 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62778 | 0.62781 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68635 | 0.68718 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.25183 | 0.32501 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68720 | 0.68805 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61633 | 0.61648 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | +0.00605 | +0.00599 |
| 3 | backward_elimination | 1 | paired | -0.08402 | -0.07997 |
| 3 | best_party | 1 | paired | -0.08402 | -0.07997 |
| 3 | cost_aware | 1 | paired | -0.08402 | -0.07997 |
| 3 | diversity_selection | 1 | paired | -0.08402 | -0.07997 |
| 3 | dynamic_selection | 1 | paired | +0.06773 | +0.06858 |
| 3 | equal_weights | 1 | paired | -0.37518 | -0.29984 |
| 3 | exhaustive_selection | 1 | paired | -0.08402 | -0.07997 |
| 3 | forward_selection | 1 | paired | -0.08402 | -0.07997 |
| 3 | learned_weights | 1 | paired | -0.08407 | -0.08002 |
| 3 | stacking | 1 | paired | +0.06812 | +0.06898 |
| 3 | threshold | 1 | paired | -0.08402 | -0.07997 |
| 3 | top_k | 1 | paired | -0.08402 | -0.07997 |
| 4 | – | 1 | paired | -0.22489 | -0.19737 |
| 5 | – | 8 | paired | -0.00539 | -0.00532 |
| 6 | backward_elimination | 9 | paired | -0.37772 | -0.30126 |
| 6 | best_party | 9 | paired | +0.00605 | +0.00599 |
| 6 | cost_aware | 9 | paired | +0.00605 | +0.00599 |
| 6 | diversity_selection | 9 | paired | +0.00605 | +0.00599 |
| 6 | dynamic_selection | 9 | paired | +0.06463 | +0.06538 |
| 6 | equal_weights | 9 | paired | -0.37772 | -0.30126 |
| 6 | exhaustive_selection | 9 | paired | +0.00605 | +0.00599 |
| 6 | forward_selection | 9 | paired | +0.00605 | +0.00599 |
| 6 | learned_weights | 9 | paired | +0.00592 | +0.00586 |
| 6 | stacking | 9 | paired | +0.06569 | +0.06646 |
| 6 | threshold | 9 | paired | +0.00605 | +0.00599 |
| 6 | top_k | 9 | paired | +0.00605 | +0.00599 |
| 7 | backward_elimination | 8 | paired | -0.00539 | -0.00532 |
| 7 | best_party | 8 | paired | -0.00539 | -0.00532 |
| 7 | cost_aware | 8 | paired | -0.00539 | -0.00532 |
| 7 | diversity_selection | 8 | paired | -0.00539 | -0.00532 |
| 7 | dynamic_selection | 8 | paired | +0.06464 | +0.06538 |
| 7 | equal_weights | 8 | paired | -0.36989 | -0.29679 |
| 7 | exhaustive_selection | 8 | paired | -0.00539 | -0.00532 |
| 7 | forward_selection | 8 | paired | -0.00539 | -0.00532 |
| 7 | learned_weights | 8 | paired | -0.00539 | -0.00532 |
| 7 | stacking | 8 | paired | +0.06548 | +0.06625 |
| 7 | threshold | 8 | paired | -0.00539 | -0.00532 |
| 7 | top_k | 8 | paired | -0.00539 | -0.00532 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.37426 | -0.29929 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02779 | -0.02643 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15571 | -0.12885 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02779 | -0.02643 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02779 | -0.02643 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02779 | -0.02643 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02785 | -0.02649 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02779 | -0.02643 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02779 | -0.02643 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02779 | -0.02643 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06567 | +0.06645 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07474 | -0.06557 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06643 | +0.06723 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0079 | 3.1377 | – | – | – |
| 2 | – | – | 0.0381 | 1.8742 | – | 4907008 | – |
| 3 | – | – | 0.9043 | – | backward_elimination 1.8284, best_party 2.0208, cost_aware 2.1395, diversity_selection 1.8845, dynamic_selection 4.9075, equal_weights 4.6445, exhaustive_selection 2.1832, forward_selection 1.6789, learned_weights 4.8267, stacking 4.9700, threshold 1.5394, top_k 1.4397 | 23687168 | – |
| 4 | – | – | 0.0485 | 1.8649 | – | 4739072 | – |
| 5 | – | – | 0.0445 | 1.7246 | – | 3874816 | – |
| 6 | – | – | 1.0494 | – | backward_elimination 5.6295, best_party 1.5604, cost_aware 1.9019, diversity_selection 1.6200, dynamic_selection 4.7748, equal_weights 5.0507, exhaustive_selection 1.7728, forward_selection 1.9189, learned_weights 4.5993, stacking 4.8479, threshold 1.7411, top_k 1.5070 | 26443776 | – |
| 7 | – | – | 0.8690 | – | backward_elimination 1.7519, best_party 2.3547, cost_aware 2.0089, diversity_selection 1.9511, dynamic_selection 5.3189, equal_weights 6.0016, exhaustive_selection 1.5824, forward_selection 2.4288, learned_weights 5.2920, stacking 5.4077, threshold 1.7920, top_k 1.4960 | 22384640 | – |
| 8 | – | – | 1.5130 | 3.3233 | – | – | – |
| 9 | – | – | 1.1121 | 3.1970 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
