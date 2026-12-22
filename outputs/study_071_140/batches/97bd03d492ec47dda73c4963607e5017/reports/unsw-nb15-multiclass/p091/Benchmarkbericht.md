# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31929 | 0.70078 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32337 | 0.69773 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32337 | 0.69773 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31929 | 0.70078 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.28528 | 0.66579 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31929 | 0.70078 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31929 | 0.70078 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31929 | 0.70078 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32316 | 0.69977 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34735 | 0.71801 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31929 | 0.70078 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31929 | 0.70078 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.29398 | 0.65951 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.28280 | 0.63416 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31809 | 0.69467 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31482 | 0.67820 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31482 | 0.67820 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31809 | 0.69467 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.28382 | 0.66139 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31809 | 0.69467 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31809 | 0.69467 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31809 | 0.69467 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31897 | 0.69487 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33866 | 0.72376 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31482 | 0.67820 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31809 | 0.69467 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.28381 | 0.65687 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30862 | 0.67748 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30523 | 0.66967 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34211 | 0.71527 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31496 | 0.67079 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.27049 | 0.64878 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.02000 | -0.00858 |
| 1 | best_party | 5 | paired | -0.01592 | -0.01163 |
| 1 | cost_aware | 5 | paired | -0.01592 | -0.01163 |
| 1 | diversity_selection | 5 | paired | -0.02000 | -0.00858 |
| 1 | dynamic_selection | 5 | paired | -0.05401 | -0.04358 |
| 1 | equal_weights | 5 | paired | -0.02000 | -0.00858 |
| 1 | exhaustive_selection | 5 | paired | -0.02000 | -0.00858 |
| 1 | forward_selection | 5 | paired | -0.02000 | -0.00858 |
| 1 | learned_weights | 5 | paired | -0.01613 | -0.00959 |
| 1 | stacking | 5 | paired | +0.00806 | +0.00864 |
| 1 | threshold | 5 | paired | -0.02000 | -0.00858 |
| 1 | top_k | 5 | paired | -0.02000 | -0.00858 |
| 2 | – | 8 | paired | -0.04624 | -0.04845 |
| 3 | – | 5 | paired | -0.05649 | -0.07520 |
| 4 | backward_elimination | 6 | paired | -0.02232 | -0.01304 |
| 4 | best_party | 6 | paired | -0.02559 | -0.02951 |
| 4 | cost_aware | 6 | paired | -0.02559 | -0.02951 |
| 4 | diversity_selection | 6 | paired | -0.02232 | -0.01304 |
| 4 | dynamic_selection | 6 | paired | -0.05659 | -0.04633 |
| 4 | equal_weights | 6 | paired | -0.02232 | -0.01304 |
| 4 | exhaustive_selection | 6 | paired | -0.02232 | -0.01304 |
| 4 | forward_selection | 6 | paired | -0.02232 | -0.01304 |
| 4 | learned_weights | 6 | paired | -0.02144 | -0.01284 |
| 4 | stacking | 6 | paired | -0.00176 | +0.01604 |
| 4 | threshold | 6 | paired | -0.02559 | -0.02951 |
| 4 | top_k | 6 | paired | -0.02232 | -0.01304 |
| 7 | backward_elimination | 8 | paired | -0.02526 | -0.03718 |
| 7 | best_party | 8 | paired | -0.02526 | -0.03718 |
| 7 | cost_aware | 8 | paired | -0.02526 | -0.03718 |
| 7 | diversity_selection | 8 | paired | -0.02526 | -0.03718 |
| 7 | dynamic_selection | 8 | paired | -0.05641 | -0.05109 |
| 7 | equal_weights | 8 | paired | -0.03160 | -0.03049 |
| 7 | exhaustive_selection | 8 | paired | -0.02526 | -0.03718 |
| 7 | forward_selection | 8 | paired | -0.02526 | -0.03718 |
| 7 | learned_weights | 8 | paired | -0.03499 | -0.03830 |
| 7 | stacking | 8 | paired | +0.00189 | +0.00730 |
| 7 | threshold | 8 | paired | -0.02526 | -0.03718 |
| 7 | top_k | 8 | paired | -0.02526 | -0.03718 |
| 9 | – | 6 | paired | -0.06992 | -0.05894 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02253 | -0.01960 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02253 | -0.01960 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02253 | -0.01960 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02419 | -0.02025 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00273 | +0.01066 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05755 | -0.06087 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02253 | -0.01960 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02464 | -0.01737 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02253 | -0.01960 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02226 | -0.02611 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02362 | -0.02509 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05567 | -0.04700 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02226 | -0.02611 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 49.1124 | – | backward_elimination 0.9891, best_party 0.4436, cost_aware 0.4269, diversity_selection 0.8711, dynamic_selection 0.8566, equal_weights 0.8651, exhaustive_selection 0.8971, forward_selection 0.8851, learned_weights 0.8376, stacking 0.8888, threshold 0.8758, top_k 0.9241 | – | – |
| 2 | – | – | 0.0149 | 0.4726 | – | – | – |
| 3 | – | – | 0.0131 | 0.4750 | – | – | – |
| 4 | – | – | 75.3472 | – | backward_elimination 0.8279, best_party 0.3980, cost_aware 0.3793, diversity_selection 0.7310, dynamic_selection 0.8284, equal_weights 0.8074, exhaustive_selection 0.7954, forward_selection 0.7762, learned_weights 0.8388, stacking 0.8439, threshold 0.4694, top_k 0.8041 | – | – |
| 5 | – | – | 119.3094 | 0.5373 | – | – | – |
| 6 | – | – | 184.4376 | 0.5884 | – | – | – |
| 7 | – | – | 90.2722 | – | backward_elimination 0.4284, best_party 0.4303, cost_aware 0.4762, diversity_selection 0.4091, dynamic_selection 0.8482, equal_weights 0.8278, exhaustive_selection 0.4209, forward_selection 0.3966, learned_weights 0.8062, stacking 0.7998, threshold 0.3999, top_k 0.3984 | – | – |
| 8 | – | – | 121.0864 | 0.5581 | – | – | – |
| 9 | – | – | 0.0159 | 0.5291 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
