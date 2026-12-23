# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87907 | 0.99056 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88042 | 0.99062 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88042 | 0.99062 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89200 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88042 | 0.99062 |
| 3 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87426 | 0.99019 |
| 4 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 5 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88352 | 0.99094 |
| 6 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87931 | 0.99062 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87510 | 0.99031 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88352 | 0.99094 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88352 | 0.99094 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87510 | 0.99031 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87067 | 0.99006 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87671 | 0.99044 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87510 | 0.99031 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87510 | 0.99031 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88253 | 0.99087 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90458 | 0.99219 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87671 | 0.99044 |
| 7 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87510 | 0.99031 |
| 8 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86658 | 0.98981 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88212 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88212 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88212 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88212 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87578 | 0.99050 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88212 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88212 | 0.99069 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89012 | 0.99119 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88352 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88212 | 0.99069 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 4 | paired | -0.01515 | -0.00106 |
| 3 | best_party | 4 | paired | -0.01515 | -0.00106 |
| 3 | cost_aware | 4 | paired | -0.01515 | -0.00106 |
| 3 | diversity_selection | 4 | paired | -0.01515 | -0.00106 |
| 3 | dynamic_selection | 4 | paired | -0.01034 | -0.00069 |
| 3 | equal_weights | 4 | paired | -0.00899 | -0.00062 |
| 3 | exhaustive_selection | 4 | paired | -0.01515 | -0.00106 |
| 3 | forward_selection | 4 | paired | -0.01515 | -0.00106 |
| 3 | learned_weights | 4 | paired | -0.00899 | -0.00062 |
| 3 | stacking | 4 | paired | +0.00259 | +0.00006 |
| 3 | threshold | 4 | paired | -0.00899 | -0.00062 |
| 3 | top_k | 4 | paired | -0.01515 | -0.00106 |
| 5 | – | 2 | paired | -0.00618 | -0.00038 |
| 6 | – | 4 | paired | -0.01010 | -0.00062 |
| 7 | backward_elimination | 2 | paired | -0.01460 | -0.00100 |
| 7 | best_party | 2 | paired | -0.00618 | -0.00038 |
| 7 | cost_aware | 2 | paired | -0.00618 | -0.00038 |
| 7 | diversity_selection | 2 | paired | -0.01460 | -0.00100 |
| 7 | dynamic_selection | 2 | paired | -0.01902 | -0.00125 |
| 7 | equal_weights | 2 | paired | -0.01299 | -0.00088 |
| 7 | exhaustive_selection | 2 | paired | -0.01460 | -0.00100 |
| 7 | forward_selection | 2 | paired | -0.01460 | -0.00100 |
| 7 | learned_weights | 2 | paired | -0.00717 | -0.00044 |
| 7 | stacking | 2 | paired | +0.01489 | +0.00087 |
| 7 | threshold | 2 | paired | -0.01299 | -0.00088 |
| 7 | top_k | 2 | paired | -0.01460 | -0.00100 |
| 8 | – | 1 | paired | -0.01966 | -0.00119 |
| 9 | backward_elimination | 1 | paired | -0.00413 | -0.00031 |
| 9 | best_party | 1 | paired | -0.00413 | -0.00031 |
| 9 | cost_aware | 1 | paired | -0.00413 | -0.00031 |
| 9 | diversity_selection | 1 | paired | -0.00413 | -0.00031 |
| 9 | dynamic_selection | 1 | paired | -0.01047 | -0.00050 |
| 9 | equal_weights | 1 | paired | -0.00273 | -0.00006 |
| 9 | exhaustive_selection | 1 | paired | -0.00413 | -0.00031 |
| 9 | forward_selection | 1 | paired | -0.00413 | -0.00031 |
| 9 | learned_weights | 1 | paired | -0.00273 | -0.00006 |
| 9 | stacking | 1 | paired | +0.00387 | +0.00019 |
| 9 | threshold | 1 | paired | -0.00273 | -0.00006 |
| 9 | top_k | 1 | paired | -0.00413 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01198 | -0.00073 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00824 | -0.00052 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00848 | -0.00058 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00711 | +0.00038 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01129 | -0.00079 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00824 | -0.00052 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00848 | -0.00058 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00630 | -0.00038 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01328 | -0.00081 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.8594 | 0.0783 | – | – | – |
| 2 | – | – | 19.6866 | 0.0777 | – | – | – |
| 3 | – | – | 35.0562 | – | backward_elimination 0.0502, best_party 0.0866, cost_aware 0.0552, diversity_selection 0.0538, dynamic_selection 0.1854, equal_weights 0.1929, exhaustive_selection 0.0528, forward_selection 0.0480, learned_weights 0.1903, stacking 0.1580, threshold 0.1444, top_k 0.0544 | – | – |
| 4 | – | – | 19.8917 | 0.0769 | – | – | – |
| 5 | – | – | 0.0177 | 0.0539 | – | – | – |
| 6 | – | – | 0.0187 | 0.0567 | – | – | – |
| 7 | – | – | 31.7088 | – | backward_elimination 0.1083, best_party 0.0529, cost_aware 0.0493, diversity_selection 0.0993, dynamic_selection 0.1521, equal_weights 0.1611, exhaustive_selection 0.1148, forward_selection 0.1478, learned_weights 0.1646, stacking 0.1632, threshold 0.1585, top_k 0.1029 | – | – |
| 8 | – | – | 0.0180 | 0.0546 | – | – | – |
| 9 | – | – | 31.4131 | – | backward_elimination 0.0554, best_party 0.0527, cost_aware 0.0516, diversity_selection 0.0735, dynamic_selection 0.1676, equal_weights 0.1465, exhaustive_selection 0.0541, forward_selection 0.0493, learned_weights 0.1419, stacking 0.1414, threshold 0.1352, top_k 0.0441 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
