# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32934 | 0.67858 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35390 | 0.70409 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.45922 | 0.72832 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43051 | 0.74779 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46595 | 0.72072 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 4 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27039 | 0.61809 |
| 5 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42648 | 0.73594 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42985 | 0.71743 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42985 | 0.71743 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42648 | 0.73594 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35007 | 0.69567 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39065 | 0.72094 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42648 | 0.73594 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42648 | 0.73594 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42801 | 0.73667 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42647 | 0.74907 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42648 | 0.73594 |
| 6 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42648 | 0.73594 |
| 7 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30050 | 0.64608 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41816 | 0.72713 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.40899 | 0.71999 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.40899 | 0.71999 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41816 | 0.72713 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34348 | 0.70009 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39007 | 0.72734 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41816 | 0.72713 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41816 | 0.72713 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.40995 | 0.73737 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42225 | 0.74829 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41816 | 0.72713 |
| 8 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41816 | 0.72713 |
| 9 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36048 | 0.68341 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.07466 | +0.00192 |
| 1 | best_party | 2 | paired | +0.07466 | +0.00192 |
| 1 | cost_aware | 2 | paired | +0.07466 | +0.00192 |
| 1 | diversity_selection | 2 | paired | +0.07466 | +0.00192 |
| 1 | dynamic_selection | 2 | paired | -0.06196 | -0.04022 |
| 1 | equal_weights | 2 | paired | -0.03740 | -0.01471 |
| 1 | exhaustive_selection | 2 | paired | +0.07466 | +0.00192 |
| 1 | forward_selection | 2 | paired | +0.07466 | +0.00192 |
| 1 | learned_weights | 2 | paired | +0.06792 | +0.00952 |
| 1 | stacking | 2 | paired | +0.03922 | +0.02899 |
| 1 | threshold | 2 | paired | +0.07466 | +0.00192 |
| 1 | top_k | 2 | paired | +0.07466 | +0.00192 |
| 4 | – | 5 | paired | -0.11416 | -0.10017 |
| 6 | backward_elimination | 5 | paired | +0.04193 | +0.01768 |
| 6 | best_party | 5 | paired | +0.04530 | -0.00083 |
| 6 | cost_aware | 5 | paired | +0.04530 | -0.00083 |
| 6 | diversity_selection | 5 | paired | +0.04193 | +0.01768 |
| 6 | dynamic_selection | 5 | paired | -0.03448 | -0.02260 |
| 6 | equal_weights | 5 | paired | +0.00610 | +0.00267 |
| 6 | exhaustive_selection | 5 | paired | +0.04193 | +0.01768 |
| 6 | forward_selection | 5 | paired | +0.04193 | +0.01768 |
| 6 | learned_weights | 5 | paired | +0.04346 | +0.01841 |
| 6 | stacking | 5 | paired | +0.04192 | +0.03080 |
| 6 | threshold | 5 | paired | +0.04193 | +0.01768 |
| 6 | top_k | 5 | paired | +0.04193 | +0.01768 |
| 7 | – | 3 | paired | -0.08618 | -0.07275 |
| 8 | backward_elimination | 3 | paired | +0.03149 | +0.00830 |
| 8 | best_party | 3 | paired | +0.02232 | +0.00116 |
| 8 | cost_aware | 3 | paired | +0.02232 | +0.00116 |
| 8 | diversity_selection | 3 | paired | +0.03149 | +0.00830 |
| 8 | dynamic_selection | 3 | paired | -0.04319 | -0.01874 |
| 8 | equal_weights | 3 | paired | +0.00340 | +0.00851 |
| 8 | exhaustive_selection | 3 | paired | +0.03149 | +0.00830 |
| 8 | forward_selection | 3 | paired | +0.03149 | +0.00830 |
| 8 | learned_weights | 3 | paired | +0.02328 | +0.01854 |
| 8 | stacking | 3 | paired | +0.03557 | +0.02946 |
| 8 | threshold | 3 | paired | +0.03149 | +0.00830 |
| 8 | top_k | 3 | paired | +0.03149 | +0.00830 |
| 9 | – | 2 | paired | -0.03081 | -0.03539 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04936 | +0.00930 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04742 | +0.00075 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03890 | +0.02975 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04936 | +0.00930 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04936 | +0.00930 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07705 | -0.06944 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04936 | +0.00930 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04742 | +0.00075 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04489 | +0.01549 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04654 | -0.02719 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04936 | +0.00930 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00930 | -0.00118 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04936 | +0.00930 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.0647 | – | backward_elimination 212.5436, best_party 221.5703, cost_aware 211.3222, diversity_selection 206.6739, dynamic_selection 312.3808, equal_weights 313.6956, exhaustive_selection 212.5900, forward_selection 210.7793, learned_weights 403.5948, stacking 170.6322, threshold 189.4952, top_k 212.0161 | 24952832 | – |
| 2 | – | – | 0.8892 | 273.4169 | – | – | – |
| 3 | – | – | 0.7807 | 271.9014 | – | – | – |
| 4 | – | – | 0.1407 | 8.9689 | – | 3440640 | – |
| 5 | – | – | 0.7802 | 268.4308 | – | – | – |
| 6 | – | – | 3.2690 | – | backward_elimination 219.6982, best_party 211.4316, cost_aware 207.2265, diversity_selection 207.1415, dynamic_selection 292.7058, equal_weights 290.0672, exhaustive_selection 245.7075, forward_selection 229.5573, learned_weights 305.2393, stacking 312.9437, threshold 215.4678, top_k 216.4368 | 24788992 | – |
| 7 | – | – | 0.1062 | 12.6186 | – | 4890624 | – |
| 8 | – | – | 3.3127 | – | backward_elimination 208.2371, best_party 8.0396, cost_aware 8.8707, diversity_selection 216.2095, dynamic_selection 311.4202, equal_weights 306.2188, exhaustive_selection 198.6619, forward_selection 200.9125, learned_weights 311.9305, stacking 331.4360, threshold 230.2913, top_k 248.8840 | 25853952 | – |
| 9 | – | – | 0.1001 | 71.0652 | – | 3436544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
