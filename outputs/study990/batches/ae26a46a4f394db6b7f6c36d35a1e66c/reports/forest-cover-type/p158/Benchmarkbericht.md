# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.32626 | 0.67997 |
| 2 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40163 | 0.72682 |
| 3 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 4 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 5 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 6 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 6 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 6 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 6 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46956 | 0.75886 |
| 6 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46542 | 0.75364 |
| 6 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46956 | 0.75886 |
| 6 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 6 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 6 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48242 | 0.74427 |
| 6 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57085 | 0.76318 |
| 6 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 6 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48725 | 0.72211 |
| 7 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40544 | 0.73776 |
| 7 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40163 | 0.72682 |
| 7 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40163 | 0.72682 |
| 7 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40544 | 0.73776 |
| 7 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.41153 | 0.73823 |
| 7 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40544 | 0.73776 |
| 7 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40544 | 0.73776 |
| 7 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40544 | 0.73776 |
| 7 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40427 | 0.73323 |
| 7 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42203 | 0.74072 |
| 7 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40544 | 0.73776 |
| 7 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.40544 | 0.73776 |
| 8 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37783 | 0.73624 |
| 8 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35889 | 0.68465 |
| 8 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35889 | 0.68465 |
| 8 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37783 | 0.73624 |
| 8 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38497 | 0.71934 |
| 8 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37783 | 0.73624 |
| 8 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37783 | 0.73624 |
| 8 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37783 | 0.73624 |
| 8 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38048 | 0.73984 |
| 8 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.44125 | 0.74864 |
| 8 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37783 | 0.73624 |
| 8 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.37783 | 0.73624 |
| 9 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.23261 | +0.19237 |
| 2 | – | 4 | paired | +0.05628 | -0.01885 |
| 3 | – | 5 | paired | +0.02207 | -0.08412 |
| 6 | backward_elimination | 5 | paired | +0.02207 | -0.08412 |
| 6 | best_party | 5 | paired | +0.02207 | -0.08412 |
| 6 | cost_aware | 5 | paired | +0.02207 | -0.08412 |
| 6 | diversity_selection | 5 | paired | +0.00438 | -0.04737 |
| 6 | dynamic_selection | 5 | paired | +0.00024 | -0.05259 |
| 6 | equal_weights | 5 | paired | +0.00438 | -0.04737 |
| 6 | exhaustive_selection | 5 | paired | +0.02207 | -0.08412 |
| 6 | forward_selection | 5 | paired | +0.02207 | -0.08412 |
| 6 | learned_weights | 5 | paired | +0.01724 | -0.06196 |
| 6 | stacking | 5 | paired | +0.10567 | -0.04305 |
| 6 | threshold | 5 | paired | +0.02207 | -0.08412 |
| 6 | top_k | 5 | paired | +0.02207 | -0.08412 |
| 7 | backward_elimination | 4 | paired | +0.06009 | -0.00791 |
| 7 | best_party | 4 | paired | +0.05628 | -0.01885 |
| 7 | cost_aware | 4 | paired | +0.05628 | -0.01885 |
| 7 | diversity_selection | 4 | paired | +0.06009 | -0.00791 |
| 7 | dynamic_selection | 4 | paired | +0.06618 | -0.00744 |
| 7 | equal_weights | 4 | paired | +0.06009 | -0.00791 |
| 7 | exhaustive_selection | 4 | paired | +0.06009 | -0.00791 |
| 7 | forward_selection | 4 | paired | +0.06009 | -0.00791 |
| 7 | learned_weights | 4 | paired | +0.05892 | -0.01244 |
| 7 | stacking | 4 | paired | +0.07668 | -0.00495 |
| 7 | threshold | 4 | paired | +0.06009 | -0.00791 |
| 7 | top_k | 4 | paired | +0.06009 | -0.00791 |
| 8 | backward_elimination | 9 | paired | +0.28418 | +0.24863 |
| 8 | best_party | 9 | paired | +0.26524 | +0.19704 |
| 8 | cost_aware | 9 | paired | +0.26524 | +0.19704 |
| 8 | diversity_selection | 9 | paired | +0.28418 | +0.24863 |
| 8 | dynamic_selection | 9 | paired | +0.29131 | +0.23174 |
| 8 | equal_weights | 9 | paired | +0.28418 | +0.24863 |
| 8 | exhaustive_selection | 9 | paired | +0.28418 | +0.24863 |
| 8 | forward_selection | 9 | paired | +0.28418 | +0.24863 |
| 8 | learned_weights | 9 | paired | +0.28683 | +0.25224 |
| 8 | stacking | 9 | paired | +0.34759 | +0.26103 |
| 8 | threshold | 9 | paired | +0.28418 | +0.24863 |
| 8 | top_k | 9 | paired | +0.28418 | +0.24863 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.10365 | +0.02980 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.11453 | +0.03136 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.12211 | +0.05220 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.11621 | +0.06445 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.12211 | +0.05220 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.11925 | +0.05724 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.17665 | +0.07101 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.12211 | +0.05220 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.12100 | +0.05928 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.11453 | +0.03136 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.11621 | +0.06445 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.12211 | +0.05220 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.12211 | +0.05220 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1718 | 0.8637 | – | 14929920 | – |
| 2 | – | – | 0.1517 | 0.8123 | – | 13393920 | – |
| 3 | – | – | 0.1683 | 0.6886 | – | 13434880 | – |
| 4 | – | – | 555.7224 | 0.9618 | – | – | – |
| 5 | – | – | 587.7460 | 0.6979 | – | – | – |
| 6 | – | – | 1072.0917 | – | backward_elimination 0.3950, best_party 0.2966, cost_aware 0.3229, diversity_selection 0.7474, dynamic_selection 0.9129, equal_weights 0.7581, exhaustive_selection 0.3951, forward_selection 0.4170, learned_weights 0.7291, stacking 0.7570, threshold 0.3575, top_k 0.3715 | 20414464 | – |
| 7 | – | – | 1117.4395 | – | backward_elimination 0.7731, best_party 0.3189, cost_aware 0.3796, diversity_selection 0.7054, dynamic_selection 0.7770, equal_weights 0.6179, exhaustive_selection 0.9961, forward_selection 0.6673, learned_weights 0.6973, stacking 0.7360, threshold 0.9453, top_k 0.6280 | 20516864 | – |
| 8 | – | – | 1050.7282 | – | backward_elimination 0.8351, best_party 0.6246, cost_aware 0.4287, diversity_selection 0.9755, dynamic_selection 0.7408, equal_weights 0.8708, exhaustive_selection 0.8236, forward_selection 0.8522, learned_weights 0.9545, stacking 0.8454, threshold 0.8734, top_k 0.9063 | 17670144 | – |
| 9 | – | – | 19.9504 | 0.9326 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
