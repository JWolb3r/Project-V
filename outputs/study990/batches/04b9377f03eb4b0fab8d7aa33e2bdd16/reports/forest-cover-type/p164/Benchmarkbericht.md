# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.09365 | 0.48760 |
| 2 | forest-cover-type | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12460 | 0.50268 |
| 3 | forest-cover-type | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.14307 | 0.50038 |
| 4 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 4 | forest-cover-type | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 4 | forest-cover-type | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 4 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 4 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35345 | 0.71917 |
| 4 | forest-cover-type | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33250 | 0.71211 |
| 4 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 4 | forest-cover-type | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 4 | forest-cover-type | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36734 | 0.71249 |
| 4 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41667 | 0.72518 |
| 4 | forest-cover-type | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 4 | forest-cover-type | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37116 | 0.69661 |
| 5 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 6 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 7 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 8 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 8 | forest-cover-type | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 8 | forest-cover-type | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 8 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 8 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34683 | 0.70286 |
| 8 | forest-cover-type | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31599 | 0.69225 |
| 8 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 8 | forest-cover-type | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 8 | forest-cover-type | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36258 | 0.69884 |
| 8 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43386 | 0.71492 |
| 8 | forest-cover-type | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 8 | forest-cover-type | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36438 | 0.69511 |
| 9 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |
| 9 | forest-cover-type | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |
| 9 | forest-cover-type | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |
| 9 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |
| 9 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.40361 | 0.72727 |
| 9 | forest-cover-type | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37317 | 0.71568 |
| 9 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |
| 9 | forest-cover-type | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |
| 9 | forest-cover-type | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44023 | 0.72534 |
| 9 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53056 | 0.73896 |
| 9 | forest-cover-type | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |
| 9 | forest-cover-type | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44342 | 0.72496 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00000 | +0.00000 |
| 2 | – | 5 | paired | -0.22076 | -0.24299 |
| 3 | – | 6 | paired | -0.32211 | -0.30584 |
| 4 | backward_elimination | 6 | paired | -0.09402 | -0.10962 |
| 4 | best_party | 6 | paired | -0.09402 | -0.10962 |
| 4 | cost_aware | 6 | paired | -0.09402 | -0.10962 |
| 4 | diversity_selection | 6 | paired | -0.09402 | -0.10962 |
| 4 | dynamic_selection | 6 | paired | -0.11173 | -0.08705 |
| 4 | equal_weights | 6 | paired | -0.13268 | -0.09412 |
| 4 | exhaustive_selection | 6 | paired | -0.09402 | -0.10962 |
| 4 | forward_selection | 6 | paired | -0.09402 | -0.10962 |
| 4 | learned_weights | 6 | paired | -0.09784 | -0.09374 |
| 4 | stacking | 6 | paired | -0.04851 | -0.08105 |
| 4 | threshold | 6 | paired | -0.09402 | -0.10962 |
| 4 | top_k | 6 | paired | -0.09402 | -0.10962 |
| 8 | backward_elimination | 7 | paired | +0.27073 | +0.20751 |
| 8 | best_party | 7 | paired | +0.27073 | +0.20751 |
| 8 | cost_aware | 7 | paired | +0.27073 | +0.20751 |
| 8 | diversity_selection | 7 | paired | +0.27073 | +0.20751 |
| 8 | dynamic_selection | 7 | paired | +0.25318 | +0.21525 |
| 8 | equal_weights | 7 | paired | +0.22234 | +0.20464 |
| 8 | exhaustive_selection | 7 | paired | +0.27073 | +0.20751 |
| 8 | forward_selection | 7 | paired | +0.27073 | +0.20751 |
| 8 | learned_weights | 7 | paired | +0.26893 | +0.21123 |
| 8 | stacking | 7 | paired | +0.34021 | +0.22732 |
| 8 | threshold | 7 | paired | +0.27073 | +0.20751 |
| 8 | top_k | 7 | paired | +0.27073 | +0.20751 |
| 9 | backward_elimination | 5 | paired | +0.09807 | -0.02071 |
| 9 | best_party | 5 | paired | +0.09807 | -0.02071 |
| 9 | cost_aware | 5 | paired | +0.09807 | -0.02071 |
| 9 | diversity_selection | 5 | paired | +0.09807 | -0.02071 |
| 9 | dynamic_selection | 5 | paired | +0.05826 | -0.01840 |
| 9 | equal_weights | 5 | paired | +0.02781 | -0.02999 |
| 9 | exhaustive_selection | 5 | paired | +0.09807 | -0.02071 |
| 9 | forward_selection | 5 | paired | +0.09807 | -0.02071 |
| 9 | learned_weights | 5 | paired | +0.09488 | -0.02033 |
| 9 | stacking | 5 | paired | +0.18521 | -0.00671 |
| 9 | threshold | 5 | paired | +0.09807 | -0.02071 |
| 9 | top_k | 5 | paired | +0.09807 | -0.02071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18095 | -0.18294 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06657 | +0.03660 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15897 | +0.04652 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08866 | +0.03239 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03916 | +0.02684 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09159 | +0.02573 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1677 | 0.8504 | – | 11833344 | – |
| 2 | – | – | 0.1918 | 0.7786 | – | 12767232 | – |
| 3 | – | – | 0.1569 | 0.6751 | – | 16351232 | – |
| 4 | – | – | 1555.2621 | – | backward_elimination 0.3874, best_party 0.2940, cost_aware 0.3804, diversity_selection 0.3397, dynamic_selection 1.0780, equal_weights 0.8172, exhaustive_selection 0.2913, forward_selection 0.3194, learned_weights 0.9909, stacking 0.8519, threshold 0.3460, top_k 0.3485 | 20439040 | – |
| 5 | – | – | 556.2527 | 0.9406 | – | – | – |
| 6 | – | – | 578.4839 | 0.8099 | – | – | – |
| 7 | – | – | 20.6503 | 0.9539 | – | – | – |
| 8 | – | – | 1135.4875 | – | backward_elimination 0.3754, best_party 0.2944, cost_aware 0.2613, diversity_selection 0.3520, dynamic_selection 0.9366, equal_weights 0.8053, exhaustive_selection 0.2753, forward_selection 0.2703, learned_weights 0.8628, stacking 0.8724, threshold 0.3826, top_k 0.3377 | 18100224 | – |
| 9 | – | – | 1352.4635 | – | backward_elimination 0.3770, best_party 0.3407, cost_aware 0.3698, diversity_selection 0.3461, dynamic_selection 1.0244, equal_weights 0.9657, exhaustive_selection 0.3153, forward_selection 0.3555, learned_weights 0.9083, stacking 0.8434, threshold 0.3226, top_k 0.3464 | 20201472 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
