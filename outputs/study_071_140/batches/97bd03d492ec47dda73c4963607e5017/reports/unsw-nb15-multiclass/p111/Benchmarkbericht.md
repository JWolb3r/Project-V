# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22758 | 0.60565 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22758 | 0.60565 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22758 | 0.60565 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22758 | 0.60565 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16283 | 0.54788 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16685 | 0.54887 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22758 | 0.60565 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22758 | 0.60565 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20806 | 0.60097 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.34404 | 0.70771 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22229 | 0.61569 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22758 | 0.60565 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16591 | 0.55165 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19070 | 0.57546 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28074 | 0.68299 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33052 | 0.71279 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 2 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28137 | 0.68218 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.26459 | 0.61634 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18146 | 0.56986 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20363 | 0.58582 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24793 | 0.62217 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33874 | 0.70604 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |
| 5 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19938 | 0.54687 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 8 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17105 | 0.51046 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25671 | 0.63362 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.11171 | -0.10372 |
| 1 | best_party | 3 | paired | -0.11171 | -0.10372 |
| 1 | cost_aware | 3 | paired | -0.11171 | -0.10372 |
| 1 | diversity_selection | 3 | paired | -0.11171 | -0.10372 |
| 1 | dynamic_selection | 3 | paired | -0.17646 | -0.16149 |
| 1 | equal_weights | 3 | paired | -0.17244 | -0.16049 |
| 1 | exhaustive_selection | 3 | paired | -0.11171 | -0.10372 |
| 1 | forward_selection | 3 | paired | -0.11171 | -0.10372 |
| 1 | learned_weights | 3 | paired | -0.13123 | -0.10839 |
| 1 | stacking | 3 | paired | +0.00475 | -0.00165 |
| 1 | threshold | 3 | paired | -0.11700 | -0.09368 |
| 1 | top_k | 3 | paired | -0.11171 | -0.10372 |
| 2 | backward_elimination | 4 | paired | -0.05904 | -0.02553 |
| 2 | best_party | 4 | paired | -0.05904 | -0.02553 |
| 2 | cost_aware | 4 | paired | -0.05904 | -0.02553 |
| 2 | diversity_selection | 4 | paired | -0.05904 | -0.02553 |
| 2 | dynamic_selection | 4 | paired | -0.17450 | -0.15607 |
| 2 | equal_weights | 4 | paired | -0.14971 | -0.13226 |
| 2 | exhaustive_selection | 4 | paired | -0.05904 | -0.02553 |
| 2 | forward_selection | 4 | paired | -0.05904 | -0.02553 |
| 2 | learned_weights | 4 | paired | -0.05967 | -0.02473 |
| 2 | stacking | 4 | paired | -0.00989 | +0.00508 |
| 2 | threshold | 4 | paired | -0.05904 | -0.02553 |
| 2 | top_k | 4 | paired | -0.05904 | -0.02553 |
| 5 | backward_elimination | 7 | paired | -0.07563 | -0.09163 |
| 5 | best_party | 7 | paired | -0.08351 | -0.07435 |
| 5 | cost_aware | 7 | paired | -0.08351 | -0.07435 |
| 5 | diversity_selection | 7 | paired | -0.08351 | -0.07435 |
| 5 | dynamic_selection | 7 | paired | -0.15876 | -0.13811 |
| 5 | equal_weights | 7 | paired | -0.13659 | -0.12214 |
| 5 | exhaustive_selection | 7 | paired | -0.08351 | -0.07435 |
| 5 | forward_selection | 7 | paired | -0.08351 | -0.07435 |
| 5 | learned_weights | 7 | paired | -0.09229 | -0.08580 |
| 5 | stacking | 7 | paired | -0.00148 | -0.00193 |
| 5 | threshold | 7 | paired | -0.08351 | -0.07435 |
| 5 | top_k | 7 | paired | -0.08351 | -0.07435 |
| 6 | – | 4 | paired | -0.14104 | -0.16085 |
| 8 | – | 3 | paired | -0.16824 | -0.19890 |
| 9 | – | 7 | paired | -0.08351 | -0.07435 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08475 | -0.06787 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08475 | -0.06787 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08475 | -0.06787 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08475 | -0.06787 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00221 | +0.00050 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09440 | -0.07297 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13093 | -0.14470 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08652 | -0.06452 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08213 | -0.07363 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08475 | -0.06787 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15292 | -0.13830 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16991 | -0.15189 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08475 | -0.06787 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 33.3362 | – | backward_elimination 0.4853, best_party 0.3998, cost_aware 0.3710, diversity_selection 0.3660, dynamic_selection 1.9026, equal_weights 1.7840, exhaustive_selection 0.3560, forward_selection 0.3553, learned_weights 1.7686, stacking 1.8317, threshold 0.7449, top_k 0.3582 | – | – |
| 2 | – | – | 28.3516 | – | backward_elimination 0.3865, best_party 0.3821, cost_aware 0.3816, diversity_selection 0.3739, dynamic_selection 1.8384, equal_weights 1.7490, exhaustive_selection 0.3691, forward_selection 0.3635, learned_weights 1.7384, stacking 1.7822, threshold 0.3603, top_k 0.3649 | – | – |
| 3 | – | – | 164.0499 | 0.5258 | – | – | – |
| 4 | – | – | 152.8290 | 0.5452 | – | – | – |
| 5 | – | – | 24.0715 | – | backward_elimination 1.1193, best_party 0.3557, cost_aware 0.3553, diversity_selection 0.3591, dynamic_selection 1.8005, equal_weights 1.8075, exhaustive_selection 0.3550, forward_selection 0.4438, learned_weights 1.9622, stacking 1.8707, threshold 0.3613, top_k 0.3504 | – | – |
| 6 | – | – | 0.0144 | 0.4890 | – | – | – |
| 7 | – | – | 118.2825 | 0.5895 | – | – | – |
| 8 | – | – | 0.0132 | 0.4139 | – | – | – |
| 9 | – | – | 0.0129 | 0.4450 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
