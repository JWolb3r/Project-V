# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25851 | 0.54419 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23490 | 0.54274 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23489 | 0.54269 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29305 | 0.56091 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38415 | 0.58801 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31046 | 0.56569 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23389 | 0.53954 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23399 | 0.53949 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38840 | 0.58725 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32374 | 0.56596 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23519 | 0.54351 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23583 | 0.54375 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30741 | 0.56577 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38376 | 0.58906 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32626 | 0.56700 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26389 | 0.54712 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | +0.01382 | -0.00296 |
| 3 | – | 9 | paired | -0.04789 | -0.02036 |
| 4 | backward_elimination | 1 | paired | +0.01415 | +0.00384 |
| 4 | best_party | 1 | paired | +0.01415 | +0.00384 |
| 4 | cost_aware | 1 | paired | +0.01415 | +0.00384 |
| 4 | diversity_selection | 1 | paired | +0.01415 | +0.00384 |
| 4 | dynamic_selection | 1 | paired | -0.06141 | -0.01911 |
| 4 | equal_weights | 1 | paired | -0.06142 | -0.01916 |
| 4 | exhaustive_selection | 1 | paired | +0.01415 | +0.00384 |
| 4 | forward_selection | 1 | paired | +0.01415 | +0.00384 |
| 4 | learned_weights | 1 | paired | -0.00325 | -0.00094 |
| 4 | stacking | 1 | paired | +0.08784 | +0.02616 |
| 4 | threshold | 1 | paired | +0.01415 | +0.00384 |
| 4 | top_k | 1 | paired | +0.01415 | +0.00384 |
| 5 | backward_elimination | 9 | paired | +0.01734 | +0.00142 |
| 5 | best_party | 9 | paired | +0.01734 | +0.00142 |
| 5 | cost_aware | 9 | paired | +0.01734 | +0.00142 |
| 5 | diversity_selection | 9 | paired | +0.01734 | +0.00142 |
| 5 | dynamic_selection | 9 | paired | -0.07251 | -0.02500 |
| 5 | equal_weights | 9 | paired | -0.07241 | -0.02505 |
| 5 | exhaustive_selection | 9 | paired | +0.01734 | +0.00142 |
| 5 | forward_selection | 9 | paired | +0.01734 | +0.00142 |
| 5 | learned_weights | 9 | paired | +0.01734 | +0.00142 |
| 5 | stacking | 9 | paired | +0.08200 | +0.02271 |
| 5 | threshold | 9 | paired | +0.01734 | +0.00142 |
| 5 | top_k | 9 | paired | +0.01734 | +0.00142 |
| 7 | backward_elimination | 6 | paired | +0.01382 | -0.00296 |
| 7 | best_party | 6 | paired | +0.01382 | -0.00296 |
| 7 | cost_aware | 6 | paired | +0.01382 | -0.00296 |
| 7 | diversity_selection | 6 | paired | +0.01382 | -0.00296 |
| 7 | dynamic_selection | 6 | paired | -0.07725 | -0.02645 |
| 7 | equal_weights | 6 | paired | -0.07661 | -0.02621 |
| 7 | exhaustive_selection | 6 | paired | +0.01382 | -0.00296 |
| 7 | forward_selection | 6 | paired | +0.01382 | -0.00296 |
| 7 | learned_weights | 6 | paired | -0.00503 | -0.00420 |
| 7 | stacking | 6 | paired | +0.07132 | +0.01910 |
| 7 | threshold | 6 | paired | +0.01382 | -0.00296 |
| 7 | top_k | 6 | paired | +0.01382 | -0.00296 |
| 8 | – | 1 | paired | -0.03241 | -0.01473 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.08039 | +0.02265 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07015 | -0.02348 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07039 | -0.02352 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00302 | -0.00124 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02216 | -0.01268 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01510 | +0.00077 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.4947 | 0.3780 | – | – | – |
| 2 | – | – | 0.0435 | 0.2893 | – | – | – |
| 3 | – | – | 0.0387 | 0.2871 | – | – | – |
| 4 | – | – | 12.6383 | – | backward_elimination 0.2291, best_party 0.2121, cost_aware 0.2094, diversity_selection 0.2101, dynamic_selection 1.0340, equal_weights 1.0075, exhaustive_selection 0.1975, forward_selection 0.1947, learned_weights 1.0129, stacking 0.9286, threshold 0.1827, top_k 0.1898 | – | – |
| 5 | – | – | 12.8704 | – | backward_elimination 0.2041, best_party 0.2016, cost_aware 0.2047, diversity_selection 0.2017, dynamic_selection 0.9807, equal_weights 0.9730, exhaustive_selection 0.2106, forward_selection 0.2062, learned_weights 0.9611, stacking 0.9584, threshold 0.2124, top_k 0.2147 | – | – |
| 6 | – | – | 7.5194 | 0.3803 | – | – | – |
| 7 | – | – | 13.4529 | – | backward_elimination 0.2059, best_party 0.2036, cost_aware 0.2059, diversity_selection 0.2067, dynamic_selection 1.0122, equal_weights 1.0124, exhaustive_selection 0.2194, forward_selection 0.2209, learned_weights 1.0519, stacking 1.1448, threshold 0.2259, top_k 0.2285 | – | – |
| 8 | – | – | 0.0366 | 0.2418 | – | – | – |
| 9 | – | – | 7.1967 | 0.3684 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
