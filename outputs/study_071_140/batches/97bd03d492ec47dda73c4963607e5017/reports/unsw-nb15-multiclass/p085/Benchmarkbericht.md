# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36109 | 0.72242 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29776 | 0.67742 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33701 | 0.71655 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35085 | 0.73640 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44015 | 0.75592 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40044 | 0.74712 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41477 | 0.75244 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34239 | 0.70644 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35416 | 0.73046 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36109 | 0.72242 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36109 | 0.72242 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36109 | 0.72242 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31981 | 0.69522 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34467 | 0.72224 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36109 | 0.72242 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36109 | 0.72242 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36061 | 0.75321 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42874 | 0.76097 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35416 | 0.73046 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36109 | 0.72242 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39934 | 0.74050 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40346 | 0.75217 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40346 | 0.75217 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39934 | 0.74050 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34342 | 0.71486 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35039 | 0.72656 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39934 | 0.74050 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39934 | 0.74050 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40056 | 0.75176 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44625 | 0.76707 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39870 | 0.75220 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40346 | 0.75217 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02923 | -0.02318 |
| 2 | – | 6 | paired | -0.07767 | -0.06730 |
| 4 | backward_elimination | 6 | paired | +0.03934 | +0.00772 |
| 4 | best_party | 6 | paired | +0.03934 | +0.00772 |
| 4 | cost_aware | 6 | paired | +0.03934 | +0.00772 |
| 4 | diversity_selection | 6 | paired | +0.03934 | +0.00772 |
| 4 | dynamic_selection | 6 | paired | -0.03842 | -0.02817 |
| 4 | equal_weights | 6 | paired | -0.02459 | -0.00832 |
| 4 | exhaustive_selection | 6 | paired | +0.03934 | +0.00772 |
| 4 | forward_selection | 6 | paired | +0.03934 | +0.00772 |
| 4 | learned_weights | 6 | paired | +0.03934 | +0.00772 |
| 4 | stacking | 6 | paired | +0.06471 | +0.01120 |
| 4 | threshold | 6 | paired | +0.02501 | +0.00240 |
| 4 | top_k | 6 | paired | +0.03934 | +0.00772 |
| 5 | – | 7 | paired | -0.04366 | -0.03730 |
| 8 | backward_elimination | 3 | paired | -0.03616 | -0.01514 |
| 8 | best_party | 3 | paired | -0.02923 | -0.02318 |
| 8 | cost_aware | 3 | paired | -0.02923 | -0.02318 |
| 8 | diversity_selection | 3 | paired | -0.02923 | -0.02318 |
| 8 | dynamic_selection | 3 | paired | -0.07052 | -0.05038 |
| 8 | equal_weights | 3 | paired | -0.04565 | -0.02336 |
| 8 | exhaustive_selection | 3 | paired | -0.02923 | -0.02318 |
| 8 | forward_selection | 3 | paired | -0.02923 | -0.02318 |
| 8 | learned_weights | 3 | paired | -0.02971 | +0.00761 |
| 8 | stacking | 3 | paired | +0.03842 | +0.01537 |
| 8 | threshold | 3 | paired | -0.03616 | -0.01514 |
| 8 | top_k | 3 | paired | -0.02923 | -0.02318 |
| 9 | backward_elimination | 7 | paired | +0.01329 | -0.00325 |
| 9 | best_party | 7 | paired | +0.01740 | +0.00842 |
| 9 | cost_aware | 7 | paired | +0.01740 | +0.00842 |
| 9 | diversity_selection | 7 | paired | +0.01329 | -0.00325 |
| 9 | dynamic_selection | 7 | paired | -0.04264 | -0.02888 |
| 9 | equal_weights | 7 | paired | -0.03566 | -0.01719 |
| 9 | exhaustive_selection | 7 | paired | +0.01329 | -0.00325 |
| 9 | forward_selection | 7 | paired | +0.01329 | -0.00325 |
| 9 | learned_weights | 7 | paired | +0.01451 | +0.00801 |
| 9 | stacking | 7 | paired | +0.06020 | +0.02333 |
| 9 | threshold | 7 | paired | +0.01265 | +0.00846 |
| 9 | top_k | 7 | paired | +0.01740 | +0.00842 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05019 | -0.04260 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00917 | -0.00235 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03530 | -0.01629 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05052 | -0.03581 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00804 | +0.00778 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00780 | -0.00624 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00917 | -0.00235 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05444 | +0.01663 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00549 | -0.00355 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00780 | -0.00624 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00780 | -0.00624 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00917 | -0.00235 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00050 | -0.00143 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0418 | 1.0582 | – | – | – |
| 2 | – | – | 0.0370 | 1.0216 | – | – | – |
| 3 | – | – | 5.4979 | 1.2049 | – | – | – |
| 4 | – | – | 17.5138 | – | backward_elimination 1.0083, best_party 0.9087, cost_aware 0.8775, diversity_selection 0.9155, dynamic_selection 4.7948, equal_weights 4.8248, exhaustive_selection 0.9164, forward_selection 0.9165, learned_weights 4.6617, stacking 4.8168, threshold 1.9468, top_k 0.9701 | – | – |
| 5 | – | – | 0.0471 | 1.1646 | – | – | – |
| 6 | – | – | 5.8464 | 1.2702 | – | – | – |
| 7 | – | – | 5.7125 | 1.1466 | – | – | – |
| 8 | – | – | 16.3644 | – | backward_elimination 2.9440, best_party 0.9947, cost_aware 1.0476, diversity_selection 1.0042, dynamic_selection 4.9350, equal_weights 4.8762, exhaustive_selection 1.0020, forward_selection 1.0087, learned_weights 4.7264, stacking 4.9414, threshold 2.8763, top_k 0.9830 | – | – |
| 9 | – | – | 16.3342 | – | backward_elimination 2.0826, best_party 0.9821, cost_aware 0.9893, diversity_selection 2.0251, dynamic_selection 4.8463, equal_weights 4.7732, exhaustive_selection 2.0384, forward_selection 2.0355, learned_weights 4.8396, stacking 4.6713, threshold 1.9490, top_k 1.0683 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
