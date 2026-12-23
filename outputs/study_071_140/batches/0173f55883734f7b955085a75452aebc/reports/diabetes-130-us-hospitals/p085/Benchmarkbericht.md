# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23419 | 0.53964 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23486 | 0.53973 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28762 | 0.55764 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38917 | 0.58739 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27326 | 0.55270 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31457 | 0.56332 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26238 | 0.54928 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29148 | 0.55456 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29148 | 0.55456 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29148 | 0.55456 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29148 | 0.55456 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23486 | 0.54264 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23529 | 0.54288 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29148 | 0.55456 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29148 | 0.55456 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27053 | 0.55293 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38727 | 0.58840 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27924 | 0.55702 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29148 | 0.55456 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29684 | 0.55998 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23498 | 0.54336 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23680 | 0.54405 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31064 | 0.56453 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38115 | 0.58536 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32670 | 0.56542 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.00817 | -0.00122 |
| 3 | backward_elimination | 9 | paired | +0.00817 | -0.00122 |
| 3 | best_party | 9 | paired | +0.00817 | -0.00122 |
| 3 | cost_aware | 9 | paired | +0.00817 | -0.00122 |
| 3 | diversity_selection | 9 | paired | +0.00817 | -0.00122 |
| 3 | dynamic_selection | 9 | paired | -0.07221 | -0.02491 |
| 3 | equal_weights | 9 | paired | -0.07154 | -0.02481 |
| 3 | exhaustive_selection | 9 | paired | +0.00817 | -0.00122 |
| 3 | forward_selection | 9 | paired | +0.00817 | -0.00122 |
| 3 | learned_weights | 9 | paired | -0.01879 | -0.00690 |
| 3 | stacking | 9 | paired | +0.08277 | +0.02285 |
| 3 | threshold | 9 | paired | -0.03314 | -0.01184 |
| 3 | top_k | 9 | paired | +0.00817 | -0.00122 |
| 4 | – | 5 | paired | -0.05006 | -0.02068 |
| 6 | backward_elimination | 2 | paired | -0.00483 | -0.00729 |
| 6 | best_party | 2 | paired | -0.00483 | -0.00729 |
| 6 | cost_aware | 2 | paired | -0.00483 | -0.00729 |
| 6 | diversity_selection | 2 | paired | -0.00483 | -0.00729 |
| 6 | dynamic_selection | 2 | paired | -0.06145 | -0.01921 |
| 6 | equal_weights | 2 | paired | -0.06101 | -0.01897 |
| 6 | exhaustive_selection | 2 | paired | -0.00483 | -0.00729 |
| 6 | forward_selection | 2 | paired | -0.00483 | -0.00729 |
| 6 | learned_weights | 2 | paired | -0.02578 | -0.00892 |
| 6 | stacking | 2 | paired | +0.09096 | +0.02655 |
| 6 | threshold | 2 | paired | -0.01706 | -0.00483 |
| 6 | top_k | 2 | paired | -0.00483 | -0.00729 |
| 7 | – | 2 | paired | +0.00053 | -0.00187 |
| 8 | backward_elimination | 5 | paired | +0.01426 | -0.00454 |
| 8 | best_party | 5 | paired | +0.01426 | -0.00454 |
| 8 | cost_aware | 5 | paired | +0.01426 | -0.00454 |
| 8 | diversity_selection | 5 | paired | +0.01426 | -0.00454 |
| 8 | dynamic_selection | 5 | paired | -0.07746 | -0.02660 |
| 8 | equal_weights | 5 | paired | -0.07564 | -0.02591 |
| 8 | exhaustive_selection | 5 | paired | +0.01426 | -0.00454 |
| 8 | forward_selection | 5 | paired | +0.01426 | -0.00454 |
| 8 | learned_weights | 5 | paired | -0.00180 | -0.00543 |
| 8 | stacking | 5 | paired | +0.06871 | +0.01540 |
| 8 | threshold | 5 | paired | +0.01426 | -0.00454 |
| 8 | top_k | 5 | paired | +0.01426 | -0.00454 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00587 | -0.00435 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00587 | -0.00435 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07037 | -0.02357 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00587 | -0.00435 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01379 | -0.00793 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00587 | -0.00435 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01198 | -0.00707 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00587 | -0.00435 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06940 | -0.02323 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01545 | -0.00708 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00587 | -0.00435 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08081 | +0.02160 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00587 | -0.00435 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0419 | 0.2949 | – | – | – |
| 2 | – | – | 7.3864 | 0.3754 | – | – | – |
| 3 | – | – | 12.2726 | – | backward_elimination 0.2489, best_party 0.2600, cost_aware 0.2434, diversity_selection 0.2385, dynamic_selection 1.1034, equal_weights 1.0365, exhaustive_selection 0.2199, forward_selection 0.2299, learned_weights 1.0411, stacking 1.0323, threshold 0.4346, top_k 0.2345 | – | – |
| 4 | – | – | 0.0383 | 0.2457 | – | – | – |
| 5 | – | – | 7.3802 | 0.3963 | – | – | – |
| 6 | – | – | 13.5860 | – | backward_elimination 0.2165, best_party 0.2042, cost_aware 0.2031, diversity_selection 0.2044, dynamic_selection 1.1226, equal_weights 1.0611, exhaustive_selection 0.2046, forward_selection 0.2028, learned_weights 1.0566, stacking 1.0708, threshold 0.4161, top_k 0.2148 | – | – |
| 7 | – | – | 0.0377 | 0.2531 | – | – | – |
| 8 | – | – | 12.4555 | – | backward_elimination 0.2117, best_party 0.2143, cost_aware 0.2139, diversity_selection 0.2138, dynamic_selection 1.1316, equal_weights 1.1969, exhaustive_selection 0.2219, forward_selection 0.2308, learned_weights 1.1030, stacking 1.1444, threshold 0.2246, top_k 0.2259 | – | – |
| 9 | – | – | 7.3288 | 0.3811 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
