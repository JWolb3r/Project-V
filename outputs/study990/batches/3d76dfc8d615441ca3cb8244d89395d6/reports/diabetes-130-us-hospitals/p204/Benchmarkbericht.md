# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36411 | 0.52401 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35514 | 0.51434 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35514 | 0.51434 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36411 | 0.52401 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.26027 | 0.54558 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30473 | 0.54716 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36411 | 0.52401 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36411 | 0.52401 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31441 | 0.54612 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31261 | 0.55249 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35598 | 0.53408 |
| 1 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36411 | 0.52401 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37610 | 0.53160 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35800 | 0.51776 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37610 | 0.53160 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37610 | 0.53160 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30528 | 0.54091 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33528 | 0.53377 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37610 | 0.53160 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37610 | 0.53160 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34577 | 0.53471 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33425 | 0.55934 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35446 | 0.52549 |
| 2 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37610 | 0.53160 |
| 3 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23472 | 0.54210 |
| 4 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36858 | 0.54795 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35672 | 0.54835 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36858 | 0.54795 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36858 | 0.54795 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33584 | 0.54409 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34911 | 0.52956 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36858 | 0.54795 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36858 | 0.54795 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36097 | 0.54370 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34633 | 0.56719 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36025 | 0.54536 |
| 5 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36858 | 0.54795 |
| 6 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 7 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35846 | 0.49741 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35672 | 0.54835 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00700 | -0.01545 |
| 1 | best_party | 8 | paired | -0.01598 | -0.02512 |
| 1 | cost_aware | 8 | paired | -0.01598 | -0.02512 |
| 1 | diversity_selection | 8 | paired | -0.00700 | -0.01545 |
| 1 | dynamic_selection | 8 | paired | -0.11084 | +0.00612 |
| 1 | equal_weights | 8 | paired | -0.06639 | +0.00770 |
| 1 | exhaustive_selection | 8 | paired | -0.00700 | -0.01545 |
| 1 | forward_selection | 8 | paired | -0.00700 | -0.01545 |
| 1 | learned_weights | 8 | paired | -0.05670 | +0.00666 |
| 1 | stacking | 8 | paired | -0.05851 | +0.01303 |
| 1 | threshold | 8 | paired | -0.01514 | -0.00538 |
| 1 | top_k | 8 | paired | -0.00700 | -0.01545 |
| 2 | backward_elimination | 6 | paired | +0.00866 | -0.00330 |
| 2 | best_party | 6 | paired | -0.00944 | -0.01714 |
| 2 | cost_aware | 6 | paired | +0.00866 | -0.00330 |
| 2 | diversity_selection | 6 | paired | +0.00866 | -0.00330 |
| 2 | dynamic_selection | 6 | paired | -0.06216 | +0.00601 |
| 2 | equal_weights | 6 | paired | -0.03216 | -0.00113 |
| 2 | exhaustive_selection | 6 | paired | +0.00866 | -0.00330 |
| 2 | forward_selection | 6 | paired | +0.00866 | -0.00330 |
| 2 | learned_weights | 6 | paired | -0.02168 | -0.00020 |
| 2 | stacking | 6 | paired | -0.03320 | +0.02443 |
| 2 | threshold | 6 | paired | -0.01299 | -0.00941 |
| 2 | top_k | 6 | paired | +0.00866 | -0.00330 |
| 3 | – | 6 | paired | -0.13272 | +0.00719 |
| 5 | backward_elimination | 4 | paired | +0.00074 | +0.00690 |
| 5 | best_party | 4 | paired | -0.01113 | +0.00729 |
| 5 | cost_aware | 4 | paired | +0.00074 | +0.00690 |
| 5 | diversity_selection | 4 | paired | +0.00074 | +0.00690 |
| 5 | dynamic_selection | 4 | paired | -0.03200 | +0.00303 |
| 5 | equal_weights | 4 | paired | -0.01873 | -0.01150 |
| 5 | exhaustive_selection | 4 | paired | +0.00074 | +0.00690 |
| 5 | forward_selection | 4 | paired | +0.00074 | +0.00690 |
| 5 | learned_weights | 4 | paired | -0.00687 | +0.00264 |
| 5 | stacking | 4 | paired | -0.02151 | +0.02613 |
| 5 | threshold | 4 | paired | -0.00759 | +0.00431 |
| 5 | top_k | 4 | paired | +0.00074 | +0.00690 |
| 7 | – | 8 | paired | -0.01266 | -0.04205 |
| 9 | – | 4 | paired | -0.01113 | +0.00729 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02842 | +0.00304 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00080 | -0.00395 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05217 | -0.00919 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06834 | +0.00505 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01191 | -0.00349 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00080 | -0.00395 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03909 | -0.00164 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00219 | -0.00717 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03774 | +0.02120 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00080 | -0.00395 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00080 | -0.00395 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00080 | -0.00395 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01218 | -0.01166 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2443 | – | backward_elimination 57.6745, best_party 46.7669, cost_aware 48.2078, diversity_selection 55.9715, dynamic_selection 103.1047, equal_weights 99.9900, exhaustive_selection 77.1960, forward_selection 81.9482, learned_weights 100.1365, stacking 93.9195, threshold 78.1557, top_k 85.6570 | 96858112 | – |
| 2 | – | – | 2.0995 | – | backward_elimination 84.9018, best_party 68.0810, cost_aware 84.2286, diversity_selection 88.5206, dynamic_selection 108.7394, equal_weights 100.9651, exhaustive_selection 86.2277, forward_selection 86.7453, learned_weights 107.9953, stacking 98.9424, threshold 89.0003, top_k 81.2783 | 98058240 | – |
| 3 | – | – | 0.0504 | 5.0815 | – | 13549568 | – |
| 4 | – | – | 2.4928 | 55.2685 | – | – | – |
| 5 | – | – | 2.1041 | – | backward_elimination 81.6914, best_party 8.8964, cost_aware 69.4173, diversity_selection 88.7877, dynamic_selection 120.9618, equal_weights 108.9544, exhaustive_selection 71.9069, forward_selection 74.3746, learned_weights 117.7598, stacking 114.7493, threshold 108.4878, top_k 72.1379 | 102043648 | – |
| 6 | – | – | 3.3124 | 55.3746 | – | – | – |
| 7 | – | – | 0.0774 | 7.1058 | – | 12226560 | – |
| 8 | – | – | 3.2037 | 56.4265 | – | – | – |
| 9 | – | – | 0.0507 | 5.9496 | – | 10379264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
