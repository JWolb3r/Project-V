# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 1 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 1 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 1 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 1 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41352 | 0.65546 |
| 1 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41616 | 0.66112 |
| 1 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 1 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 1 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43969 | 0.65724 |
| 1 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52308 | 0.70758 |
| 1 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 1 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.43202 | 0.62557 |
| 2 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53266 | 0.68568 |
| 3 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25245 | 0.56424 |
| 4 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 5 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55429 | 0.72067 |
| 5 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53266 | 0.68568 |
| 5 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55429 | 0.72067 |
| 5 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55429 | 0.72067 |
| 5 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52719 | 0.71210 |
| 5 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52503 | 0.71800 |
| 5 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55429 | 0.72067 |
| 5 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55429 | 0.72067 |
| 5 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55001 | 0.71073 |
| 5 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65029 | 0.75121 |
| 5 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53266 | 0.68568 |
| 5 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55429 | 0.72067 |
| 6 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42750 | 0.64132 |
| 9 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52830 | 0.71930 |
| 9 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46415 | 0.65708 |
| 9 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51774 | 0.70588 |
| 9 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52830 | 0.71930 |
| 9 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51164 | 0.71025 |
| 9 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52830 | 0.71930 |
| 9 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52830 | 0.71930 |
| 9 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52830 | 0.71930 |
| 9 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51861 | 0.70814 |
| 9 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62247 | 0.74394 |
| 9 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52830 | 0.71930 |
| 9 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52830 | 0.71930 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.03352 | -0.05721 |
| 1 | best_party | 4 | paired | -0.03352 | -0.05721 |
| 1 | cost_aware | 4 | paired | -0.03352 | -0.05721 |
| 1 | diversity_selection | 4 | paired | -0.03352 | -0.05721 |
| 1 | dynamic_selection | 4 | paired | -0.05202 | -0.02731 |
| 1 | equal_weights | 4 | paired | -0.04938 | -0.02165 |
| 1 | exhaustive_selection | 4 | paired | -0.03352 | -0.05721 |
| 1 | forward_selection | 4 | paired | -0.03352 | -0.05721 |
| 1 | learned_weights | 4 | paired | -0.02585 | -0.02553 |
| 1 | stacking | 4 | paired | +0.05754 | +0.02481 |
| 1 | threshold | 4 | paired | -0.03352 | -0.05721 |
| 1 | top_k | 4 | paired | -0.03352 | -0.05721 |
| 2 | – | 6 | paired | +0.01403 | -0.02279 |
| 3 | – | 4 | paired | -0.21309 | -0.11854 |
| 5 | backward_elimination | 6 | paired | +0.03566 | +0.01220 |
| 5 | best_party | 6 | paired | +0.01403 | -0.02279 |
| 5 | cost_aware | 6 | paired | +0.03566 | +0.01220 |
| 5 | diversity_selection | 6 | paired | +0.03566 | +0.01220 |
| 5 | dynamic_selection | 6 | paired | +0.00855 | +0.00364 |
| 5 | equal_weights | 6 | paired | +0.00640 | +0.00953 |
| 5 | exhaustive_selection | 6 | paired | +0.03566 | +0.01220 |
| 5 | forward_selection | 6 | paired | +0.03566 | +0.01220 |
| 5 | learned_weights | 6 | paired | +0.03137 | +0.00226 |
| 5 | stacking | 6 | paired | +0.13166 | +0.04274 |
| 5 | threshold | 6 | paired | +0.01403 | -0.02279 |
| 5 | top_k | 6 | paired | +0.03566 | +0.01220 |
| 8 | – | 7 | paired | +0.38157 | +0.38082 |
| 9 | backward_elimination | 7 | paired | +0.48237 | +0.45879 |
| 9 | best_party | 7 | paired | +0.41822 | +0.39657 |
| 9 | cost_aware | 7 | paired | +0.47182 | +0.44538 |
| 9 | diversity_selection | 7 | paired | +0.48237 | +0.45879 |
| 9 | dynamic_selection | 7 | paired | +0.46571 | +0.44974 |
| 9 | equal_weights | 7 | paired | +0.48237 | +0.45879 |
| 9 | exhaustive_selection | 7 | paired | +0.48237 | +0.45879 |
| 9 | forward_selection | 7 | paired | +0.48237 | +0.45879 |
| 9 | learned_weights | 7 | paired | +0.47268 | +0.44764 |
| 9 | stacking | 7 | paired | +0.57654 | +0.48344 |
| 9 | threshold | 7 | paired | +0.48237 | +0.45879 |
| 9 | top_k | 7 | paired | +0.48237 | +0.45879 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16150 | +0.13793 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06083 | +0.07983 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15940 | +0.14146 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15798 | +0.13346 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16150 | +0.13793 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15429 | +0.12627 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.14646 | +0.14889 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.14075 | +0.14202 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.13291 | +0.10553 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16150 | +0.13793 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.25525 | +0.18366 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16150 | +0.13793 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16150 | +0.13793 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 211.7400 | – | backward_elimination 0.1596, best_party 0.1399, cost_aware 0.0398, diversity_selection 0.0424, dynamic_selection 0.3752, equal_weights 0.3616, exhaustive_selection 0.1355, forward_selection 0.1073, learned_weights 0.2930, stacking 0.1262, threshold 0.0443, top_k 0.0427 | 12001280 | – |
| 2 | – | – | 0.0443 | 0.1466 | – | 1376256 | – |
| 3 | – | – | 0.0374 | 0.0829 | – | 1396736 | – |
| 4 | – | – | 87.0828 | 0.1789 | – | – | – |
| 5 | – | – | 211.5756 | – | backward_elimination 0.1395, best_party 0.0418, cost_aware 0.0833, diversity_selection 0.0867, dynamic_selection 0.1228, equal_weights 0.1175, exhaustive_selection 0.0870, forward_selection 0.0887, learned_weights 0.1701, stacking 0.3807, threshold 0.1335, top_k 0.2394 | 10989568 | – |
| 6 | – | – | 79.6275 | 0.1454 | – | – | – |
| 7 | – | – | 2.1307 | 0.1797 | – | – | – |
| 8 | – | – | 0.0219 | 0.1000 | – | 1150976 | – |
| 9 | – | – | 211.7479 | – | backward_elimination 0.1257, best_party 0.0457, cost_aware 0.0889, diversity_selection 0.1794, dynamic_selection 0.1270, equal_weights 0.2162, exhaustive_selection 0.2083, forward_selection 0.1948, learned_weights 0.3127, stacking 0.3318, threshold 0.2573, top_k 0.2056 | 11075584 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
