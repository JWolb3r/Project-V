# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40208 | 0.71855 |
| 1 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34895 | 0.69664 |
| 1 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41588 | 0.71821 |
| 1 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47345 | 0.73033 |
| 1 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 2 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41601 | 0.71785 |
| 3 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 4 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 5 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 6 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40392 | 0.71619 |
| 7 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40555 | 0.72465 |
| 7 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40392 | 0.71619 |
| 7 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40392 | 0.71619 |
| 7 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40555 | 0.72465 |
| 7 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40696 | 0.72769 |
| 7 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36004 | 0.70327 |
| 7 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40555 | 0.72465 |
| 7 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40555 | 0.72465 |
| 7 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40405 | 0.71644 |
| 7 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45348 | 0.73320 |
| 7 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40392 | 0.71619 |
| 7 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40555 | 0.72465 |
| 8 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 9 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 9 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 9 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 9 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 9 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43705 | 0.74582 |
| 9 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28392 | 0.68618 |
| 9 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 9 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 9 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74766 |
| 9 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48354 | 0.75021 |
| 9 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |
| 9 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45745 | 0.74765 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.07066 | -0.02782 |
| 1 | best_party | 4 | paired | +0.07066 | -0.02782 |
| 1 | cost_aware | 4 | paired | +0.07066 | -0.02782 |
| 1 | diversity_selection | 4 | paired | +0.07066 | -0.02782 |
| 1 | dynamic_selection | 4 | paired | +0.05672 | -0.02712 |
| 1 | equal_weights | 4 | paired | +0.00360 | -0.04903 |
| 1 | exhaustive_selection | 4 | paired | +0.07066 | -0.02782 |
| 1 | forward_selection | 4 | paired | +0.07066 | -0.02782 |
| 1 | learned_weights | 4 | paired | +0.07053 | -0.02746 |
| 1 | stacking | 4 | paired | +0.12809 | -0.01534 |
| 1 | threshold | 4 | paired | +0.07066 | -0.02782 |
| 1 | top_k | 4 | paired | +0.07066 | -0.02782 |
| 2 | – | 4 | paired | +0.07066 | -0.02782 |
| 3 | – | 8 | paired | +0.36380 | +0.26004 |
| 6 | – | 5 | paired | -0.06126 | -0.09003 |
| 7 | backward_elimination | 5 | paired | -0.05963 | -0.08157 |
| 7 | best_party | 5 | paired | -0.06126 | -0.09003 |
| 7 | cost_aware | 5 | paired | -0.06126 | -0.09003 |
| 7 | diversity_selection | 5 | paired | -0.05963 | -0.08157 |
| 7 | dynamic_selection | 5 | paired | -0.05822 | -0.07853 |
| 7 | equal_weights | 5 | paired | -0.10514 | -0.10296 |
| 7 | exhaustive_selection | 5 | paired | -0.05963 | -0.08157 |
| 7 | forward_selection | 5 | paired | -0.05963 | -0.08157 |
| 7 | learned_weights | 5 | paired | -0.06113 | -0.08978 |
| 7 | stacking | 5 | paired | -0.01170 | -0.07303 |
| 7 | threshold | 5 | paired | -0.06126 | -0.09003 |
| 7 | top_k | 5 | paired | -0.05963 | -0.08157 |
| 9 | backward_elimination | 8 | paired | +0.36380 | +0.26004 |
| 9 | best_party | 8 | paired | +0.36380 | +0.26004 |
| 9 | cost_aware | 8 | paired | +0.36380 | +0.26004 |
| 9 | diversity_selection | 8 | paired | +0.36380 | +0.26004 |
| 9 | dynamic_selection | 8 | paired | +0.34340 | +0.25821 |
| 9 | equal_weights | 8 | paired | +0.19027 | +0.19857 |
| 9 | exhaustive_selection | 8 | paired | +0.36380 | +0.26004 |
| 9 | forward_selection | 8 | paired | +0.36380 | +0.26004 |
| 9 | learned_weights | 8 | paired | +0.36380 | +0.26005 |
| 9 | stacking | 8 | paired | +0.38989 | +0.26261 |
| 9 | threshold | 8 | paired | +0.36380 | +0.26004 |
| 9 | top_k | 8 | paired | +0.36380 | +0.26004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12440 | +0.04760 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02958 | +0.01553 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.16876 | +0.05808 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.11397 | +0.05085 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1548.1499 | – | backward_elimination 0.3507, best_party 0.3168, cost_aware 0.3787, diversity_selection 0.3409, dynamic_selection 1.1292, equal_weights 1.0197, exhaustive_selection 0.3280, forward_selection 0.2972, learned_weights 1.0316, stacking 1.0433, threshold 0.3374, top_k 0.3116 | 17723392 | – |
| 2 | – | – | 0.1831 | 0.7411 | – | 15179776 | – |
| 3 | – | – | 0.1653 | 0.7417 | – | 16052224 | – |
| 4 | – | – | 554.8097 | 0.9312 | – | – | – |
| 5 | – | – | 579.7172 | 0.8112 | – | – | – |
| 6 | – | – | 0.1642 | 0.6909 | – | 14344192 | – |
| 7 | – | – | 1532.9430 | – | backward_elimination 0.7217, best_party 0.3783, cost_aware 0.3397, diversity_selection 0.6369, dynamic_selection 0.8571, equal_weights 0.8578, exhaustive_selection 0.5987, forward_selection 0.9014, learned_weights 0.9653, stacking 0.9485, threshold 0.3448, top_k 0.7420 | 20729856 | – |
| 8 | – | – | 18.8837 | 0.9132 | – | – | – |
| 9 | – | – | 754.4152 | – | backward_elimination 0.3743, best_party 0.3738, cost_aware 0.3229, diversity_selection 0.3977, dynamic_selection 0.9339, equal_weights 0.8940, exhaustive_selection 0.3792, forward_selection 0.3959, learned_weights 0.8300, stacking 0.9233, threshold 0.3658, top_k 0.3652 | 19030016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
