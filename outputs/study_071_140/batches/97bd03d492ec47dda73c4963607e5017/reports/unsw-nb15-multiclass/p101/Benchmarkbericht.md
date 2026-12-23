# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29492 | 0.65005 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29492 | 0.65005 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29492 | 0.65005 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28631 | 0.65858 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26222 | 0.63805 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28520 | 0.66086 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29492 | 0.65005 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29492 | 0.65005 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27648 | 0.64576 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34547 | 0.71443 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28631 | 0.65858 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29492 | 0.65005 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26594 | 0.61496 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29116 | 0.65296 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30542 | 0.67985 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29116 | 0.65296 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30542 | 0.67985 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30542 | 0.67985 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26964 | 0.64748 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28788 | 0.66826 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30542 | 0.67985 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30542 | 0.67985 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30368 | 0.67546 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35030 | 0.71364 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30542 | 0.67985 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30542 | 0.67985 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28907 | 0.66553 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27290 | 0.62832 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27290 | 0.62832 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28907 | 0.66553 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.26706 | 0.65247 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30710 | 0.68675 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28907 | 0.66553 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28907 | 0.66553 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29752 | 0.67071 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34094 | 0.71238 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30710 | 0.68675 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30710 | 0.68675 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27376 | 0.64438 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.04437 | -0.05932 |
| 1 | best_party | 5 | paired | -0.04437 | -0.05932 |
| 1 | cost_aware | 5 | paired | -0.04437 | -0.05932 |
| 1 | diversity_selection | 5 | paired | -0.05298 | -0.05079 |
| 1 | dynamic_selection | 5 | paired | -0.07707 | -0.07131 |
| 1 | equal_weights | 5 | paired | -0.05409 | -0.04851 |
| 1 | exhaustive_selection | 5 | paired | -0.04437 | -0.05932 |
| 1 | forward_selection | 5 | paired | -0.04437 | -0.05932 |
| 1 | learned_weights | 5 | paired | -0.06281 | -0.06361 |
| 1 | stacking | 5 | paired | +0.00618 | +0.00506 |
| 1 | threshold | 5 | paired | -0.05298 | -0.05079 |
| 1 | top_k | 5 | paired | -0.04437 | -0.05932 |
| 2 | – | 5 | paired | -0.07335 | -0.09440 |
| 3 | – | 6 | paired | -0.04926 | -0.05476 |
| 4 | backward_elimination | 6 | paired | -0.03499 | -0.02787 |
| 4 | best_party | 6 | paired | -0.04926 | -0.05476 |
| 4 | cost_aware | 6 | paired | -0.03499 | -0.02787 |
| 4 | diversity_selection | 6 | paired | -0.03499 | -0.02787 |
| 4 | dynamic_selection | 6 | paired | -0.07077 | -0.06024 |
| 4 | equal_weights | 6 | paired | -0.05253 | -0.03945 |
| 4 | exhaustive_selection | 6 | paired | -0.03499 | -0.02787 |
| 4 | forward_selection | 6 | paired | -0.03499 | -0.02787 |
| 4 | learned_weights | 6 | paired | -0.03673 | -0.03226 |
| 4 | stacking | 6 | paired | +0.00989 | +0.00592 |
| 4 | threshold | 6 | paired | -0.03499 | -0.02787 |
| 4 | top_k | 6 | paired | -0.03499 | -0.02787 |
| 7 | backward_elimination | 9 | paired | -0.05115 | -0.04244 |
| 7 | best_party | 9 | paired | -0.06732 | -0.07965 |
| 7 | cost_aware | 9 | paired | -0.06732 | -0.07965 |
| 7 | diversity_selection | 9 | paired | -0.05115 | -0.04244 |
| 7 | dynamic_selection | 9 | paired | -0.07316 | -0.05550 |
| 7 | equal_weights | 9 | paired | -0.03312 | -0.02122 |
| 7 | exhaustive_selection | 9 | paired | -0.05115 | -0.04244 |
| 7 | forward_selection | 9 | paired | -0.05115 | -0.04244 |
| 7 | learned_weights | 9 | paired | -0.04270 | -0.03726 |
| 7 | stacking | 9 | paired | +0.00072 | +0.00441 |
| 7 | threshold | 9 | paired | -0.03312 | -0.02122 |
| 7 | top_k | 9 | paired | -0.03312 | -0.02122 |
| 8 | – | 9 | paired | -0.06646 | -0.06359 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04658 | -0.03639 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04350 | -0.04321 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05365 | -0.06458 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04036 | -0.03329 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04350 | -0.04321 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04637 | -0.04037 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04741 | -0.04438 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03749 | -0.03614 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06302 | -0.07092 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04889 | -0.05561 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00559 | +0.00513 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07366 | -0.06235 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04350 | -0.04321 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.9881 | – | backward_elimination 0.4512, best_party 0.4174, cost_aware 0.4039, diversity_selection 0.8351, dynamic_selection 1.2681, equal_weights 1.1692, exhaustive_selection 0.3893, forward_selection 0.3660, learned_weights 1.1619, stacking 1.1044, threshold 0.7624, top_k 0.4107 | – | – |
| 2 | – | – | 0.0133 | 0.4475 | – | – | – |
| 3 | – | – | 0.0147 | 0.4708 | – | – | – |
| 4 | – | – | 42.9567 | – | backward_elimination 0.8245, best_party 0.3962, cost_aware 0.8181, diversity_selection 0.7940, dynamic_selection 1.2736, equal_weights 1.1775, exhaustive_selection 0.8131, forward_selection 0.8492, learned_weights 1.1967, stacking 1.2257, threshold 0.8019, top_k 0.8045 | – | – |
| 5 | – | – | 173.4604 | 0.5356 | – | – | – |
| 6 | – | – | 147.8571 | 0.5386 | – | – | – |
| 7 | – | – | 45.9811 | – | backward_elimination 0.8350, best_party 0.3892, cost_aware 0.3949, diversity_selection 0.8025, dynamic_selection 1.2035, equal_weights 1.1773, exhaustive_selection 0.8599, forward_selection 0.7765, learned_weights 1.1712, stacking 1.1670, threshold 1.1546, top_k 1.1495 | – | – |
| 8 | – | – | 0.0141 | 0.5044 | – | – | – |
| 9 | – | – | 124.1277 | 0.6191 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
