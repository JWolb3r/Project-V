# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34637 | 0.72220 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34947 | 0.72426 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35895 | 0.73317 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42903 | 0.76156 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39491 | 0.73982 |
| 4 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36844 | 0.73568 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34743 | 0.73310 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35234 | 0.73739 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40029 | 0.75646 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36893 | 0.74627 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35812 | 0.72526 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36200 | 0.73237 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42164 | 0.75906 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40283 | 0.73664 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02906 | -0.02252 |
| 2 | backward_elimination | 4 | paired | +0.00458 | -0.00578 |
| 2 | best_party | 4 | paired | +0.00458 | -0.00578 |
| 2 | cost_aware | 4 | paired | +0.00458 | -0.00578 |
| 2 | diversity_selection | 4 | paired | +0.00458 | -0.00578 |
| 2 | dynamic_selection | 4 | paired | -0.04085 | -0.02134 |
| 2 | equal_weights | 4 | paired | -0.03137 | -0.01243 |
| 2 | exhaustive_selection | 4 | paired | +0.00458 | -0.00578 |
| 2 | forward_selection | 4 | paired | +0.00458 | -0.00578 |
| 2 | learned_weights | 4 | paired | +0.00458 | -0.00578 |
| 2 | stacking | 4 | paired | +0.03871 | +0.01596 |
| 2 | threshold | 4 | paired | +0.00458 | -0.00578 |
| 2 | top_k | 4 | paired | +0.00458 | -0.00578 |
| 3 | – | 4 | paired | +0.00458 | -0.00578 |
| 5 | – | 9 | paired | -0.01762 | -0.00807 |
| 6 | backward_elimination | 7 | paired | -0.00650 | +0.00155 |
| 6 | best_party | 7 | paired | -0.00650 | +0.00155 |
| 6 | cost_aware | 7 | paired | -0.00650 | +0.00155 |
| 6 | diversity_selection | 7 | paired | -0.00650 | +0.00155 |
| 6 | dynamic_selection | 7 | paired | -0.02800 | -0.01162 |
| 6 | equal_weights | 7 | paired | -0.02309 | -0.00733 |
| 6 | exhaustive_selection | 7 | paired | -0.00650 | +0.00155 |
| 6 | forward_selection | 7 | paired | -0.00650 | +0.00155 |
| 6 | learned_weights | 7 | paired | -0.00650 | +0.00155 |
| 6 | stacking | 7 | paired | +0.02486 | +0.01174 |
| 6 | threshold | 7 | paired | -0.00650 | +0.00155 |
| 6 | top_k | 7 | paired | -0.00650 | +0.00155 |
| 8 | backward_elimination | 9 | paired | +0.01677 | -0.00710 |
| 8 | best_party | 9 | paired | +0.01677 | -0.00710 |
| 8 | cost_aware | 9 | paired | +0.01677 | -0.00710 |
| 8 | diversity_selection | 9 | paired | +0.01677 | -0.00710 |
| 8 | dynamic_selection | 9 | paired | -0.02793 | -0.01849 |
| 8 | equal_weights | 9 | paired | -0.02405 | -0.01138 |
| 8 | exhaustive_selection | 9 | paired | +0.01677 | -0.00710 |
| 8 | forward_selection | 9 | paired | +0.01677 | -0.00710 |
| 8 | learned_weights | 9 | paired | +0.01677 | -0.00710 |
| 8 | stacking | 9 | paired | +0.03559 | +0.01532 |
| 8 | threshold | 9 | paired | +0.01677 | -0.00710 |
| 8 | top_k | 9 | paired | +0.01677 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03305 | +0.01434 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01403 | -0.01212 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00495 | -0.00378 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03226 | -0.01715 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02617 | -0.01038 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0414 | 1.0234 | – | – | – |
| 2 | – | – | 10.7979 | – | backward_elimination 1.1387, best_party 1.0209, cost_aware 1.0046, diversity_selection 1.0004, dynamic_selection 2.9030, equal_weights 2.9461, exhaustive_selection 1.0670, forward_selection 1.0714, learned_weights 2.9875, stacking 2.9982, threshold 1.0864, top_k 1.0545 | – | – |
| 3 | – | – | 0.0456 | 1.1700 | – | – | – |
| 4 | – | – | 5.5500 | 1.1741 | – | – | – |
| 5 | – | – | 0.0385 | 1.0051 | – | – | – |
| 6 | – | – | 10.7479 | – | backward_elimination 0.9492, best_party 0.9290, cost_aware 0.9117, diversity_selection 0.9261, dynamic_selection 3.0321, equal_weights 2.8183, exhaustive_selection 0.9317, forward_selection 0.9195, learned_weights 2.9534, stacking 2.8334, threshold 0.9395, top_k 0.9501 | – | – |
| 7 | – | – | 5.5096 | 1.1520 | – | – | – |
| 8 | – | – | 10.8476 | – | backward_elimination 1.0813, best_party 1.0890, cost_aware 1.0681, diversity_selection 1.1144, dynamic_selection 2.9627, equal_weights 3.0313, exhaustive_selection 1.0850, forward_selection 1.0809, learned_weights 3.1004, stacking 3.2177, threshold 1.1623, top_k 1.1405 | – | – |
| 9 | – | – | 5.4085 | 1.1188 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
