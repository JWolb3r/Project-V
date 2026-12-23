# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40208 | 0.71855 |
| 1 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34895 | 0.69664 |
| 1 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41588 | 0.71821 |
| 1 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47345 | 0.73033 |
| 1 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 1 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 2 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40392 | 0.71619 |
| 3 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 4 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 5 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 6 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 6 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 6 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 6 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 6 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43705 | 0.74582 |
| 6 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.28392 | 0.68618 |
| 6 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 6 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 6 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74766 |
| 6 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48354 | 0.75021 |
| 6 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 6 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45745 | 0.74765 |
| 7 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41601 | 0.71785 |
| 8 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 9 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40555 | 0.72465 |
| 9 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40392 | 0.71619 |
| 9 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40392 | 0.71619 |
| 9 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40555 | 0.72465 |
| 9 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40696 | 0.72769 |
| 9 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36004 | 0.70327 |
| 9 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40555 | 0.72465 |
| 9 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40555 | 0.72465 |
| 9 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40405 | 0.71644 |
| 9 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45348 | 0.73320 |
| 9 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40392 | 0.71619 |
| 9 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40555 | 0.72465 |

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
| 2 | – | 5 | paired | -0.06126 | -0.09003 |
| 3 | – | 8 | paired | +0.36380 | +0.26004 |
| 6 | backward_elimination | 8 | paired | +0.36380 | +0.26004 |
| 6 | best_party | 8 | paired | +0.36380 | +0.26004 |
| 6 | cost_aware | 8 | paired | +0.36380 | +0.26004 |
| 6 | diversity_selection | 8 | paired | +0.36380 | +0.26004 |
| 6 | dynamic_selection | 8 | paired | +0.34340 | +0.25821 |
| 6 | equal_weights | 8 | paired | +0.19027 | +0.19857 |
| 6 | exhaustive_selection | 8 | paired | +0.36380 | +0.26004 |
| 6 | forward_selection | 8 | paired | +0.36380 | +0.26004 |
| 6 | learned_weights | 8 | paired | +0.36380 | +0.26005 |
| 6 | stacking | 8 | paired | +0.38989 | +0.26261 |
| 6 | threshold | 8 | paired | +0.36380 | +0.26004 |
| 6 | top_k | 8 | paired | +0.36380 | +0.26004 |
| 7 | – | 4 | paired | +0.07066 | -0.02782 |
| 9 | backward_elimination | 5 | paired | -0.05963 | -0.08157 |
| 9 | best_party | 5 | paired | -0.06126 | -0.09003 |
| 9 | cost_aware | 5 | paired | -0.06126 | -0.09003 |
| 9 | diversity_selection | 5 | paired | -0.05963 | -0.08157 |
| 9 | dynamic_selection | 5 | paired | -0.05822 | -0.07853 |
| 9 | equal_weights | 5 | paired | -0.10514 | -0.10296 |
| 9 | exhaustive_selection | 5 | paired | -0.05963 | -0.08157 |
| 9 | forward_selection | 5 | paired | -0.05963 | -0.08157 |
| 9 | learned_weights | 5 | paired | -0.06113 | -0.08978 |
| 9 | stacking | 5 | paired | -0.01170 | -0.07303 |
| 9 | threshold | 5 | paired | -0.06126 | -0.09003 |
| 9 | top_k | 5 | paired | -0.05963 | -0.08157 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12440 | +0.04760 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.16876 | +0.05808 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.11397 | +0.05085 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12494 | +0.05022 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02958 | +0.01553 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12440 | +0.04740 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1540.4160 | – | backward_elimination 0.3789, best_party 0.3659, cost_aware 0.2983, diversity_selection 0.3387, dynamic_selection 1.3307, equal_weights 1.0728, exhaustive_selection 0.3243, forward_selection 0.3031, learned_weights 0.8101, stacking 0.8669, threshold 0.3883, top_k 0.3964 | 18587648 | – |
| 2 | – | – | 0.1961 | 0.7475 | – | 16330752 | – |
| 3 | – | – | 0.1688 | 0.6562 | – | 12759040 | – |
| 4 | – | – | 549.9563 | 0.8684 | – | – | – |
| 5 | – | – | 576.8461 | 0.9881 | – | – | – |
| 6 | – | – | 744.2153 | – | backward_elimination 0.3293, best_party 0.3183, cost_aware 0.3227, diversity_selection 0.3674, dynamic_selection 1.0302, equal_weights 1.1636, exhaustive_selection 0.3326, forward_selection 0.3465, learned_weights 0.9731, stacking 0.8563, threshold 0.3414, top_k 0.4131 | 18567168 | – |
| 7 | – | – | 0.1586 | 0.6747 | – | 13697024 | – |
| 8 | – | – | 20.5281 | 0.8835 | – | – | – |
| 9 | – | – | 1514.5469 | – | backward_elimination 0.6389, best_party 0.4098, cost_aware 0.3145, diversity_selection 0.6487, dynamic_selection 1.0666, equal_weights 0.8461, exhaustive_selection 0.7562, forward_selection 0.7683, learned_weights 1.0158, stacking 1.0666, threshold 0.3544, top_k 0.6479 | 20340736 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
