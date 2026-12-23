# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 2 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33855 | 0.51341 |
| 3 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34715 | 0.51820 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37615 | 0.53668 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37615 | 0.53668 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37615 | 0.53668 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36294 | 0.54756 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33737 | 0.55284 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36294 | 0.54756 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37615 | 0.53668 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37615 | 0.53668 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37338 | 0.54081 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32358 | 0.55131 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36294 | 0.54756 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37615 | 0.53668 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36157 | 0.52711 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36157 | 0.52711 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36157 | 0.52711 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35067 | 0.54042 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32416 | 0.54218 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35067 | 0.54042 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36157 | 0.52711 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36157 | 0.52711 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36088 | 0.53690 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32439 | 0.55084 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35067 | 0.54042 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36157 | 0.52711 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35555 | 0.52362 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35329 | 0.54479 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35752 | 0.52949 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35752 | 0.52949 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35329 | 0.54479 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33214 | 0.55081 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35329 | 0.54479 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35329 | 0.54479 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35329 | 0.54479 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36374 | 0.53956 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31538 | 0.55358 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35329 | 0.54479 |
| 9 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35329 | 0.54479 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02929 | -0.02765 |
| 3 | – | 6 | paired | -0.02029 | -0.01670 |
| 4 | backward_elimination | 6 | paired | +0.00871 | +0.00177 |
| 4 | best_party | 6 | paired | +0.00871 | +0.00177 |
| 4 | cost_aware | 6 | paired | +0.00871 | +0.00177 |
| 4 | diversity_selection | 6 | paired | -0.00450 | +0.01266 |
| 4 | dynamic_selection | 6 | paired | -0.03007 | +0.01793 |
| 4 | equal_weights | 6 | paired | -0.00450 | +0.01266 |
| 4 | exhaustive_selection | 6 | paired | +0.00871 | +0.00177 |
| 4 | forward_selection | 6 | paired | +0.00871 | +0.00177 |
| 4 | learned_weights | 6 | paired | +0.00593 | +0.00591 |
| 4 | stacking | 6 | paired | -0.04386 | +0.01640 |
| 4 | threshold | 6 | paired | -0.00450 | +0.01266 |
| 4 | top_k | 6 | paired | +0.00871 | +0.00177 |
| 5 | backward_elimination | 1 | paired | -0.00627 | -0.01395 |
| 5 | best_party | 1 | paired | -0.00627 | -0.01395 |
| 5 | cost_aware | 1 | paired | -0.00627 | -0.01395 |
| 5 | diversity_selection | 1 | paired | -0.01717 | -0.00064 |
| 5 | dynamic_selection | 1 | paired | -0.04368 | +0.00113 |
| 5 | equal_weights | 1 | paired | -0.01717 | -0.00064 |
| 5 | exhaustive_selection | 1 | paired | -0.00627 | -0.01395 |
| 5 | forward_selection | 1 | paired | -0.00627 | -0.01395 |
| 5 | learned_weights | 1 | paired | -0.00696 | -0.00416 |
| 5 | stacking | 1 | paired | -0.04345 | +0.00979 |
| 5 | threshold | 1 | paired | -0.01717 | -0.00064 |
| 5 | top_k | 1 | paired | -0.00627 | -0.01395 |
| 8 | – | 7 | paired | -0.01556 | -0.01584 |
| 9 | backward_elimination | 7 | paired | -0.01783 | +0.00533 |
| 9 | best_party | 7 | paired | -0.01359 | -0.00997 |
| 9 | cost_aware | 7 | paired | -0.01359 | -0.00997 |
| 9 | diversity_selection | 7 | paired | -0.01783 | +0.00533 |
| 9 | dynamic_selection | 7 | paired | -0.03898 | +0.01135 |
| 9 | equal_weights | 7 | paired | -0.01783 | +0.00533 |
| 9 | exhaustive_selection | 7 | paired | -0.01783 | +0.00533 |
| 9 | forward_selection | 7 | paired | -0.01783 | +0.00533 |
| 9 | learned_weights | 7 | paired | -0.00737 | +0.00010 |
| 9 | stacking | 7 | paired | -0.05574 | +0.01412 |
| 9 | threshold | 7 | paired | -0.01783 | +0.00533 |
| 9 | top_k | 7 | paired | -0.01783 | +0.00533 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00513 | -0.00228 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00372 | -0.00738 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01317 | +0.00579 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00513 | -0.00228 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00513 | -0.00228 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01317 | +0.00579 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03758 | +0.01014 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02171 | -0.02006 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00513 | -0.00228 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01317 | +0.00579 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04768 | +0.01344 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00372 | -0.00738 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00280 | +0.00062 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3479 | 57.3164 | – | – | – |
| 2 | – | – | 0.3879 | 30.6326 | – | 29048832 | – |
| 3 | – | – | 0.4012 | 32.1844 | – | 30806016 | – |
| 4 | – | – | 1.8044 | – | backward_elimination 45.2178, best_party 45.4464, cost_aware 46.3859, diversity_selection 89.1210, dynamic_selection 89.6779, equal_weights 86.9720, exhaustive_selection 45.0490, forward_selection 39.3998, learned_weights 86.3280, stacking 84.0846, threshold 95.2408, top_k 46.0417 | 94375936 | – |
| 5 | – | – | 1.8068 | – | backward_elimination 48.4827, best_party 51.5578, cost_aware 43.2498, diversity_selection 95.2542, dynamic_selection 88.9847, equal_weights 87.7166, exhaustive_selection 40.3370, forward_selection 41.7297, learned_weights 84.2090, stacking 87.9500, threshold 80.8324, top_k 38.7341 | 99508224 | – |
| 6 | – | – | 3.4294 | 60.4100 | – | – | – |
| 7 | – | – | 3.4485 | 58.3473 | – | – | – |
| 8 | – | – | 0.4008 | 32.8678 | – | 29593600 | – |
| 9 | – | – | 1.8738 | – | backward_elimination 77.6936, best_party 37.7552, cost_aware 43.9719, diversity_selection 77.5102, dynamic_selection 81.3971, equal_weights 81.0174, exhaustive_selection 79.1574, forward_selection 81.5342, learned_weights 81.1194, stacking 76.5601, threshold 85.7528, top_k 77.0980 | 91856896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
