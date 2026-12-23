# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61781 | 0.99853 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.80612 | 0.99925 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.68851 | 0.99781 |
| 5 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83882 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84172 | 0.99935 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83882 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65357 | 0.99889 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72748 | 0.99903 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90265 | 0.99951 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90265 | 0.99951 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89442 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.03734 | -0.00005 |
| 2 | – | 9 | paired | -0.28922 | -0.00102 |
| 3 | backward_elimination | 6 | paired | -0.03289 | -0.00012 |
| 3 | best_party | 6 | paired | -0.03289 | -0.00012 |
| 3 | cost_aware | 6 | paired | -0.03289 | -0.00012 |
| 3 | diversity_selection | 6 | paired | -0.03289 | -0.00012 |
| 3 | dynamic_selection | 6 | paired | -0.11240 | -0.00035 |
| 3 | equal_weights | 6 | paired | -0.09854 | -0.00033 |
| 3 | exhaustive_selection | 6 | paired | -0.03289 | -0.00012 |
| 3 | forward_selection | 6 | paired | -0.03289 | -0.00012 |
| 3 | learned_weights | 6 | paired | -0.03289 | -0.00012 |
| 3 | stacking | 6 | paired | -0.09291 | -0.00030 |
| 3 | threshold | 6 | paired | -0.03289 | -0.00012 |
| 3 | top_k | 6 | paired | -0.03289 | -0.00012 |
| 4 | – | 6 | paired | -0.21615 | -0.00177 |
| 7 | backward_elimination | 5 | paired | -0.03734 | -0.00005 |
| 7 | best_party | 5 | paired | -0.03734 | -0.00005 |
| 7 | cost_aware | 5 | paired | -0.03734 | -0.00005 |
| 7 | diversity_selection | 5 | paired | -0.03734 | -0.00005 |
| 7 | dynamic_selection | 5 | paired | -0.04791 | -0.00005 |
| 7 | equal_weights | 5 | paired | -0.04514 | -0.00005 |
| 7 | exhaustive_selection | 5 | paired | -0.03734 | -0.00005 |
| 7 | forward_selection | 5 | paired | -0.03734 | -0.00005 |
| 7 | learned_weights | 5 | paired | -0.04223 | -0.00004 |
| 7 | stacking | 5 | paired | -0.04791 | -0.00005 |
| 7 | threshold | 5 | paired | -0.04514 | -0.00005 |
| 7 | top_k | 5 | paired | -0.03734 | -0.00005 |
| 8 | backward_elimination | 9 | paired | -0.01261 | -0.00009 |
| 8 | best_party | 9 | paired | -0.01261 | -0.00009 |
| 8 | cost_aware | 9 | paired | -0.01261 | -0.00009 |
| 8 | diversity_selection | 9 | paired | -0.01261 | -0.00009 |
| 8 | dynamic_selection | 9 | paired | -0.25346 | -0.00065 |
| 8 | equal_weights | 9 | paired | -0.17955 | -0.00051 |
| 8 | exhaustive_selection | 9 | paired | -0.01261 | -0.00009 |
| 8 | forward_selection | 9 | paired | -0.01261 | -0.00009 |
| 8 | learned_weights | 9 | paired | -0.00437 | -0.00004 |
| 8 | stacking | 9 | paired | -0.00437 | -0.00004 |
| 8 | threshold | 9 | paired | -0.01261 | -0.00009 |
| 8 | top_k | 9 | paired | -0.01261 | -0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10774 | -0.00030 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03021 | -0.00009 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13792 | -0.00035 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02650 | -0.00006 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04840 | -0.00013 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18090 | -0.00095 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0299 | 0.2601 | – | 9588736 | – |
| 2 | – | – | 0.0316 | 0.2052 | – | 9658368 | – |
| 3 | – | – | 314.6309 | – | backward_elimination 0.1182, best_party 0.1202, cost_aware 0.1236, diversity_selection 0.1044, dynamic_selection 0.2923, equal_weights 0.2104, exhaustive_selection 0.1010, forward_selection 0.1185, learned_weights 0.1964, stacking 0.2162, threshold 0.0872, top_k 0.0926 | 10084352 | – |
| 4 | – | – | 0.0349 | 0.2613 | – | 9572352 | – |
| 5 | – | – | 11.0819 | 0.2437 | – | – | – |
| 6 | – | – | 16.9521 | 0.2752 | – | – | – |
| 7 | – | – | 244.8206 | – | backward_elimination 0.1010, best_party 0.1062, cost_aware 0.1170, diversity_selection 0.1009, dynamic_selection 0.2330, equal_weights 0.2124, exhaustive_selection 0.1091, forward_selection 0.0874, learned_weights 0.1849, stacking 0.2180, threshold 0.2187, top_k 0.1105 | 9822208 | – |
| 8 | – | – | 151.2058 | – | backward_elimination 0.1148, best_party 0.1188, cost_aware 0.1461, diversity_selection 0.1096, dynamic_selection 0.2523, equal_weights 0.2032, exhaustive_selection 0.1197, forward_selection 0.0807, learned_weights 0.1711, stacking 0.1825, threshold 0.1085, top_k 0.1589 | 9629696 | – |
| 9 | – | – | 41.5000 | 0.3071 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
