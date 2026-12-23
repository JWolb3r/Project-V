# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33134 | 0.38801 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38747 | 0.39068 |
| 6 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42765 | 0.49200 |
| 6 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42765 | 0.49200 |
| 6 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42765 | 0.49200 |
| 6 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41905 | 0.45362 |
| 6 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50286 | 0.63098 |
| 6 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41905 | 0.45362 |
| 6 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42765 | 0.49200 |
| 6 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42765 | 0.49200 |
| 6 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.43783 | 0.50541 |
| 6 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53175 | 0.67623 |
| 6 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42765 | 0.49200 |
| 6 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42765 | 0.49200 |
| 7 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41720 | 0.51600 |
| 7 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49380 | 0.61547 |
| 7 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42024 | 0.51931 |
| 7 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53790 | 0.66354 |
| 7 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41720 | 0.51600 |
| 7 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44141 | 0.47624 |
| 8 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41720 | 0.51600 |
| 9 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38747 | 0.39068 |
| 9 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48511 | 0.60431 |
| 9 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40507 | 0.49693 |
| 9 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54204 | 0.67114 |
| 9 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44429 | 0.50081 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.20096 | -0.22503 |
| 5 | – | 2 | paired | -0.14352 | -0.22285 |
| 6 | backward_elimination | 1 | paired | -0.10465 | -0.12104 |
| 6 | best_party | 1 | paired | -0.10465 | -0.12104 |
| 6 | cost_aware | 1 | paired | -0.10465 | -0.12104 |
| 6 | diversity_selection | 1 | paired | -0.11324 | -0.15942 |
| 6 | dynamic_selection | 1 | paired | -0.02943 | +0.01794 |
| 6 | equal_weights | 1 | paired | -0.11324 | -0.15942 |
| 6 | exhaustive_selection | 1 | paired | -0.10465 | -0.12104 |
| 6 | forward_selection | 1 | paired | -0.10465 | -0.12104 |
| 6 | learned_weights | 1 | paired | -0.09446 | -0.10763 |
| 6 | stacking | 1 | paired | -0.00054 | +0.06319 |
| 6 | threshold | 1 | paired | -0.10465 | -0.12104 |
| 6 | top_k | 1 | paired | -0.10465 | -0.12104 |
| 7 | backward_elimination | 4 | paired | -0.09690 | -0.14092 |
| 7 | best_party | 4 | paired | -0.12112 | -0.10116 |
| 7 | cost_aware | 4 | paired | -0.09690 | -0.14092 |
| 7 | diversity_selection | 4 | paired | -0.09690 | -0.14092 |
| 7 | dynamic_selection | 4 | paired | -0.04451 | -0.00170 |
| 7 | equal_weights | 4 | paired | -0.09690 | -0.14092 |
| 7 | exhaustive_selection | 4 | paired | -0.09690 | -0.14092 |
| 7 | forward_selection | 4 | paired | -0.09690 | -0.14092 |
| 7 | learned_weights | 4 | paired | -0.11807 | -0.09785 |
| 7 | stacking | 4 | paired | -0.00042 | +0.04638 |
| 7 | threshold | 4 | paired | -0.12112 | -0.10116 |
| 7 | top_k | 4 | paired | -0.09690 | -0.14092 |
| 8 | – | 4 | paired | -0.12112 | -0.10116 |
| 9 | backward_elimination | 2 | paired | -0.08670 | -0.11272 |
| 9 | best_party | 2 | paired | -0.14352 | -0.22285 |
| 9 | cost_aware | 2 | paired | -0.08670 | -0.11272 |
| 9 | diversity_selection | 2 | paired | -0.08670 | -0.11272 |
| 9 | dynamic_selection | 2 | paired | -0.04587 | -0.00921 |
| 9 | equal_weights | 2 | paired | -0.08670 | -0.11272 |
| 9 | exhaustive_selection | 2 | paired | -0.08670 | -0.11272 |
| 9 | forward_selection | 2 | paired | -0.08670 | -0.11272 |
| 9 | learned_weights | 2 | paired | -0.12591 | -0.11660 |
| 9 | stacking | 2 | paired | +0.01105 | +0.05761 |
| 9 | threshold | 2 | paired | -0.08670 | -0.11272 |
| 9 | top_k | 2 | paired | -0.08670 | -0.11272 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09895 | -0.13769 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15520 | -0.18302 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09895 | -0.13769 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00337 | +0.05573 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10415 | -0.11164 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12309 | -0.14835 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03994 | +0.00234 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11281 | -0.10736 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6289 | 0.4134 | – | – | – |
| 2 | – | – | 0.5790 | 0.4786 | – | – | – |
| 3 | – | – | 0.0449 | 0.1873 | – | 2625536 | – |
| 4 | – | – | 0.4855 | 0.3824 | – | – | – |
| 5 | – | – | 0.0444 | 0.3053 | – | 2072576 | – |
| 6 | – | – | 0.4330 | – | backward_elimination 0.2136, best_party 0.1452, cost_aware 0.1689, diversity_selection 0.3843, dynamic_selection 0.2496, equal_weights 0.3091, exhaustive_selection 0.1203, forward_selection 0.1358, learned_weights 0.2443, stacking 0.3235, threshold 0.1839, top_k 0.1295 | 11362304 | – |
| 7 | – | – | 0.4086 | – | backward_elimination 0.2642, best_party 0.1325, cost_aware 0.2513, diversity_selection 0.2978, dynamic_selection 0.3228, equal_weights 0.2682, exhaustive_selection 0.3407, forward_selection 0.2390, learned_weights 0.3110, stacking 0.2605, threshold 0.1315, top_k 0.3330 | 11505664 | – |
| 8 | – | – | 0.0597 | 0.2084 | – | 2646016 | – |
| 9 | – | – | 0.4979 | – | backward_elimination 0.3320, best_party 0.1974, cost_aware 0.2974, diversity_selection 0.3760, dynamic_selection 0.3315, equal_weights 0.3260, exhaustive_selection 0.2504, forward_selection 0.2523, learned_weights 0.2835, stacking 0.3300, threshold 0.2954, top_k 0.3297 | 13672448 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
