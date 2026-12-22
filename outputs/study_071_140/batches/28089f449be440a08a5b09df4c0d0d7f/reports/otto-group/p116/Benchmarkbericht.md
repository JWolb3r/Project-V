# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31492 | 0.55268 |
| 2 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39910 | 0.57119 |
| 3 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 4 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33754 | 0.57119 |
| 5 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51166 | 0.69263 |
| 5 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39126 | 0.57644 |
| 5 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51084 | 0.68948 |
| 5 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51166 | 0.69263 |
| 5 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52543 | 0.70459 |
| 5 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50240 | 0.68940 |
| 5 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51166 | 0.69263 |
| 5 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51166 | 0.69263 |
| 5 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48540 | 0.67025 |
| 5 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65798 | 0.74653 |
| 5 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51084 | 0.68948 |
| 5 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51166 | 0.69263 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50590 | 0.68730 |
| 7 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39044 | 0.57280 |
| 7 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50160 | 0.67073 |
| 7 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50590 | 0.68730 |
| 7 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52354 | 0.70233 |
| 7 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49937 | 0.68318 |
| 7 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50590 | 0.68730 |
| 7 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50590 | 0.68730 |
| 7 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48854 | 0.67041 |
| 7 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65264 | 0.74653 |
| 7 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46632 | 0.64916 |
| 7 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50160 | 0.67073 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50813 | 0.68382 |
| 9 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44777 | 0.59430 |
| 9 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50373 | 0.67380 |
| 9 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50813 | 0.68382 |
| 9 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52322 | 0.70435 |
| 9 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49435 | 0.68237 |
| 9 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50813 | 0.68382 |
| 9 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50813 | 0.68382 |
| 9 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49530 | 0.67090 |
| 9 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64784 | 0.74402 |
| 9 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44777 | 0.59430 |
| 9 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50813 | 0.68382 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.35593 | -0.20483 |
| 2 | – | 3 | paired | -0.26518 | -0.18100 |
| 4 | – | 8 | paired | -0.32477 | -0.18350 |
| 5 | backward_elimination | 3 | paired | -0.15262 | -0.05955 |
| 5 | best_party | 3 | paired | -0.27302 | -0.17574 |
| 5 | cost_aware | 3 | paired | -0.15344 | -0.06270 |
| 5 | diversity_selection | 3 | paired | -0.15262 | -0.05955 |
| 5 | dynamic_selection | 3 | paired | -0.13885 | -0.04759 |
| 5 | equal_weights | 3 | paired | -0.16189 | -0.06278 |
| 5 | exhaustive_selection | 3 | paired | -0.15262 | -0.05955 |
| 5 | forward_selection | 3 | paired | -0.15262 | -0.05955 |
| 5 | learned_weights | 3 | paired | -0.17888 | -0.08193 |
| 5 | stacking | 3 | paired | -0.00630 | -0.00566 |
| 5 | threshold | 3 | paired | -0.15344 | -0.06270 |
| 5 | top_k | 3 | paired | -0.15262 | -0.05955 |
| 7 | backward_elimination | 6 | paired | -0.16495 | -0.07022 |
| 7 | best_party | 6 | paired | -0.28041 | -0.18471 |
| 7 | cost_aware | 6 | paired | -0.16925 | -0.08678 |
| 7 | diversity_selection | 6 | paired | -0.16495 | -0.07022 |
| 7 | dynamic_selection | 6 | paired | -0.14732 | -0.05519 |
| 7 | equal_weights | 6 | paired | -0.17148 | -0.07434 |
| 7 | exhaustive_selection | 6 | paired | -0.16495 | -0.07022 |
| 7 | forward_selection | 6 | paired | -0.16495 | -0.07022 |
| 7 | learned_weights | 6 | paired | -0.18231 | -0.08710 |
| 7 | stacking | 6 | paired | -0.01822 | -0.01099 |
| 7 | threshold | 6 | paired | -0.20453 | -0.10835 |
| 7 | top_k | 6 | paired | -0.16925 | -0.08678 |
| 9 | backward_elimination | 8 | paired | -0.15419 | -0.07086 |
| 9 | best_party | 8 | paired | -0.21454 | -0.16039 |
| 9 | cost_aware | 8 | paired | -0.15859 | -0.08088 |
| 9 | diversity_selection | 8 | paired | -0.15419 | -0.07086 |
| 9 | dynamic_selection | 8 | paired | -0.13910 | -0.05034 |
| 9 | equal_weights | 8 | paired | -0.16796 | -0.07232 |
| 9 | exhaustive_selection | 8 | paired | -0.15419 | -0.07086 |
| 9 | forward_selection | 8 | paired | -0.15419 | -0.07086 |
| 9 | learned_weights | 8 | paired | -0.16702 | -0.08379 |
| 9 | stacking | 8 | paired | -0.01448 | -0.01067 |
| 9 | threshold | 8 | paired | -0.21454 | -0.16039 |
| 9 | top_k | 8 | paired | -0.15419 | -0.07086 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31530 | -0.18978 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17607 | -0.08428 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25599 | -0.17362 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19084 | -0.11048 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14176 | -0.05104 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16043 | -0.07679 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15869 | -0.07240 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16711 | -0.06981 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01300 | -0.00910 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0044 | 0.0233 | – | – | – |
| 2 | – | – | 0.0048 | 0.0256 | – | – | – |
| 3 | – | – | 13.7015 | 0.0395 | – | – | – |
| 4 | – | – | 0.0057 | 0.0290 | – | – | – |
| 5 | – | – | 6.4522 | – | backward_elimination 0.0571, best_party 0.0140, cost_aware 0.0408, diversity_selection 0.0557, dynamic_selection 0.0702, equal_weights 0.0754, exhaustive_selection 0.0686, forward_selection 0.0536, learned_weights 0.0817, stacking 0.1334, threshold 0.0749, top_k 0.0757 | – | – |
| 6 | – | – | 16.2006 | 0.0450 | – | – | – |
| 7 | – | – | 8.3951 | – | backward_elimination 0.0601, best_party 0.0151, cost_aware 0.0441, diversity_selection 0.0658, dynamic_selection 0.0957, equal_weights 0.0836, exhaustive_selection 0.0706, forward_selection 0.0699, learned_weights 0.1035, stacking 0.1148, threshold 0.0694, top_k 0.0704 | – | – |
| 8 | – | – | 13.0143 | 0.0417 | – | – | – |
| 9 | – | – | 6.2620 | – | backward_elimination 0.0743, best_party 0.0173, cost_aware 0.0531, diversity_selection 0.0763, dynamic_selection 0.0888, equal_weights 0.0755, exhaustive_selection 0.0578, forward_selection 0.0590, learned_weights 0.0660, stacking 0.0667, threshold 0.0144, top_k 0.0706 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
