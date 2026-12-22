# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30767 | 0.67773 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31545 | 0.70273 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38618 | 0.72876 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47265 | 0.76134 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47265 | 0.76134 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38618 | 0.72876 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36033 | 0.71608 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37379 | 0.73539 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38618 | 0.72876 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38618 | 0.72876 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46848 | 0.75942 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43288 | 0.75755 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47265 | 0.76134 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38618 | 0.72876 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44040 | 0.74521 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43076 | 0.75016 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48125 | 0.74733 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45525 | 0.76264 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48048 | 0.74697 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43575 | 0.75766 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47732 | 0.76327 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46816 | 0.75509 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46816 | 0.75509 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.39440 | 0.74179 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41928 | 0.74307 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41473 | 0.75039 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47732 | 0.76327 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47732 | 0.76327 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40804 | 0.75196 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45481 | 0.75870 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47732 | 0.76327 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47732 | 0.76327 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.21285 | -0.08318 |
| 3 | – | 6 | paired | -0.20590 | -0.05853 |
| 4 | backward_elimination | 1 | paired | -0.13434 | -0.03214 |
| 4 | best_party | 1 | paired | -0.04787 | +0.00044 |
| 4 | cost_aware | 1 | paired | -0.04787 | +0.00044 |
| 4 | diversity_selection | 1 | paired | -0.13434 | -0.03214 |
| 4 | dynamic_selection | 1 | paired | -0.16019 | -0.04482 |
| 4 | equal_weights | 1 | paired | -0.14673 | -0.02551 |
| 4 | exhaustive_selection | 1 | paired | -0.13434 | -0.03214 |
| 4 | forward_selection | 1 | paired | -0.13434 | -0.03214 |
| 4 | learned_weights | 1 | paired | -0.05204 | -0.00148 |
| 4 | stacking | 1 | paired | -0.08764 | -0.00335 |
| 4 | threshold | 1 | paired | -0.04787 | +0.00044 |
| 4 | top_k | 1 | paired | -0.13434 | -0.03214 |
| 5 | backward_elimination | 6 | paired | -0.04088 | -0.01429 |
| 5 | best_party | 6 | paired | -0.04088 | -0.01429 |
| 5 | cost_aware | 6 | paired | -0.04088 | -0.01429 |
| 5 | diversity_selection | 6 | paired | -0.04088 | -0.01429 |
| 5 | dynamic_selection | 6 | paired | -0.08096 | -0.01605 |
| 5 | equal_weights | 6 | paired | -0.09059 | -0.01110 |
| 5 | exhaustive_selection | 6 | paired | -0.04088 | -0.01429 |
| 5 | forward_selection | 6 | paired | -0.04088 | -0.01429 |
| 5 | learned_weights | 6 | paired | -0.04011 | -0.01393 |
| 5 | stacking | 6 | paired | -0.06610 | +0.00138 |
| 5 | threshold | 6 | paired | -0.04088 | -0.01429 |
| 5 | top_k | 6 | paired | -0.04088 | -0.01429 |
| 8 | – | 7 | paired | -0.07942 | -0.00441 |
| 9 | backward_elimination | 7 | paired | -0.03785 | +0.00120 |
| 9 | best_party | 7 | paired | -0.04701 | -0.00697 |
| 9 | cost_aware | 7 | paired | -0.04701 | -0.00697 |
| 9 | diversity_selection | 7 | paired | -0.12077 | -0.02027 |
| 9 | dynamic_selection | 7 | paired | -0.09589 | -0.01899 |
| 9 | equal_weights | 7 | paired | -0.10044 | -0.01167 |
| 9 | exhaustive_selection | 7 | paired | -0.03785 | +0.00120 |
| 9 | forward_selection | 7 | paired | -0.03785 | +0.00120 |
| 9 | learned_weights | 7 | paired | -0.10713 | -0.01010 |
| 9 | stacking | 7 | paired | -0.06036 | -0.00336 |
| 9 | threshold | 7 | paired | -0.03785 | +0.00120 |
| 9 | top_k | 7 | paired | -0.03785 | +0.00120 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04220 | -0.00421 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04525 | -0.00694 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07102 | -0.01507 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09866 | -0.02223 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11234 | -0.02662 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07137 | -0.00178 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07102 | -0.01507 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07102 | -0.01507 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06643 | -0.00851 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16606 | -0.04870 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11259 | -0.01609 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04525 | -0.00694 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07102 | -0.01507 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.5612 | 1.9584 | – | – | – |
| 2 | – | – | 0.0193 | 1.6424 | – | – | – |
| 3 | – | – | 0.0185 | 1.9009 | – | – | – |
| 4 | – | – | 20.9872 | – | backward_elimination 3.4883, best_party 1.5873, cost_aware 1.6298, diversity_selection 3.2679, dynamic_selection 5.0390, equal_weights 4.9991, exhaustive_selection 3.2366, forward_selection 3.2469, learned_weights 5.0569, stacking 5.0719, threshold 1.6494, top_k 3.3474 | – | – |
| 5 | – | – | 20.0143 | – | backward_elimination 1.7357, best_party 1.6839, cost_aware 1.6728, diversity_selection 1.6832, dynamic_selection 5.2900, equal_weights 5.0509, exhaustive_selection 1.6444, forward_selection 1.6944, learned_weights 5.2330, stacking 5.3262, threshold 1.6886, top_k 1.6309 | – | – |
| 6 | – | – | 19.8806 | 1.9553 | – | – | – |
| 7 | – | – | 20.0109 | 2.0605 | – | – | – |
| 8 | – | – | 0.0200 | 1.7636 | – | – | – |
| 9 | – | – | 22.2648 | – | backward_elimination 3.2797, best_party 1.7185, cost_aware 1.7312, diversity_selection 3.5922, dynamic_selection 5.3472, equal_weights 5.2180, exhaustive_selection 3.4257, forward_selection 3.5428, learned_weights 5.5606, stacking 5.4094, threshold 3.3122, top_k 3.3471 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
