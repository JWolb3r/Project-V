# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25011 | 0.69008 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25011 | 0.69008 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25011 | 0.69008 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23699 | 0.66553 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.18719 | 0.58819 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.16809 | 0.56776 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25011 | 0.69008 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25011 | 0.69008 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24997 | 0.69000 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30004 | 0.70825 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25011 | 0.69008 |
| 1 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25011 | 0.69008 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24818 | 0.70826 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24818 | 0.70826 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24818 | 0.70826 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24243 | 0.69399 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.14171 | 0.54306 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.14231 | 0.54314 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24818 | 0.70826 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24818 | 0.70826 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24815 | 0.70824 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28672 | 0.71419 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24818 | 0.70826 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24818 | 0.70826 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.13029 | 0.50483 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21797 | 0.63187 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21291 | 0.62575 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.17960 | 0.56821 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66492 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.26313 | 0.69013 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23205 | 0.66480 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.01580 | -0.02618 |
| 1 | best_party | 6 | paired | -0.01580 | -0.02618 |
| 1 | cost_aware | 6 | paired | -0.01580 | -0.02618 |
| 1 | diversity_selection | 6 | paired | -0.02892 | -0.05073 |
| 1 | dynamic_selection | 6 | paired | -0.07872 | -0.12807 |
| 1 | equal_weights | 6 | paired | -0.09781 | -0.14850 |
| 1 | exhaustive_selection | 6 | paired | -0.01580 | -0.02618 |
| 1 | forward_selection | 6 | paired | -0.01580 | -0.02618 |
| 1 | learned_weights | 6 | paired | -0.01594 | -0.02626 |
| 1 | stacking | 6 | paired | +0.03413 | -0.00801 |
| 1 | threshold | 6 | paired | -0.01580 | -0.02618 |
| 1 | top_k | 6 | paired | -0.01580 | -0.02618 |
| 3 | backward_elimination | 2 | paired | -0.08815 | -0.02870 |
| 3 | best_party | 2 | paired | -0.08815 | -0.02870 |
| 3 | cost_aware | 2 | paired | -0.08815 | -0.02870 |
| 3 | diversity_selection | 2 | paired | -0.09390 | -0.04297 |
| 3 | dynamic_selection | 2 | paired | -0.19462 | -0.19390 |
| 3 | equal_weights | 2 | paired | -0.19402 | -0.19382 |
| 3 | exhaustive_selection | 2 | paired | -0.08815 | -0.02870 |
| 3 | forward_selection | 2 | paired | -0.08815 | -0.02870 |
| 3 | learned_weights | 2 | paired | -0.08818 | -0.02872 |
| 3 | stacking | 2 | paired | -0.04961 | -0.02277 |
| 3 | threshold | 2 | paired | -0.08815 | -0.02870 |
| 3 | top_k | 2 | paired | -0.08815 | -0.02870 |
| 4 | – | 6 | paired | -0.21749 | -0.39688 |
| 5 | – | 8 | paired | -0.01294 | -0.03618 |
| 7 | – | 2 | paired | -0.20604 | -0.23212 |
| 9 | backward_elimination | 8 | paired | -0.01294 | -0.03618 |
| 9 | best_party | 8 | paired | -0.01294 | -0.03618 |
| 9 | cost_aware | 8 | paired | -0.01294 | -0.03618 |
| 9 | diversity_selection | 8 | paired | -0.02702 | -0.06911 |
| 9 | dynamic_selection | 8 | paired | -0.03208 | -0.07523 |
| 9 | equal_weights | 8 | paired | -0.06539 | -0.13277 |
| 9 | exhaustive_selection | 8 | paired | -0.01294 | -0.03618 |
| 9 | forward_selection | 8 | paired | -0.01294 | -0.03618 |
| 9 | learned_weights | 8 | paired | -0.01294 | -0.03606 |
| 9 | stacking | 8 | paired | +0.01814 | -0.01085 |
| 9 | threshold | 8 | paired | -0.01294 | -0.03618 |
| 9 | top_k | 8 | paired | -0.01294 | -0.03618 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03896 | -0.03035 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03896 | -0.03035 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11908 | -0.15837 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04995 | -0.05427 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14549 | -0.22173 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00089 | -0.01387 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03902 | -0.03034 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03896 | -0.03035 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03896 | -0.03035 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03896 | -0.03035 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03896 | -0.03035 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03896 | -0.03035 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10181 | -0.13240 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 280.2597 | – | backward_elimination 0.8153, best_party 0.5286, cost_aware 0.9648, diversity_selection 3.3607, dynamic_selection 2.5636, equal_weights 2.6568, exhaustive_selection 0.5978, forward_selection 0.9091, learned_weights 3.1729, stacking 5.1661, threshold 1.1606, top_k 0.5360 | 23879680 | – |
| 2 | – | – | 186.6635 | 1.9204 | – | – | – |
| 3 | – | – | 260.1878 | – | backward_elimination 1.7860, best_party 2.2407, cost_aware 2.0068, diversity_selection 2.2725, dynamic_selection 3.7096, equal_weights 3.7141, exhaustive_selection 2.0075, forward_selection 2.0604, learned_weights 4.0197, stacking 3.5356, threshold 2.5309, top_k 1.6745 | 25165824 | – |
| 4 | – | – | 0.0513 | 2.1280 | – | 3215360 | – |
| 5 | – | – | 0.0564 | 0.5485 | – | 2625536 | – |
| 6 | – | – | 187.7958 | 2.1123 | – | – | – |
| 7 | – | – | 0.0395 | 0.9551 | – | 2854912 | – |
| 8 | – | – | 181.9988 | 2.0899 | – | – | – |
| 9 | – | – | 303.9654 | – | backward_elimination 1.1920, best_party 0.7108, cost_aware 0.6079, diversity_selection 3.8032, dynamic_selection 4.8004, equal_weights 2.3200, exhaustive_selection 0.5920, forward_selection 0.9902, learned_weights 3.7792, stacking 3.7770, threshold 0.9720, top_k 1.2010 | 22892544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
