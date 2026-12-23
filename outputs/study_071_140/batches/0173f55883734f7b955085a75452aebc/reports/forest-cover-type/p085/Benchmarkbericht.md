# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25870 | 0.56681 |
| 2 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25649 | 0.54892 |
| 3 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43406 | 0.70540 |
| 3 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41855 | 0.70393 |
| 3 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41855 | 0.70393 |
| 3 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43406 | 0.70540 |
| 3 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44317 | 0.72767 |
| 3 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31365 | 0.68477 |
| 3 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43406 | 0.70540 |
| 3 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43406 | 0.70540 |
| 3 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41855 | 0.70393 |
| 3 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65224 | 0.75663 |
| 3 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41855 | 0.70393 |
| 3 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43406 | 0.70540 |
| 4 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.45868 | 0.74540 |
| 4 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32078 | 0.69029 |
| 4 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67580 | 0.77384 |
| 4 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 4 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50664 | 0.72216 |
| 5 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 6 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48285 | 0.75162 |
| 6 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32552 | 0.70036 |
| 6 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69753 | 0.78092 |
| 6 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 6 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57443 | 0.75512 |
| 7 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 9 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38041 | 0.60914 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.39392 | -0.21166 |
| 2 | – | 5 | paired | -0.39385 | -0.23622 |
| 3 | backward_elimination | 8 | paired | -0.21856 | -0.07306 |
| 3 | best_party | 8 | paired | -0.23407 | -0.07453 |
| 3 | cost_aware | 8 | paired | -0.23407 | -0.07453 |
| 3 | diversity_selection | 8 | paired | -0.21856 | -0.07306 |
| 3 | dynamic_selection | 8 | paired | -0.20945 | -0.05080 |
| 3 | equal_weights | 8 | paired | -0.33897 | -0.09370 |
| 3 | exhaustive_selection | 8 | paired | -0.21856 | -0.07306 |
| 3 | forward_selection | 8 | paired | -0.21856 | -0.07306 |
| 3 | learned_weights | 8 | paired | -0.23407 | -0.07453 |
| 3 | stacking | 8 | paired | -0.00038 | -0.02183 |
| 3 | threshold | 8 | paired | -0.23407 | -0.07453 |
| 3 | top_k | 8 | paired | -0.21856 | -0.07306 |
| 4 | backward_elimination | 7 | paired | -0.14384 | -0.06029 |
| 4 | best_party | 7 | paired | -0.14384 | -0.06029 |
| 4 | cost_aware | 7 | paired | -0.14384 | -0.06029 |
| 4 | diversity_selection | 7 | paired | -0.14384 | -0.06029 |
| 4 | dynamic_selection | 7 | paired | -0.19180 | -0.03705 |
| 4 | equal_weights | 7 | paired | -0.32970 | -0.09216 |
| 4 | exhaustive_selection | 7 | paired | -0.14384 | -0.06029 |
| 4 | forward_selection | 7 | paired | -0.14384 | -0.06029 |
| 4 | learned_weights | 7 | paired | -0.14384 | -0.06029 |
| 4 | stacking | 7 | paired | +0.02532 | -0.00861 |
| 4 | threshold | 7 | paired | -0.14384 | -0.06029 |
| 4 | top_k | 7 | paired | -0.14384 | -0.06029 |
| 6 | backward_elimination | 5 | paired | -0.07591 | -0.03003 |
| 6 | best_party | 5 | paired | -0.07591 | -0.03003 |
| 6 | cost_aware | 5 | paired | -0.07591 | -0.03003 |
| 6 | diversity_selection | 5 | paired | -0.07591 | -0.03003 |
| 6 | dynamic_selection | 5 | paired | -0.16749 | -0.03353 |
| 6 | equal_weights | 5 | paired | -0.32482 | -0.08478 |
| 6 | exhaustive_selection | 5 | paired | -0.07591 | -0.03003 |
| 6 | forward_selection | 5 | paired | -0.07591 | -0.03003 |
| 6 | learned_weights | 5 | paired | -0.07591 | -0.03003 |
| 6 | stacking | 5 | paired | +0.04719 | -0.00423 |
| 6 | threshold | 5 | paired | -0.07591 | -0.03003 |
| 6 | top_k | 5 | paired | -0.07591 | -0.03003 |
| 9 | – | 7 | paired | -0.27008 | -0.17331 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15127 | -0.05495 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33116 | -0.09021 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14610 | -0.05446 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14610 | -0.05446 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14610 | -0.05446 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18958 | -0.04046 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.35262 | -0.20706 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15127 | -0.05495 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02404 | -0.01155 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15127 | -0.05495 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14610 | -0.05446 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14610 | -0.05446 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15127 | -0.05495 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1296 | 1.1055 | – | – | – |
| 2 | – | – | 0.1749 | 0.9592 | – | – | – |
| 3 | – | – | 78.5988 | – | backward_elimination 1.7934, best_party 1.0309, cost_aware 1.0479, diversity_selection 1.7724, dynamic_selection 4.1200, equal_weights 3.9988, exhaustive_selection 1.6967, forward_selection 1.7124, learned_weights 4.0424, stacking 4.1788, threshold 1.0163, top_k 1.7841 | – | – |
| 4 | – | – | 77.3764 | – | backward_elimination 1.1809, best_party 1.3511, cost_aware 1.1991, diversity_selection 1.1099, dynamic_selection 4.2290, equal_weights 4.0985, exhaustive_selection 1.0314, forward_selection 1.0423, learned_weights 4.0720, stacking 4.3839, threshold 1.1456, top_k 1.0122 | – | – |
| 5 | – | – | 28.9803 | 1.0337 | – | – | – |
| 6 | – | – | 80.4135 | – | backward_elimination 1.0857, best_party 1.1766, cost_aware 1.0889, diversity_selection 1.0722, dynamic_selection 3.9116, equal_weights 3.9655, exhaustive_selection 1.0848, forward_selection 1.0708, learned_weights 3.9480, stacking 3.9713, threshold 1.1056, top_k 1.0751 | – | – |
| 7 | – | – | 30.6114 | 1.3075 | – | – | – |
| 8 | – | – | 29.2169 | 1.0191 | – | – | – |
| 9 | – | – | 0.1269 | 1.0480 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
