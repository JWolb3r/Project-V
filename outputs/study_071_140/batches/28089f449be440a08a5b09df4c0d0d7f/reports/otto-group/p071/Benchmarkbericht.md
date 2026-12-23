# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45153 | 0.63583 |
| 3 | otto-group | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54326 | 0.71437 |
| 3 | otto-group | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50281 | 0.63122 |
| 3 | otto-group | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54376 | 0.69279 |
| 3 | otto-group | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54326 | 0.71437 |
| 3 | otto-group | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57101 | 0.72204 |
| 3 | otto-group | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54326 | 0.71437 |
| 3 | otto-group | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54326 | 0.71437 |
| 3 | otto-group | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54326 | 0.71437 |
| 3 | otto-group | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54038 | 0.71227 |
| 3 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70892 | 0.77335 |
| 3 | otto-group | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53404 | 0.69643 |
| 3 | otto-group | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54326 | 0.71437 |
| 4 | otto-group | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39708 | 0.61118 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46015 | 0.64358 |
| 7 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 8 | otto-group | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46015 | 0.64358 |
| 8 | otto-group | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51677 | 0.69336 |
| 8 | otto-group | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56372 | 0.72398 |
| 8 | otto-group | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52856 | 0.70984 |
| 8 | otto-group | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52365 | 0.70645 |
| 8 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70071 | 0.77149 |
| 8 | otto-group | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51677 | 0.69336 |
| 8 | otto-group | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52856 | 0.70984 |
| 9 | otto-group | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54419 | 0.70596 |
| 9 | otto-group | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50063 | 0.66362 |
| 9 | otto-group | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54419 | 0.70596 |
| 9 | otto-group | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54419 | 0.70596 |
| 9 | otto-group | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55963 | 0.71986 |
| 9 | otto-group | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53322 | 0.71130 |
| 9 | otto-group | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54419 | 0.70596 |
| 9 | otto-group | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54419 | 0.70596 |
| 9 | otto-group | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52143 | 0.69505 |
| 9 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69192 | 0.76535 |
| 9 | otto-group | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51984 | 0.69990 |
| 9 | otto-group | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53322 | 0.71130 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.13122 | -0.09785 |
| 3 | backward_elimination | 7 | paired | -0.03653 | -0.01632 |
| 3 | best_party | 7 | paired | -0.07698 | -0.09947 |
| 3 | cost_aware | 7 | paired | -0.03603 | -0.03790 |
| 3 | diversity_selection | 7 | paired | -0.03653 | -0.01632 |
| 3 | dynamic_selection | 7 | paired | -0.00878 | -0.00865 |
| 3 | equal_weights | 7 | paired | -0.03653 | -0.01632 |
| 3 | exhaustive_selection | 7 | paired | -0.03653 | -0.01632 |
| 3 | forward_selection | 7 | paired | -0.03653 | -0.01632 |
| 3 | learned_weights | 7 | paired | -0.03940 | -0.01842 |
| 3 | stacking | 7 | paired | +0.12914 | +0.04266 |
| 3 | threshold | 7 | paired | -0.04575 | -0.03426 |
| 3 | top_k | 7 | paired | -0.03653 | -0.01632 |
| 4 | – | 7 | paired | -0.18270 | -0.11951 |
| 6 | – | 1 | paired | -0.11393 | -0.08686 |
| 8 | backward_elimination | 1 | paired | -0.04552 | -0.02060 |
| 8 | best_party | 1 | paired | -0.11393 | -0.08686 |
| 8 | cost_aware | 1 | paired | -0.05731 | -0.03709 |
| 8 | diversity_selection | 1 | paired | -0.04552 | -0.02060 |
| 8 | dynamic_selection | 1 | paired | -0.01036 | -0.00646 |
| 8 | equal_weights | 1 | paired | -0.04552 | -0.02060 |
| 8 | exhaustive_selection | 1 | paired | -0.04552 | -0.02060 |
| 8 | forward_selection | 1 | paired | -0.04552 | -0.02060 |
| 8 | learned_weights | 1 | paired | -0.05043 | -0.02400 |
| 8 | stacking | 1 | paired | +0.12663 | +0.04105 |
| 8 | threshold | 1 | paired | -0.05731 | -0.03709 |
| 8 | top_k | 1 | paired | -0.04552 | -0.02060 |
| 9 | backward_elimination | 5 | paired | -0.03856 | -0.02771 |
| 9 | best_party | 5 | paired | -0.08212 | -0.07005 |
| 9 | cost_aware | 5 | paired | -0.03856 | -0.02771 |
| 9 | diversity_selection | 5 | paired | -0.03856 | -0.02771 |
| 9 | dynamic_selection | 5 | paired | -0.02312 | -0.01382 |
| 9 | equal_weights | 5 | paired | -0.04953 | -0.02238 |
| 9 | exhaustive_selection | 5 | paired | -0.03856 | -0.02771 |
| 9 | forward_selection | 5 | paired | -0.03856 | -0.02771 |
| 9 | learned_weights | 5 | paired | -0.06132 | -0.03862 |
| 9 | stacking | 5 | paired | +0.10917 | +0.03167 |
| 9 | threshold | 5 | paired | -0.06291 | -0.03378 |
| 9 | top_k | 5 | paired | -0.04953 | -0.02238 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04386 | -0.01977 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12165 | +0.03846 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14262 | -0.10141 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04396 | -0.03423 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09101 | -0.08546 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01408 | -0.00964 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05532 | -0.03504 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04020 | -0.02155 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05038 | -0.02701 |
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04386 | -0.01977 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.6327 | 0.0967 | – | – | – |
| 2 | – | – | 0.0473 | 0.0867 | – | – | – |
| 3 | – | – | 5.1367 | – | backward_elimination 0.2235, best_party 0.0734, cost_aware 0.1506, diversity_selection 0.2344, dynamic_selection 0.2486, equal_weights 0.2304, exhaustive_selection 0.2294, forward_selection 0.2264, learned_weights 0.2220, stacking 0.2334, threshold 0.1479, top_k 0.2261 | – | – |
| 4 | – | – | 0.0500 | 0.0916 | – | – | – |
| 5 | – | – | 2.5940 | 0.0943 | – | – | – |
| 6 | – | – | 0.0771 | 0.1362 | – | – | – |
| 7 | – | – | 2.7788 | 0.1121 | – | – | – |
| 8 | – | – | 5.2947 | – | backward_elimination 0.2649, best_party 0.0985, cost_aware 0.1637, diversity_selection 0.2779, dynamic_selection 0.2769, equal_weights 0.2425, exhaustive_selection 0.2361, forward_selection 0.2473, learned_weights 0.2290, stacking 0.2538, threshold 0.1598, top_k 0.2255 | – | – |
| 9 | – | – | 4.9244 | – | backward_elimination 0.1503, best_party 0.0712, cost_aware 0.1474, diversity_selection 0.1685, dynamic_selection 0.2233, equal_weights 0.2132, exhaustive_selection 0.1550, forward_selection 0.1420, learned_weights 0.2145, stacking 0.2279, threshold 0.1447, top_k 0.2253 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
