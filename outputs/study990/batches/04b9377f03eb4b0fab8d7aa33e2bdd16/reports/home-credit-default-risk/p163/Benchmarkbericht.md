# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 4 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 5 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48086 | 0.91888 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48681 | 0.91802 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48764 | 0.91770 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49469 | 0.91677 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02003 | +0.00174 |
| 3 | – | 2 | paired | -0.01336 | -0.00067 |
| 6 | backward_elimination | 4 | paired | -0.02003 | +0.00174 |
| 6 | best_party | 4 | paired | -0.02003 | +0.00174 |
| 6 | cost_aware | 4 | paired | -0.02003 | +0.00174 |
| 6 | diversity_selection | 4 | paired | -0.02003 | +0.00174 |
| 6 | dynamic_selection | 4 | paired | -0.02870 | +0.00332 |
| 6 | equal_weights | 4 | paired | -0.02870 | +0.00332 |
| 6 | exhaustive_selection | 4 | paired | -0.02003 | +0.00174 |
| 6 | forward_selection | 4 | paired | -0.02003 | +0.00174 |
| 6 | learned_weights | 4 | paired | -0.02681 | +0.00293 |
| 6 | stacking | 4 | paired | -0.02086 | +0.00206 |
| 6 | threshold | 4 | paired | -0.02870 | +0.00332 |
| 6 | top_k | 4 | paired | -0.02003 | +0.00174 |
| 7 | backward_elimination | 5 | paired | -0.02708 | +0.00107 |
| 7 | best_party | 5 | paired | -0.02708 | +0.00107 |
| 7 | cost_aware | 5 | paired | -0.02708 | +0.00107 |
| 7 | diversity_selection | 5 | paired | -0.02708 | +0.00107 |
| 7 | dynamic_selection | 5 | paired | -0.02708 | +0.00107 |
| 7 | equal_weights | 5 | paired | -0.02708 | +0.00107 |
| 7 | exhaustive_selection | 5 | paired | -0.02708 | +0.00107 |
| 7 | forward_selection | 5 | paired | -0.02708 | +0.00107 |
| 7 | learned_weights | 5 | paired | -0.02708 | +0.00107 |
| 7 | stacking | 5 | paired | -0.02708 | +0.00107 |
| 7 | threshold | 5 | paired | -0.02708 | +0.00107 |
| 7 | top_k | 5 | paired | -0.02708 | +0.00107 |
| 8 | – | 5 | paired | -0.02708 | +0.00107 |
| 9 | backward_elimination | 2 | paired | -0.01336 | -0.00067 |
| 9 | best_party | 2 | paired | -0.01336 | -0.00067 |
| 9 | cost_aware | 2 | paired | -0.01336 | -0.00067 |
| 9 | diversity_selection | 2 | paired | -0.01336 | -0.00067 |
| 9 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 2 | paired | -0.01336 | -0.00067 |
| 9 | forward_selection | 2 | paired | -0.01336 | -0.00067 |
| 9 | learned_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | stacking | 2 | paired | -0.01336 | -0.00067 |
| 9 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 2 | paired | -0.01336 | -0.00067 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02043 | +0.00082 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02766 | +0.00195 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02016 | +0.00072 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1162 | 0.9459 | – | 7467008 | – |
| 2 | – | – | 556.2616 | 1.6638 | – | – | – |
| 3 | – | – | 0.1351 | 0.9451 | – | 6287360 | – |
| 4 | – | – | 543.1187 | 1.2190 | – | – | – |
| 5 | – | – | 580.6650 | 1.2167 | – | – | – |
| 6 | – | – | 282.5479 | – | backward_elimination 0.5647, best_party 0.5708, cost_aware 0.5555, diversity_selection 0.5733, dynamic_selection 1.3812, equal_weights 1.3751, exhaustive_selection 0.5702, forward_selection 0.5517, learned_weights 1.7711, stacking 1.6980, threshold 1.7001, top_k 0.5573 | 33648640 | – |
| 7 | – | – | 341.1297 | – | backward_elimination 0.5201, best_party 0.5835, cost_aware 0.4347, diversity_selection 0.4972, dynamic_selection 1.9821, equal_weights 2.1716, exhaustive_selection 0.3951, forward_selection 0.4229, learned_weights 1.7394, stacking 1.6642, threshold 1.6351, top_k 0.6462 | 17559552 | – |
| 8 | – | – | 0.1579 | 0.8587 | – | 8134656 | – |
| 9 | – | – | 352.6366 | – | backward_elimination 0.9049, best_party 0.9419, cost_aware 0.6767, diversity_selection 0.6315, dynamic_selection 1.7894, equal_weights 2.0186, exhaustive_selection 0.4708, forward_selection 0.4640, learned_weights 2.2072, stacking 2.3398, threshold 1.8189, top_k 0.4169 | 23965696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
