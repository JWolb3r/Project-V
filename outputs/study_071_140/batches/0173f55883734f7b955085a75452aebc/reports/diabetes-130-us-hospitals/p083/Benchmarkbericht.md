# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29282 | 0.55067 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24526 | 0.54454 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23487 | 0.54264 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23499 | 0.54279 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38897 | 0.58845 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34037 | 0.57584 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23520 | 0.54341 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23479 | 0.54331 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38667 | 0.58882 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34499 | 0.57658 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23359 | 0.53934 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31270 | 0.56474 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39058 | 0.58710 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.32996 | 0.56772 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00349 | -0.01118 |
| 2 | – | 6 | paired | -0.06718 | -0.02542 |
| 4 | backward_elimination | 3 | paired | +0.04406 | +0.01399 |
| 4 | best_party | 3 | paired | +0.04406 | +0.01399 |
| 4 | cost_aware | 3 | paired | +0.04406 | +0.01399 |
| 4 | diversity_selection | 3 | paired | +0.04406 | +0.01399 |
| 4 | dynamic_selection | 3 | paired | -0.06144 | -0.01921 |
| 4 | equal_weights | 3 | paired | -0.06131 | -0.01906 |
| 4 | exhaustive_selection | 3 | paired | +0.04406 | +0.01399 |
| 4 | forward_selection | 3 | paired | +0.04406 | +0.01399 |
| 4 | learned_weights | 3 | paired | +0.04406 | +0.01399 |
| 4 | stacking | 3 | paired | +0.09266 | +0.02660 |
| 4 | threshold | 3 | paired | +0.04406 | +0.01399 |
| 4 | top_k | 3 | paired | +0.04406 | +0.01399 |
| 5 | – | 8 | paired | +0.02356 | +0.00318 |
| 7 | backward_elimination | 6 | paired | +0.03255 | +0.00661 |
| 7 | best_party | 6 | paired | +0.03255 | +0.00661 |
| 7 | cost_aware | 6 | paired | +0.03255 | +0.00661 |
| 7 | diversity_selection | 6 | paired | +0.03255 | +0.00661 |
| 7 | dynamic_selection | 6 | paired | -0.07724 | -0.02655 |
| 7 | equal_weights | 6 | paired | -0.07765 | -0.02665 |
| 7 | exhaustive_selection | 6 | paired | +0.03255 | +0.00661 |
| 7 | forward_selection | 6 | paired | +0.03255 | +0.00661 |
| 7 | learned_weights | 6 | paired | +0.03255 | +0.00661 |
| 7 | stacking | 6 | paired | +0.07423 | +0.01885 |
| 7 | threshold | 6 | paired | +0.03255 | +0.00661 |
| 7 | top_k | 6 | paired | +0.03255 | +0.00661 |
| 9 | backward_elimination | 8 | paired | +0.02356 | +0.00318 |
| 9 | best_party | 8 | paired | +0.02356 | +0.00318 |
| 9 | cost_aware | 8 | paired | +0.02356 | +0.00318 |
| 9 | diversity_selection | 8 | paired | +0.02356 | +0.00318 |
| 9 | dynamic_selection | 8 | paired | -0.07279 | -0.02510 |
| 9 | equal_weights | 8 | paired | -0.07281 | -0.02520 |
| 9 | exhaustive_selection | 8 | paired | +0.02356 | +0.00318 |
| 9 | forward_selection | 8 | paired | +0.02356 | +0.00318 |
| 9 | learned_weights | 8 | paired | +0.00630 | +0.00020 |
| 9 | stacking | 8 | paired | +0.08418 | +0.02256 |
| 9 | threshold | 8 | paired | +0.02356 | +0.00318 |
| 9 | top_k | 8 | paired | +0.02356 | +0.00318 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01570 | -0.01114 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08369 | +0.02267 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07059 | -0.02364 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02764 | +0.00693 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07049 | -0.02362 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03339 | +0.00793 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0430 | 0.2569 | – | – | – |
| 2 | – | – | 0.0296 | 0.1988 | – | – | – |
| 3 | – | – | 6.8910 | 0.3261 | – | – | – |
| 4 | – | – | 12.9353 | – | backward_elimination 0.1995, best_party 0.1907, cost_aware 0.1934, diversity_selection 0.1919, dynamic_selection 0.8476, equal_weights 0.8732, exhaustive_selection 0.1993, forward_selection 0.1956, learned_weights 0.8383, stacking 0.8466, threshold 0.1861, top_k 0.1873 | – | – |
| 5 | – | – | 0.0551 | 0.2965 | – | – | – |
| 6 | – | – | 6.8355 | 0.3459 | – | – | – |
| 7 | – | – | 13.3266 | – | backward_elimination 0.2228, best_party 0.2180, cost_aware 0.2190, diversity_selection 0.2186, dynamic_selection 0.8457, equal_weights 0.8420, exhaustive_selection 0.2298, forward_selection 0.2457, learned_weights 0.9513, stacking 0.9646, threshold 0.2450, top_k 0.2584 | – | – |
| 8 | – | – | 7.4396 | 0.3805 | – | – | – |
| 9 | – | – | 12.9420 | – | backward_elimination 0.2569, best_party 0.2654, cost_aware 0.2526, diversity_selection 0.2452, dynamic_selection 0.9932, equal_weights 1.0246, exhaustive_selection 0.2614, forward_selection 0.2618, learned_weights 0.9994, stacking 1.0313, threshold 0.2506, top_k 0.2525 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
