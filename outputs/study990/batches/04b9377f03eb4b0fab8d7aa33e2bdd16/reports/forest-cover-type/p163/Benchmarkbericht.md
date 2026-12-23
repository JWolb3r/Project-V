# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.09365 | 0.48760 |
| 2 | forest-cover-type | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.14307 | 0.50038 |
| 3 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 3 | forest-cover-type | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 3 | forest-cover-type | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 3 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 3 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34683 | 0.70286 |
| 3 | forest-cover-type | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31599 | 0.69225 |
| 3 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 3 | forest-cover-type | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 3 | forest-cover-type | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36258 | 0.69884 |
| 3 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43386 | 0.71492 |
| 3 | forest-cover-type | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 3 | forest-cover-type | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36438 | 0.69511 |
| 4 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 4 | forest-cover-type | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 4 | forest-cover-type | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 4 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 4 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40361 | 0.72727 |
| 4 | forest-cover-type | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37317 | 0.71568 |
| 4 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 4 | forest-cover-type | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 4 | forest-cover-type | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44023 | 0.72534 |
| 4 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53056 | 0.73896 |
| 4 | forest-cover-type | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 4 | forest-cover-type | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44342 | 0.72496 |
| 5 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 6 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 7 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 7 | forest-cover-type | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 7 | forest-cover-type | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 7 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 7 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35345 | 0.71917 |
| 7 | forest-cover-type | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33250 | 0.71211 |
| 7 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 7 | forest-cover-type | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 7 | forest-cover-type | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36734 | 0.71249 |
| 7 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41667 | 0.72518 |
| 7 | forest-cover-type | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 7 | forest-cover-type | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37116 | 0.69661 |
| 8 | forest-cover-type | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12460 | 0.50268 |
| 9 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.00000 | +0.00000 |
| 2 | – | 6 | paired | -0.32211 | -0.30584 |
| 3 | backward_elimination | 9 | paired | +0.27073 | +0.20751 |
| 3 | best_party | 9 | paired | +0.27073 | +0.20751 |
| 3 | cost_aware | 9 | paired | +0.27073 | +0.20751 |
| 3 | diversity_selection | 9 | paired | +0.27073 | +0.20751 |
| 3 | dynamic_selection | 9 | paired | +0.25318 | +0.21525 |
| 3 | equal_weights | 9 | paired | +0.22234 | +0.20464 |
| 3 | exhaustive_selection | 9 | paired | +0.27073 | +0.20751 |
| 3 | forward_selection | 9 | paired | +0.27073 | +0.20751 |
| 3 | learned_weights | 9 | paired | +0.26893 | +0.21123 |
| 3 | stacking | 9 | paired | +0.34021 | +0.22732 |
| 3 | threshold | 9 | paired | +0.27073 | +0.20751 |
| 3 | top_k | 9 | paired | +0.27073 | +0.20751 |
| 4 | backward_elimination | 5 | paired | +0.09807 | -0.02071 |
| 4 | best_party | 5 | paired | +0.09807 | -0.02071 |
| 4 | cost_aware | 5 | paired | +0.09807 | -0.02071 |
| 4 | diversity_selection | 5 | paired | +0.09807 | -0.02071 |
| 4 | dynamic_selection | 5 | paired | +0.05826 | -0.01840 |
| 4 | equal_weights | 5 | paired | +0.02781 | -0.02999 |
| 4 | exhaustive_selection | 5 | paired | +0.09807 | -0.02071 |
| 4 | forward_selection | 5 | paired | +0.09807 | -0.02071 |
| 4 | learned_weights | 5 | paired | +0.09488 | -0.02033 |
| 4 | stacking | 5 | paired | +0.18521 | -0.00671 |
| 4 | threshold | 5 | paired | +0.09807 | -0.02071 |
| 4 | top_k | 5 | paired | +0.09807 | -0.02071 |
| 7 | backward_elimination | 6 | paired | -0.09402 | -0.10962 |
| 7 | best_party | 6 | paired | -0.09402 | -0.10962 |
| 7 | cost_aware | 6 | paired | -0.09402 | -0.10962 |
| 7 | diversity_selection | 6 | paired | -0.09402 | -0.10962 |
| 7 | dynamic_selection | 6 | paired | -0.11173 | -0.08705 |
| 7 | equal_weights | 6 | paired | -0.13268 | -0.09412 |
| 7 | exhaustive_selection | 6 | paired | -0.09402 | -0.10962 |
| 7 | forward_selection | 6 | paired | -0.09402 | -0.10962 |
| 7 | learned_weights | 6 | paired | -0.09784 | -0.09374 |
| 7 | stacking | 6 | paired | -0.04851 | -0.08105 |
| 7 | threshold | 6 | paired | -0.09402 | -0.10962 |
| 7 | top_k | 6 | paired | -0.09402 | -0.10962 |
| 8 | – | 5 | paired | -0.22076 | -0.24299 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08866 | +0.03239 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03916 | +0.02684 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06657 | +0.03660 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18095 | -0.18294 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15897 | +0.04652 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1375 | 0.9594 | – | 12820480 | – |
| 2 | – | – | 0.1718 | 0.7690 | – | 16384000 | – |
| 3 | – | – | 1133.8231 | – | backward_elimination 0.3639, best_party 0.3671, cost_aware 0.3942, diversity_selection 0.4232, dynamic_selection 1.0615, equal_weights 0.8202, exhaustive_selection 0.3473, forward_selection 0.3682, learned_weights 1.0050, stacking 0.9743, threshold 0.3785, top_k 0.3190 | 20676608 | – |
| 4 | – | – | 1347.1751 | – | backward_elimination 0.3335, best_party 0.3273, cost_aware 0.2790, diversity_selection 0.3122, dynamic_selection 1.0968, equal_weights 1.0491, exhaustive_selection 0.3635, forward_selection 0.4616, learned_weights 0.9478, stacking 1.0328, threshold 0.2959, top_k 0.3361 | 18464768 | – |
| 5 | – | – | 545.9599 | 0.8429 | – | – | – |
| 6 | – | – | 569.8182 | 0.8123 | – | – | – |
| 7 | – | – | 1534.5247 | – | backward_elimination 0.3395, best_party 0.3189, cost_aware 0.3692, diversity_selection 0.2743, dynamic_selection 1.0228, equal_weights 0.9357, exhaustive_selection 0.3412, forward_selection 0.3656, learned_weights 0.8951, stacking 0.9165, threshold 0.2718, top_k 0.3427 | 20168704 | – |
| 8 | – | – | 0.1617 | 0.6162 | – | 15187968 | – |
| 9 | – | – | 20.3099 | 0.9007 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
