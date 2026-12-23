# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84232 | 0.98819 |
| 1 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82950 | 0.98706 |
| 1 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82950 | 0.98706 |
| 1 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82950 | 0.98706 |
| 1 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82325 | 0.98738 |
| 1 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84232 | 0.98819 |
| 1 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84232 | 0.98819 |
| 1 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82950 | 0.98706 |
| 1 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84665 | 0.98844 |
| 1 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85138 | 0.98869 |
| 1 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84232 | 0.98819 |
| 1 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84232 | 0.98819 |
| 2 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81193 | 0.98625 |
| 3 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 4 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 5 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 7 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83395 | 0.98750 |
| 7 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84268 | 0.98806 |
| 7 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84268 | 0.98806 |
| 7 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84268 | 0.98806 |
| 7 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81331 | 0.98669 |
| 7 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83395 | 0.98750 |
| 7 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83395 | 0.98750 |
| 7 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84268 | 0.98806 |
| 7 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83504 | 0.98756 |
| 7 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84777 | 0.98794 |
| 7 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83395 | 0.98750 |
| 7 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83395 | 0.98750 |
| 8 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83520 | 0.98781 |
| 8 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 8 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 8 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 8 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.80258 | 0.98638 |
| 8 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83520 | 0.98781 |
| 8 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 8 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 8 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83467 | 0.98781 |
| 8 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85824 | 0.98875 |
| 8 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83520 | 0.98781 |
| 8 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83121 | 0.98738 |
| 9 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84268 | 0.98806 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00663 | +0.00044 |
| 1 | best_party | 4 | paired | -0.00620 | -0.00069 |
| 1 | cost_aware | 4 | paired | -0.00620 | -0.00069 |
| 1 | diversity_selection | 4 | paired | -0.00620 | -0.00069 |
| 1 | dynamic_selection | 4 | paired | -0.01245 | -0.00038 |
| 1 | equal_weights | 4 | paired | +0.00663 | +0.00044 |
| 1 | exhaustive_selection | 4 | paired | +0.00663 | +0.00044 |
| 1 | forward_selection | 4 | paired | -0.00620 | -0.00069 |
| 1 | learned_weights | 4 | paired | +0.01095 | +0.00069 |
| 1 | stacking | 4 | paired | +0.01569 | +0.00094 |
| 1 | threshold | 4 | paired | +0.00663 | +0.00044 |
| 1 | top_k | 4 | paired | +0.00663 | +0.00044 |
| 2 | – | 4 | paired | -0.02376 | -0.00150 |
| 5 | – | 6 | paired | -0.00161 | +0.00000 |
| 7 | backward_elimination | 3 | paired | +0.00182 | +0.00050 |
| 7 | best_party | 3 | paired | +0.01055 | +0.00106 |
| 7 | cost_aware | 3 | paired | +0.01055 | +0.00106 |
| 7 | diversity_selection | 3 | paired | +0.01055 | +0.00106 |
| 7 | dynamic_selection | 3 | paired | -0.01882 | -0.00031 |
| 7 | equal_weights | 3 | paired | +0.00182 | +0.00050 |
| 7 | exhaustive_selection | 3 | paired | +0.00182 | +0.00050 |
| 7 | forward_selection | 3 | paired | +0.01055 | +0.00106 |
| 7 | learned_weights | 3 | paired | +0.00291 | +0.00056 |
| 7 | stacking | 3 | paired | +0.01564 | +0.00094 |
| 7 | threshold | 3 | paired | +0.00182 | +0.00050 |
| 7 | top_k | 3 | paired | +0.00182 | +0.00050 |
| 8 | backward_elimination | 6 | paired | +0.00238 | +0.00044 |
| 8 | best_party | 6 | paired | -0.00161 | +0.00000 |
| 8 | cost_aware | 6 | paired | -0.00161 | +0.00000 |
| 8 | diversity_selection | 6 | paired | -0.00161 | +0.00000 |
| 8 | dynamic_selection | 6 | paired | -0.03024 | -0.00100 |
| 8 | equal_weights | 6 | paired | +0.00238 | +0.00044 |
| 8 | exhaustive_selection | 6 | paired | -0.00161 | +0.00000 |
| 8 | forward_selection | 6 | paired | -0.00161 | +0.00000 |
| 8 | learned_weights | 6 | paired | +0.00184 | +0.00044 |
| 8 | stacking | 6 | paired | +0.02542 | +0.00138 |
| 8 | threshold | 6 | paired | +0.00238 | +0.00044 |
| 8 | top_k | 6 | paired | -0.00161 | +0.00000 |
| 9 | – | 3 | paired | +0.01055 | +0.00106 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01892 | +0.00108 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00228 | +0.00031 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00228 | +0.00031 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02050 | -0.00056 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00361 | +0.00046 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00361 | +0.00046 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00494 | -0.00015 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00524 | +0.00056 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00091 | +0.00012 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00361 | +0.00046 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.0344 | – | backward_elimination 19.5221, best_party 6.3235, cost_aware 6.4063, diversity_selection 6.5630, dynamic_selection 16.7694, equal_weights 18.9620, exhaustive_selection 19.7285, forward_selection 4.7102, learned_weights 15.8120, stacking 20.8592, threshold 17.9109, top_k 18.3792 | 23158784 | – |
| 2 | – | – | 0.3182 | 5.4454 | – | 4149248 | – |
| 3 | – | – | 1.3598 | 13.1247 | – | – | – |
| 4 | – | – | 1.0480 | 13.1310 | – | – | – |
| 5 | – | – | 0.2571 | 6.6195 | – | 4341760 | – |
| 6 | – | – | 1.1949 | 12.7490 | – | – | – |
| 7 | – | – | 3.1878 | – | backward_elimination 16.4907, best_party 4.9596, cost_aware 6.7025, diversity_selection 4.7316, dynamic_selection 19.9748, equal_weights 17.0775, exhaustive_selection 19.3891, forward_selection 5.8521, learned_weights 19.2833, stacking 17.1163, threshold 16.9070, top_k 18.7045 | 23314432 | – |
| 8 | – | – | 2.8474 | – | backward_elimination 17.1848, best_party 6.8676, cost_aware 5.9110, diversity_selection 6.2163, dynamic_selection 14.8445, equal_weights 16.2446, exhaustive_selection 5.0268, forward_selection 5.8233, learned_weights 17.2458, stacking 17.4671, threshold 16.1905, top_k 5.8214 | 23089152 | – |
| 9 | – | – | 0.2745 | 6.9814 | – | 3989504 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
