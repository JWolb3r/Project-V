# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71851 | 0.99905 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88697 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90614 | 0.99958 |
| 3 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82726 | 0.99932 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.75721 | 0.99914 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91075 | 0.99960 |
| 5 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52532 | 0.99870 |
| 6 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74220 | 0.99910 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.75721 | 0.99914 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88199 | 0.99949 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.01426 | +0.00005 |
| 2 | best_party | 7 | paired | +0.01426 | +0.00005 |
| 2 | cost_aware | 7 | paired | +0.01426 | +0.00005 |
| 2 | diversity_selection | 7 | paired | +0.01426 | +0.00005 |
| 2 | dynamic_selection | 7 | paired | -0.17337 | -0.00047 |
| 2 | equal_weights | 7 | paired | -0.12024 | -0.00035 |
| 2 | exhaustive_selection | 7 | paired | +0.01426 | +0.00005 |
| 2 | forward_selection | 7 | paired | +0.01426 | +0.00005 |
| 2 | learned_weights | 7 | paired | +0.01426 | +0.00005 |
| 2 | stacking | 7 | paired | -0.00491 | -0.00002 |
| 2 | threshold | 7 | paired | +0.01426 | +0.00005 |
| 2 | top_k | 7 | paired | +0.01426 | +0.00005 |
| 3 | – | 7 | paired | -0.06462 | -0.00021 |
| 4 | backward_elimination | 1 | paired | +0.00929 | +0.00004 |
| 4 | best_party | 1 | paired | +0.00929 | +0.00004 |
| 4 | cost_aware | 1 | paired | +0.00929 | +0.00004 |
| 4 | diversity_selection | 1 | paired | +0.00929 | +0.00004 |
| 4 | dynamic_selection | 1 | paired | -0.14425 | -0.00042 |
| 4 | equal_weights | 1 | paired | -0.12983 | -0.00039 |
| 4 | exhaustive_selection | 1 | paired | +0.00929 | +0.00004 |
| 4 | forward_selection | 1 | paired | +0.00929 | +0.00004 |
| 4 | learned_weights | 1 | paired | +0.00929 | +0.00004 |
| 4 | stacking | 1 | paired | -0.02970 | -0.00011 |
| 4 | threshold | 1 | paired | +0.00929 | +0.00004 |
| 4 | top_k | 1 | paired | +0.00929 | +0.00004 |
| 5 | – | 1 | paired | -0.37615 | -0.00086 |
| 6 | – | 9 | paired | -0.01472 | -0.00005 |
| 8 | backward_elimination | 9 | paired | -0.01472 | -0.00005 |
| 8 | best_party | 9 | paired | -0.01472 | -0.00005 |
| 8 | cost_aware | 9 | paired | -0.01472 | -0.00005 |
| 8 | diversity_selection | 9 | paired | -0.01472 | -0.00005 |
| 8 | dynamic_selection | 9 | paired | -0.15451 | -0.00044 |
| 8 | equal_weights | 9 | paired | -0.13950 | -0.00040 |
| 8 | exhaustive_selection | 9 | paired | -0.01472 | -0.00005 |
| 8 | forward_selection | 9 | paired | -0.01472 | -0.00005 |
| 8 | learned_weights | 9 | paired | -0.03019 | -0.00011 |
| 8 | stacking | 9 | paired | -0.03551 | -0.00012 |
| 8 | threshold | 9 | paired | -0.05774 | -0.00019 |
| 8 | top_k | 9 | paired | -0.01472 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15738 | -0.00044 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01140 | -0.00004 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12986 | -0.00038 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15183 | -0.00037 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02337 | -0.00008 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00294 | +0.00001 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00221 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 71.0222 | 0.2136 | – | – | – |
| 2 | – | – | 146.0002 | – | backward_elimination 0.1937, best_party 0.1939, cost_aware 0.1929, diversity_selection 0.1947, dynamic_selection 0.9659, equal_weights 0.9516, exhaustive_selection 0.1874, forward_selection 0.1865, learned_weights 0.9240, stacking 0.9350, threshold 0.1861, top_k 0.1879 | – | – |
| 3 | – | – | 0.0236 | 0.2496 | – | – | – |
| 4 | – | – | 149.9080 | – | backward_elimination 0.2027, best_party 0.2049, cost_aware 0.2038, diversity_selection 0.2060, dynamic_selection 0.9806, equal_weights 0.9652, exhaustive_selection 0.1991, forward_selection 0.2021, learned_weights 0.9492, stacking 0.9689, threshold 0.2006, top_k 0.1983 | – | – |
| 5 | – | – | 0.0223 | 0.2042 | – | – | – |
| 6 | – | – | 0.0211 | 0.2461 | – | – | – |
| 7 | – | – | 70.9469 | 0.2765 | – | – | – |
| 8 | – | – | 153.5049 | – | backward_elimination 0.1986, best_party 0.1965, cost_aware 0.1989, diversity_selection 0.1961, dynamic_selection 0.9857, equal_weights 0.9589, exhaustive_selection 0.1978, forward_selection 0.2030, learned_weights 0.9858, stacking 0.9836, threshold 0.4167, top_k 0.2086 | – | – |
| 9 | – | – | 74.4866 | 0.2203 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
