# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83012 | 0.98738 |
| 1 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79172 | 0.98562 |
| 1 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83012 | 0.98738 |
| 1 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83234 | 0.98750 |
| 1 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82732 | 0.98725 |
| 1 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86009 | 0.98881 |
| 1 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83012 | 0.98738 |
| 1 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83234 | 0.98750 |
| 2 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81711 | 0.98656 |
| 3 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 4 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 5 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83130 | 0.98762 |
| 6 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82348 | 0.98650 |
| 6 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82348 | 0.98650 |
| 6 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82348 | 0.98650 |
| 6 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81196 | 0.98675 |
| 6 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83130 | 0.98762 |
| 6 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82789 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82348 | 0.98650 |
| 6 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82562 | 0.98719 |
| 6 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86460 | 0.98913 |
| 6 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83130 | 0.98762 |
| 6 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82789 | 0.98738 |
| 7 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76535 | 0.98344 |
| 8 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79984 | 0.98513 |
| 9 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82212 | 0.98719 |
| 9 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84076 | 0.98769 |
| 9 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84076 | 0.98769 |
| 9 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84076 | 0.98769 |
| 9 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79795 | 0.98625 |
| 9 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98756 |
| 9 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84076 | 0.98769 |
| 9 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84076 | 0.98769 |
| 9 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84145 | 0.98831 |
| 9 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86339 | 0.98944 |
| 9 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82675 | 0.98756 |
| 9 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84076 | 0.98769 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00201 | +0.00038 |
| 1 | best_party | 3 | paired | -0.02307 | -0.00094 |
| 1 | cost_aware | 3 | paired | -0.02307 | -0.00094 |
| 1 | diversity_selection | 3 | paired | -0.02307 | -0.00094 |
| 1 | dynamic_selection | 3 | paired | -0.04041 | -0.00138 |
| 1 | equal_weights | 3 | paired | -0.00201 | +0.00038 |
| 1 | exhaustive_selection | 3 | paired | +0.00021 | +0.00050 |
| 1 | forward_selection | 3 | paired | -0.02307 | -0.00094 |
| 1 | learned_weights | 3 | paired | -0.00481 | +0.00025 |
| 1 | stacking | 3 | paired | +0.02796 | +0.00181 |
| 1 | threshold | 3 | paired | -0.00201 | +0.00038 |
| 1 | top_k | 3 | paired | +0.00021 | +0.00050 |
| 2 | – | 5 | paired | -0.01571 | -0.00081 |
| 6 | backward_elimination | 5 | paired | -0.00153 | +0.00025 |
| 6 | best_party | 5 | paired | -0.00934 | -0.00087 |
| 6 | cost_aware | 5 | paired | -0.00934 | -0.00087 |
| 6 | diversity_selection | 5 | paired | -0.00934 | -0.00087 |
| 6 | dynamic_selection | 5 | paired | -0.02086 | -0.00062 |
| 6 | equal_weights | 5 | paired | -0.00153 | +0.00025 |
| 6 | exhaustive_selection | 5 | paired | -0.00493 | +0.00000 |
| 6 | forward_selection | 5 | paired | -0.00934 | -0.00087 |
| 6 | learned_weights | 5 | paired | -0.00720 | -0.00019 |
| 6 | stacking | 5 | paired | +0.03178 | +0.00175 |
| 6 | threshold | 5 | paired | -0.00153 | +0.00025 |
| 6 | top_k | 5 | paired | -0.00493 | +0.00000 |
| 7 | – | 3 | paired | -0.06678 | -0.00356 |
| 8 | – | 4 | paired | -0.03585 | -0.00262 |
| 9 | backward_elimination | 4 | paired | -0.01357 | -0.00056 |
| 9 | best_party | 4 | paired | +0.00506 | -0.00006 |
| 9 | cost_aware | 4 | paired | +0.00506 | -0.00006 |
| 9 | diversity_selection | 4 | paired | +0.00506 | -0.00006 |
| 9 | dynamic_selection | 4 | paired | -0.03775 | -0.00150 |
| 9 | equal_weights | 4 | paired | -0.00895 | -0.00019 |
| 9 | exhaustive_selection | 4 | paired | +0.00506 | -0.00006 |
| 9 | forward_selection | 4 | paired | +0.00506 | -0.00006 |
| 9 | learned_weights | 4 | paired | +0.00575 | +0.00056 |
| 9 | stacking | 4 | paired | +0.02770 | +0.00169 |
| 9 | threshold | 4 | paired | -0.00895 | -0.00019 |
| 9 | top_k | 4 | paired | +0.00506 | -0.00006 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00011 | +0.00015 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00570 | +0.00002 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00011 | +0.00015 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03945 | -0.00233 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02915 | +0.00175 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00209 | +0.00021 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03301 | -0.00117 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00416 | +0.00015 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00416 | +0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.0882 | – | backward_elimination 25.2988, best_party 4.6965, cost_aware 6.3387, diversity_selection 7.1051, dynamic_selection 21.5056, equal_weights 37.2202, exhaustive_selection 16.2528, forward_selection 5.7017, learned_weights 31.3154, stacking 26.5341, threshold 27.6739, top_k 20.2740 | 23539712 | – |
| 2 | – | – | 0.1898 | 5.9654 | – | 4665344 | – |
| 3 | – | – | 1.8231 | 16.8851 | – | – | – |
| 4 | – | – | 1.4205 | 16.3082 | – | – | – |
| 5 | – | – | 2.9256 | 15.4723 | – | – | – |
| 6 | – | – | 3.9683 | – | backward_elimination 29.5265, best_party 7.2100, cost_aware 8.0966, diversity_selection 7.8716, dynamic_selection 24.7775, equal_weights 32.0406, exhaustive_selection 17.2949, forward_selection 4.6972, learned_weights 27.4390, stacking 27.6973, threshold 30.9921, top_k 20.0377 | 23355392 | – |
| 7 | – | – | 0.1654 | 7.1266 | – | 4329472 | – |
| 8 | – | – | 0.2650 | 5.8766 | – | 3981312 | – |
| 9 | – | – | 3.9855 | – | backward_elimination 18.2423, best_party 5.1589, cost_aware 4.2975, diversity_selection 5.0524, dynamic_selection 28.0618, equal_weights 29.4029, exhaustive_selection 7.2077, forward_selection 7.7058, learned_weights 30.0541, stacking 27.5862, threshold 31.2365, top_k 8.3729 | 23756800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
