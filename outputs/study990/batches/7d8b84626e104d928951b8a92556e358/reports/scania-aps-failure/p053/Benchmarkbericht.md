# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77510 | 0.97388 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78800 | 0.97200 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78800 | 0.97200 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78726 | 0.97581 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64165 | 0.97756 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77510 | 0.97388 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78726 | 0.97581 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78726 | 0.97581 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77825 | 0.97675 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77915 | 0.97150 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77510 | 0.97388 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78905 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.76549 | 0.96944 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78905 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.76072 | 0.96681 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70933 | 0.98050 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.76973 | 0.96788 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78905 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78905 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79099 | 0.97700 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70600 | 0.98031 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78535 | 0.97200 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78535 | 0.97200 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78979 | 0.97425 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78326 | 0.96969 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78326 | 0.96969 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78162 | 0.97437 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57176 | 0.97688 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79423 | 0.97600 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78979 | 0.97425 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78162 | 0.97437 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62472 | 0.97175 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62819 | 0.97713 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77728 | 0.97100 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.79423 | 0.97600 |
| 5 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.73651 | 0.97550 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62193 | 0.97131 |
| 8 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77183 | 0.96875 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.00774 | +0.00838 |
| 1 | best_party | 6 | paired | +0.02063 | +0.00650 |
| 1 | cost_aware | 6 | paired | +0.02063 | +0.00650 |
| 1 | diversity_selection | 6 | paired | +0.01989 | +0.01031 |
| 1 | dynamic_selection | 6 | paired | -0.12572 | +0.01206 |
| 1 | equal_weights | 6 | paired | +0.00774 | +0.00838 |
| 1 | exhaustive_selection | 6 | paired | +0.01989 | +0.01031 |
| 1 | forward_selection | 6 | paired | +0.01989 | +0.01031 |
| 1 | learned_weights | 6 | paired | +0.01088 | +0.01125 |
| 1 | stacking | 6 | paired | -0.27330 | +0.01106 |
| 1 | threshold | 6 | paired | +0.01178 | +0.00600 |
| 1 | top_k | 6 | paired | +0.00774 | +0.00838 |
| 3 | backward_elimination | 9 | paired | +0.02745 | +0.01269 |
| 3 | best_party | 9 | paired | +0.00390 | +0.00556 |
| 3 | cost_aware | 9 | paired | +0.02745 | +0.01269 |
| 3 | diversity_selection | 9 | paired | -0.00087 | +0.00294 |
| 3 | dynamic_selection | 9 | paired | -0.05227 | +0.01663 |
| 3 | equal_weights | 9 | paired | +0.00814 | +0.00400 |
| 3 | exhaustive_selection | 9 | paired | +0.02745 | +0.01269 |
| 3 | forward_selection | 9 | paired | +0.02745 | +0.01269 |
| 3 | learned_weights | 9 | paired | +0.02940 | +0.01312 |
| 3 | stacking | 9 | paired | -0.05559 | +0.01644 |
| 3 | threshold | 9 | paired | +0.02375 | +0.00812 |
| 3 | top_k | 9 | paired | +0.02375 | +0.00812 |
| 4 | backward_elimination | 2 | paired | +0.02727 | +0.01012 |
| 4 | best_party | 2 | paired | +0.02074 | +0.00556 |
| 4 | cost_aware | 2 | paired | +0.02074 | +0.00556 |
| 4 | diversity_selection | 2 | paired | +0.01909 | +0.01025 |
| 4 | dynamic_selection | 2 | paired | -0.19076 | +0.01275 |
| 4 | equal_weights | 2 | paired | +0.03171 | +0.01187 |
| 4 | exhaustive_selection | 2 | paired | +0.02727 | +0.01012 |
| 4 | forward_selection | 2 | paired | +0.01909 | +0.01025 |
| 4 | learned_weights | 2 | paired | -0.13780 | +0.00762 |
| 4 | stacking | 2 | paired | -0.13433 | +0.01300 |
| 4 | threshold | 2 | paired | +0.01476 | +0.00687 |
| 4 | top_k | 2 | paired | +0.03171 | +0.01187 |
| 5 | – | 9 | paired | -0.02509 | +0.01162 |
| 7 | – | 2 | paired | -0.14060 | +0.00719 |
| 8 | – | 6 | paired | +0.00446 | +0.00325 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02082 | +0.01040 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02294 | +0.00825 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03251 | +0.01067 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12292 | +0.01381 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01271 | +0.00783 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01509 | +0.00587 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01676 | +0.00700 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02215 | +0.01108 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05374 | +0.00735 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02487 | +0.01104 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02107 | +0.00946 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01586 | +0.00808 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15441 | +0.01350 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6062 | – | backward_elimination 0.3815, best_party 0.0939, cost_aware 0.1124, diversity_selection 0.2136, dynamic_selection 0.5264, equal_weights 0.3511, exhaustive_selection 0.2027, forward_selection 0.1430, learned_weights 0.4516, stacking 0.3445, threshold 0.2184, top_k 0.3742 | 25325568 | – |
| 2 | – | – | 1.7457 | 0.3916 | – | – | – |
| 3 | – | – | 1.2314 | – | backward_elimination 0.2531, best_party 0.0534, cost_aware 0.2411, diversity_selection 0.1572, dynamic_selection 0.3732, equal_weights 0.5867, exhaustive_selection 0.2236, forward_selection 0.2410, learned_weights 0.3176, stacking 0.3580, threshold 0.2458, top_k 0.3797 | 24309760 | – |
| 4 | – | – | 1.2747 | – | backward_elimination 0.2963, best_party 0.0645, cost_aware 0.1127, diversity_selection 0.1408, dynamic_selection 0.3563, equal_weights 0.3270, exhaustive_selection 0.2287, forward_selection 0.1704, learned_weights 0.4162, stacking 0.4254, threshold 0.3506, top_k 0.4874 | 23822336 | – |
| 5 | – | – | 0.0398 | 0.1843 | – | 5283840 | – |
| 6 | – | – | 1.5879 | 0.3762 | – | – | – |
| 7 | – | – | 0.0640 | 0.1490 | – | 4304896 | – |
| 8 | – | – | 0.0620 | 0.1969 | – | 5341184 | – |
| 9 | – | – | 2.1381 | 1.0737 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
