# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35814 | 0.72668 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35814 | 0.72668 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35814 | 0.72668 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35814 | 0.72668 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33933 | 0.70973 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35763 | 0.72891 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35814 | 0.72668 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35814 | 0.72668 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37706 | 0.74454 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.41851 | 0.75522 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37623 | 0.74411 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35814 | 0.72668 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29387 | 0.66868 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30655 | 0.68287 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36209 | 0.71449 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35042 | 0.72069 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.43502 | 0.76201 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42078 | 0.74529 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30897 | 0.69065 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39412 | 0.73838 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39412 | 0.73838 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39412 | 0.73838 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39412 | 0.73838 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34592 | 0.72445 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35648 | 0.73601 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39412 | 0.73838 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39412 | 0.73838 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39296 | 0.73846 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.41920 | 0.75544 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37232 | 0.74048 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39412 | 0.73838 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.03218 | -0.01892 |
| 1 | best_party | 3 | paired | -0.03218 | -0.01892 |
| 1 | cost_aware | 3 | paired | -0.03218 | -0.01892 |
| 1 | diversity_selection | 3 | paired | -0.03218 | -0.01892 |
| 1 | dynamic_selection | 3 | paired | -0.05100 | -0.03587 |
| 1 | equal_weights | 3 | paired | -0.03269 | -0.01669 |
| 1 | exhaustive_selection | 3 | paired | -0.03218 | -0.01892 |
| 1 | forward_selection | 3 | paired | -0.03218 | -0.01892 |
| 1 | learned_weights | 3 | paired | -0.01327 | -0.00106 |
| 1 | stacking | 3 | paired | +0.02819 | +0.00962 |
| 1 | threshold | 3 | paired | -0.01409 | -0.00149 |
| 1 | top_k | 3 | paired | -0.03218 | -0.01892 |
| 2 | – | 3 | paired | -0.09646 | -0.07692 |
| 4 | – | 9 | paired | -0.07950 | -0.06088 |
| 5 | backward_elimination | 9 | paired | +0.03472 | +0.00155 |
| 5 | best_party | 9 | paired | +0.03472 | +0.00155 |
| 5 | cost_aware | 9 | paired | +0.03472 | +0.00155 |
| 5 | diversity_selection | 9 | paired | +0.03472 | +0.00155 |
| 5 | dynamic_selection | 9 | paired | -0.02396 | -0.02925 |
| 5 | equal_weights | 9 | paired | -0.03563 | -0.02306 |
| 5 | exhaustive_selection | 9 | paired | +0.03472 | +0.00155 |
| 5 | forward_selection | 9 | paired | +0.03472 | +0.00155 |
| 5 | learned_weights | 9 | paired | +0.03472 | +0.00155 |
| 5 | stacking | 9 | paired | +0.04897 | +0.01826 |
| 5 | threshold | 9 | paired | +0.03472 | +0.00155 |
| 5 | top_k | 9 | paired | +0.03472 | +0.00155 |
| 7 | – | 6 | paired | -0.06646 | -0.05407 |
| 8 | backward_elimination | 6 | paired | +0.01869 | -0.00634 |
| 8 | best_party | 6 | paired | +0.01869 | -0.00634 |
| 8 | cost_aware | 6 | paired | +0.01869 | -0.00634 |
| 8 | diversity_selection | 6 | paired | +0.01869 | -0.00634 |
| 8 | dynamic_selection | 6 | paired | -0.02951 | -0.02027 |
| 8 | equal_weights | 6 | paired | -0.01896 | -0.00871 |
| 8 | exhaustive_selection | 6 | paired | +0.01869 | -0.00634 |
| 8 | forward_selection | 6 | paired | +0.01869 | -0.00634 |
| 8 | learned_weights | 6 | paired | +0.01753 | -0.00626 |
| 8 | stacking | 6 | paired | +0.04377 | +0.01072 |
| 8 | threshold | 6 | paired | -0.00311 | -0.00424 |
| 8 | top_k | 6 | paired | +0.01869 | -0.00634 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00708 | -0.00791 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00708 | -0.00791 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00708 | -0.00791 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00708 | -0.00791 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02909 | -0.01616 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01300 | -0.00192 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00708 | -0.00791 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04031 | +0.01287 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00584 | -0.00140 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00708 | -0.00791 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08081 | -0.06395 |
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00708 | -0.00791 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03482 | -0.02846 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.8467 | – | backward_elimination 1.0939, best_party 0.9585, cost_aware 0.9507, diversity_selection 0.9524, dynamic_selection 2.9604, equal_weights 3.0953, exhaustive_selection 1.0430, forward_selection 1.0069, learned_weights 2.8589, stacking 2.8958, threshold 2.0091, top_k 0.9013 | – | – |
| 2 | – | – | 0.0383 | 1.0605 | – | – | – |
| 3 | – | – | 5.7130 | 1.2711 | – | – | – |
| 4 | – | – | 0.0411 | 1.0087 | – | – | – |
| 5 | – | – | 10.8474 | – | backward_elimination 1.1491, best_party 1.0375, cost_aware 1.0060, diversity_selection 0.9851, dynamic_selection 2.8835, equal_weights 2.8245, exhaustive_selection 1.0150, forward_selection 1.0187, learned_weights 2.9423, stacking 2.7908, threshold 0.9817, top_k 0.9886 | – | – |
| 6 | – | – | 5.4026 | 1.2490 | – | – | – |
| 7 | – | – | 0.0427 | 1.0886 | – | – | – |
| 8 | – | – | 11.2117 | – | backward_elimination 1.0697, best_party 1.0560, cost_aware 1.0396, diversity_selection 1.0196, dynamic_selection 3.0138, equal_weights 2.9697, exhaustive_selection 1.0565, forward_selection 1.0821, learned_weights 3.1596, stacking 3.0261, threshold 1.9621, top_k 1.0664 | – | – |
| 9 | – | – | 5.5177 | 1.2258 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
