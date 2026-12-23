# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84245 | 0.85471 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87911 | 0.88821 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85243 | 0.86357 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85875 | 0.86807 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87911 | 0.88821 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89198 | 0.90193 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88752 | 0.89708 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87911 | 0.88821 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87911 | 0.88821 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87261 | 0.88244 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88811 | 0.89758 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88752 | 0.89708 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88752 | 0.89708 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88590 | 0.89455 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83162 | 0.84130 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83162 | 0.84130 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88590 | 0.89455 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88959 | 0.89855 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88532 | 0.89421 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88590 | 0.89455 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88590 | 0.89455 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86158 | 0.87073 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88859 | 0.89738 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88532 | 0.89421 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88590 | 0.89455 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86845 | 0.87734 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.75674 | 0.76660 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80360 | 0.81089 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86845 | 0.87734 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88846 | 0.89753 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88303 | 0.89183 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86845 | 0.87734 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86845 | 0.87734 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80695 | 0.81630 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88283 | 0.89203 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88303 | 0.89183 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80360 | 0.81089 |
| 7 | unsw-nb15-binary | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87589 | 0.88557 |
| 8 | unsw-nb15-binary | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81720 | 0.82849 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02265 | -0.01950 |
| 3 | backward_elimination | 2 | paired | +0.01401 | +0.01400 |
| 3 | best_party | 2 | paired | -0.01267 | -0.01064 |
| 3 | cost_aware | 2 | paired | -0.00635 | -0.00614 |
| 3 | diversity_selection | 2 | paired | +0.01401 | +0.01400 |
| 3 | dynamic_selection | 2 | paired | +0.02688 | +0.02772 |
| 3 | equal_weights | 2 | paired | +0.02242 | +0.02287 |
| 3 | exhaustive_selection | 2 | paired | +0.01401 | +0.01400 |
| 3 | forward_selection | 2 | paired | +0.01401 | +0.01400 |
| 3 | learned_weights | 2 | paired | +0.00752 | +0.00823 |
| 3 | stacking | 2 | paired | +0.02301 | +0.02337 |
| 3 | threshold | 2 | paired | +0.02242 | +0.02287 |
| 3 | top_k | 2 | paired | +0.02242 | +0.02287 |
| 5 | backward_elimination | 4 | paired | +0.02024 | +0.01977 |
| 5 | best_party | 4 | paired | -0.03404 | -0.03347 |
| 5 | cost_aware | 4 | paired | -0.03404 | -0.03347 |
| 5 | diversity_selection | 4 | paired | +0.02024 | +0.01977 |
| 5 | dynamic_selection | 4 | paired | +0.02393 | +0.02378 |
| 5 | equal_weights | 4 | paired | +0.01966 | +0.01943 |
| 5 | exhaustive_selection | 4 | paired | +0.02024 | +0.01977 |
| 5 | forward_selection | 4 | paired | +0.02024 | +0.01977 |
| 5 | learned_weights | 4 | paired | -0.00408 | -0.00404 |
| 5 | stacking | 4 | paired | +0.02293 | +0.02261 |
| 5 | threshold | 4 | paired | +0.01966 | +0.01943 |
| 5 | top_k | 4 | paired | +0.02024 | +0.01977 |
| 6 | backward_elimination | 9 | paired | +0.00256 | +0.00236 |
| 6 | best_party | 9 | paired | -0.10915 | -0.10838 |
| 6 | cost_aware | 9 | paired | -0.06229 | -0.06409 |
| 6 | diversity_selection | 9 | paired | +0.00256 | +0.00236 |
| 6 | dynamic_selection | 9 | paired | +0.02257 | +0.02254 |
| 6 | equal_weights | 9 | paired | +0.01714 | +0.01685 |
| 6 | exhaustive_selection | 9 | paired | +0.00256 | +0.00236 |
| 6 | forward_selection | 9 | paired | +0.00256 | +0.00236 |
| 6 | learned_weights | 9 | paired | -0.05894 | -0.05869 |
| 6 | stacking | 9 | paired | +0.01694 | +0.01704 |
| 6 | threshold | 9 | paired | +0.01714 | +0.01685 |
| 6 | top_k | 9 | paired | -0.06229 | -0.06409 |
| 7 | – | 4 | paired | +0.01023 | +0.01079 |
| 8 | – | 9 | paired | -0.04869 | -0.04650 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01227 | +0.01204 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05195 | -0.05083 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02096 | +0.02101 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01850 | -0.01817 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00654 | -0.00715 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02446 | +0.02468 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01227 | +0.01204 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01227 | +0.01204 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03423 | -0.03457 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02037 | -0.01840 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01227 | +0.01204 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01974 | +0.01972 |
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01974 | +0.01972 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1207 | 92.4435 | – | 3428352 | – |
| 2 | – | – | 0.9009 | 290.7604 | – | – | – |
| 3 | – | – | 1.9252 | – | backward_elimination 360.6785, best_party 92.6367, cost_aware 151.9597, diversity_selection 370.2335, dynamic_selection 455.7756, equal_weights 455.4564, exhaustive_selection 368.4248, forward_selection 327.1217, learned_weights 405.5192, stacking 431.1441, threshold 399.3325, top_k 451.0817 | 25219072 | – |
| 4 | – | – | 0.9774 | 256.3153 | – | – | – |
| 5 | – | – | 1.5843 | – | backward_elimination 262.2034, best_party 87.7592, cost_aware 64.3790, diversity_selection 259.1567, dynamic_selection 274.6264, equal_weights 424.0506, exhaustive_selection 255.2649, forward_selection 274.1539, learned_weights 450.0648, stacking 392.2648, threshold 440.6582, top_k 270.8448 | 25079808 | – |
| 6 | – | – | 1.7645 | – | backward_elimination 271.9983, best_party 89.3824, cost_aware 173.0831, diversity_selection 240.1407, dynamic_selection 460.3958, equal_weights 425.9609, exhaustive_selection 260.8400, forward_selection 249.9010, learned_weights 419.0482, stacking 427.3348, threshold 479.0105, top_k 195.4194 | 25280512 | – |
| 7 | – | – | 0.0820 | 86.3322 | – | 3547136 | – |
| 8 | – | – | 0.1312 | 88.1357 | – | 4071424 | – |
| 9 | – | – | 0.8336 | 288.2435 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
