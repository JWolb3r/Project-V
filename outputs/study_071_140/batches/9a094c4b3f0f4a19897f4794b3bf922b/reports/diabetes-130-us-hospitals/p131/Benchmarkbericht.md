# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34245 | 0.56552 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29707 | 0.56048 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31622 | 0.56895 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34713 | 0.57805 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40082 | 0.59082 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37364 | 0.57619 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32566 | 0.55666 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30092 | 0.56535 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31989 | 0.57274 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34999 | 0.58195 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.40114 | 0.58909 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 8 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37446 | 0.57776 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36441 | 0.57317 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36441 | 0.57317 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36441 | 0.57317 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36441 | 0.57317 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30451 | 0.56710 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32112 | 0.57243 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36441 | 0.57317 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36441 | 0.57317 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34566 | 0.57978 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39379 | 0.58926 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34697 | 0.57825 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36441 | 0.57317 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.05357 | -0.02468 |
| 2 | backward_elimination | 4 | paired | -0.02189 | -0.01258 |
| 2 | best_party | 4 | paired | -0.02189 | -0.01258 |
| 2 | cost_aware | 4 | paired | -0.02189 | -0.01258 |
| 2 | diversity_selection | 4 | paired | -0.02189 | -0.01258 |
| 2 | dynamic_selection | 4 | paired | -0.09846 | -0.02828 |
| 2 | equal_weights | 4 | paired | -0.07930 | -0.01982 |
| 2 | exhaustive_selection | 4 | paired | -0.02189 | -0.01258 |
| 2 | forward_selection | 4 | paired | -0.02189 | -0.01258 |
| 2 | learned_weights | 4 | paired | -0.04840 | -0.01072 |
| 2 | stacking | 4 | paired | +0.00529 | +0.00206 |
| 2 | threshold | 4 | paired | -0.02189 | -0.01258 |
| 2 | top_k | 4 | paired | -0.02189 | -0.01258 |
| 3 | – | 4 | paired | -0.06987 | -0.03210 |
| 7 | backward_elimination | 5 | paired | -0.01930 | -0.01453 |
| 7 | best_party | 5 | paired | -0.01930 | -0.01453 |
| 7 | cost_aware | 5 | paired | -0.01930 | -0.01453 |
| 7 | diversity_selection | 5 | paired | -0.01930 | -0.01453 |
| 7 | dynamic_selection | 5 | paired | -0.09284 | -0.02695 |
| 7 | equal_weights | 5 | paired | -0.07386 | -0.01956 |
| 7 | exhaustive_selection | 5 | paired | -0.01930 | -0.01453 |
| 7 | forward_selection | 5 | paired | -0.01930 | -0.01453 |
| 7 | learned_weights | 5 | paired | -0.04376 | -0.01035 |
| 7 | stacking | 5 | paired | +0.00738 | -0.00320 |
| 7 | threshold | 5 | paired | -0.01930 | -0.01453 |
| 7 | top_k | 5 | paired | -0.01930 | -0.01453 |
| 8 | – | 5 | paired | -0.01930 | -0.01453 |
| 9 | backward_elimination | 6 | paired | -0.03160 | -0.01703 |
| 9 | best_party | 6 | paired | -0.03160 | -0.01703 |
| 9 | cost_aware | 6 | paired | -0.03160 | -0.01703 |
| 9 | diversity_selection | 6 | paired | -0.03160 | -0.01703 |
| 9 | dynamic_selection | 6 | paired | -0.09150 | -0.02310 |
| 9 | equal_weights | 6 | paired | -0.07489 | -0.01777 |
| 9 | exhaustive_selection | 6 | paired | -0.03160 | -0.01703 |
| 9 | forward_selection | 6 | paired | -0.03160 | -0.01703 |
| 9 | learned_weights | 6 | paired | -0.05036 | -0.01041 |
| 9 | stacking | 6 | paired | -0.00223 | -0.00094 |
| 9 | threshold | 6 | paired | -0.04904 | -0.01194 |
| 9 | top_k | 6 | paired | -0.03160 | -0.01703 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02426 | -0.01471 |
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03007 | -0.01302 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02426 | -0.01471 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02426 | -0.01471 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09426 | -0.02611 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02426 | -0.01471 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02426 | -0.01471 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00348 | -0.00069 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04751 | -0.01049 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02426 | -0.01471 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04758 | -0.02377 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07602 | -0.01905 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02426 | -0.01471 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0493 | 0.2060 | – | – | – |
| 2 | – | – | 11.9861 | – | backward_elimination 0.1994, best_party 0.1888, cost_aware 0.1870, diversity_selection 0.1836, dynamic_selection 0.5650, equal_weights 0.5643, exhaustive_selection 0.1908, forward_selection 0.1852, learned_weights 0.5528, stacking 0.5542, threshold 0.2075, top_k 0.1902 | – | – |
| 3 | – | – | 0.0291 | 0.2325 | – | – | – |
| 4 | – | – | 12.1113 | 0.2678 | – | – | – |
| 5 | – | – | 12.5709 | 0.2518 | – | – | – |
| 6 | – | – | 12.9381 | 0.2688 | – | – | – |
| 7 | – | – | 12.3570 | – | backward_elimination 0.1797, best_party 0.1846, cost_aware 0.1831, diversity_selection 0.1798, dynamic_selection 0.5553, equal_weights 0.5515, exhaustive_selection 0.1851, forward_selection 0.1746, learned_weights 0.5493, stacking 0.5220, threshold 0.1705, top_k 0.1813 | – | – |
| 8 | – | – | 0.0169 | 0.1871 | – | – | – |
| 9 | – | – | 11.6997 | – | backward_elimination 0.2051, best_party 0.2018, cost_aware 0.1944, diversity_selection 0.1858, dynamic_selection 0.5401, equal_weights 0.5666, exhaustive_selection 0.1973, forward_selection 0.2044, learned_weights 0.5464, stacking 0.5650, threshold 0.3818, top_k 0.1975 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
