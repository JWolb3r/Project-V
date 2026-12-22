# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39910 | 0.57119 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31492 | 0.55268 |
| 4 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50590 | 0.68730 |
| 4 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39044 | 0.57280 |
| 4 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50160 | 0.67073 |
| 4 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50590 | 0.68730 |
| 4 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52354 | 0.70233 |
| 4 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49937 | 0.68318 |
| 4 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50590 | 0.68730 |
| 4 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50590 | 0.68730 |
| 4 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48854 | 0.67041 |
| 4 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65264 | 0.74653 |
| 4 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46632 | 0.64916 |
| 4 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50160 | 0.67073 |
| 5 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50813 | 0.68382 |
| 5 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44777 | 0.59430 |
| 5 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50373 | 0.67380 |
| 5 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50813 | 0.68382 |
| 5 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52322 | 0.70435 |
| 5 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49435 | 0.68237 |
| 5 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50813 | 0.68382 |
| 5 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50813 | 0.68382 |
| 5 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49530 | 0.67090 |
| 5 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.64784 | 0.74402 |
| 5 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44777 | 0.59430 |
| 5 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50813 | 0.68382 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33754 | 0.57119 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51166 | 0.69263 |
| 9 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39126 | 0.57644 |
| 9 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51084 | 0.68948 |
| 9 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51166 | 0.69263 |
| 9 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52543 | 0.70459 |
| 9 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50240 | 0.68940 |
| 9 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51166 | 0.69263 |
| 9 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51166 | 0.69263 |
| 9 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48540 | 0.67025 |
| 9 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65798 | 0.74653 |
| 9 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51084 | 0.68948 |
| 9 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51166 | 0.69263 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.26518 | -0.18100 |
| 3 | – | 6 | paired | -0.35593 | -0.20483 |
| 4 | backward_elimination | 6 | paired | -0.16495 | -0.07022 |
| 4 | best_party | 6 | paired | -0.28041 | -0.18471 |
| 4 | cost_aware | 6 | paired | -0.16925 | -0.08678 |
| 4 | diversity_selection | 6 | paired | -0.16495 | -0.07022 |
| 4 | dynamic_selection | 6 | paired | -0.14732 | -0.05519 |
| 4 | equal_weights | 6 | paired | -0.17148 | -0.07434 |
| 4 | exhaustive_selection | 6 | paired | -0.16495 | -0.07022 |
| 4 | forward_selection | 6 | paired | -0.16495 | -0.07022 |
| 4 | learned_weights | 6 | paired | -0.18231 | -0.08710 |
| 4 | stacking | 6 | paired | -0.01822 | -0.01099 |
| 4 | threshold | 6 | paired | -0.20453 | -0.10835 |
| 4 | top_k | 6 | paired | -0.16925 | -0.08678 |
| 5 | backward_elimination | 8 | paired | -0.15419 | -0.07086 |
| 5 | best_party | 8 | paired | -0.21454 | -0.16039 |
| 5 | cost_aware | 8 | paired | -0.15859 | -0.08088 |
| 5 | diversity_selection | 8 | paired | -0.15419 | -0.07086 |
| 5 | dynamic_selection | 8 | paired | -0.13910 | -0.05034 |
| 5 | equal_weights | 8 | paired | -0.16796 | -0.07232 |
| 5 | exhaustive_selection | 8 | paired | -0.15419 | -0.07086 |
| 5 | forward_selection | 8 | paired | -0.15419 | -0.07086 |
| 5 | learned_weights | 8 | paired | -0.16702 | -0.08379 |
| 5 | stacking | 8 | paired | -0.01448 | -0.01067 |
| 5 | threshold | 8 | paired | -0.21454 | -0.16039 |
| 5 | top_k | 8 | paired | -0.15419 | -0.07086 |
| 7 | – | 8 | paired | -0.32477 | -0.18350 |
| 9 | backward_elimination | 2 | paired | -0.15262 | -0.05955 |
| 9 | best_party | 2 | paired | -0.27302 | -0.17574 |
| 9 | cost_aware | 2 | paired | -0.15344 | -0.06270 |
| 9 | diversity_selection | 2 | paired | -0.15262 | -0.05955 |
| 9 | dynamic_selection | 2 | paired | -0.13885 | -0.04759 |
| 9 | equal_weights | 2 | paired | -0.16189 | -0.06278 |
| 9 | exhaustive_selection | 2 | paired | -0.15262 | -0.05955 |
| 9 | forward_selection | 2 | paired | -0.15262 | -0.05955 |
| 9 | learned_weights | 2 | paired | -0.17888 | -0.08193 |
| 9 | stacking | 2 | paired | -0.00630 | -0.00566 |
| 9 | threshold | 2 | paired | -0.15344 | -0.06270 |
| 9 | top_k | 2 | paired | -0.15262 | -0.05955 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19084 | -0.11048 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15869 | -0.07240 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16711 | -0.06981 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25599 | -0.17362 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.31530 | -0.18978 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14176 | -0.05104 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16043 | -0.07679 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01300 | -0.00910 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17607 | -0.08428 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15725 | -0.06688 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0047 | 0.0253 | – | – | – |
| 2 | – | – | 13.4993 | 0.0438 | – | – | – |
| 3 | – | – | 0.0058 | 0.0285 | – | – | – |
| 4 | – | – | 8.4356 | – | backward_elimination 0.0564, best_party 0.0143, cost_aware 0.0401, diversity_selection 0.0527, dynamic_selection 0.0700, equal_weights 0.0811, exhaustive_selection 0.0519, forward_selection 0.0528, learned_weights 0.0772, stacking 0.0697, threshold 0.0311, top_k 0.0410 | – | – |
| 5 | – | – | 6.3129 | – | backward_elimination 0.0544, best_party 0.0165, cost_aware 0.0545, diversity_selection 0.0950, dynamic_selection 0.1088, equal_weights 0.0836, exhaustive_selection 0.0604, forward_selection 0.0579, learned_weights 0.0720, stacking 0.0996, threshold 0.0194, top_k 0.0746 | – | – |
| 6 | – | – | 15.8871 | 0.0602 | – | – | – |
| 7 | – | – | 0.0045 | 0.0240 | – | – | – |
| 8 | – | – | 12.8920 | 0.0426 | – | – | – |
| 9 | – | – | 6.5698 | – | backward_elimination 0.0897, best_party 0.0267, cost_aware 0.1391, diversity_selection 0.0934, dynamic_selection 0.1546, equal_weights 0.0891, exhaustive_selection 0.0662, forward_selection 0.0688, learned_weights 0.0835, stacking 0.0846, threshold 0.0432, top_k 0.0580 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
