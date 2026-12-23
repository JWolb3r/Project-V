# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32623 | 0.55845 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34377 | 0.55845 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34255 | 0.55801 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36988 | 0.57957 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37077 | 0.56763 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37077 | 0.56763 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36988 | 0.57957 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32965 | 0.56934 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36988 | 0.57957 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36988 | 0.57957 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36988 | 0.57957 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37014 | 0.57981 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38088 | 0.58182 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36988 | 0.57957 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36988 | 0.57957 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37077 | 0.56763 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36133 | 0.55333 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37666 | 0.58294 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36817 | 0.56202 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36817 | 0.56202 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37666 | 0.58294 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.33251 | 0.57036 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37666 | 0.58294 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37666 | 0.58294 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37666 | 0.58294 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37543 | 0.58176 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37439 | 0.58112 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37666 | 0.58294 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37666 | 0.58294 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36515 | 0.55254 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.12685 | +0.01079 |
| 2 | best_party | 1 | paired | +0.12685 | +0.01079 |
| 2 | cost_aware | 1 | paired | +0.12685 | +0.01079 |
| 2 | diversity_selection | 1 | paired | +0.12685 | +0.01079 |
| 2 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 1 | paired | +0.09175 | +0.01591 |
| 2 | exhaustive_selection | 1 | paired | +0.12685 | +0.01079 |
| 2 | forward_selection | 1 | paired | +0.12685 | +0.01079 |
| 2 | learned_weights | 1 | paired | +0.10929 | +0.01591 |
| 2 | stacking | 1 | paired | +0.10807 | +0.01547 |
| 2 | threshold | 1 | paired | +0.12685 | +0.01079 |
| 2 | top_k | 1 | paired | +0.12685 | +0.01079 |
| 4 | backward_elimination | 3 | paired | +0.13627 | +0.04013 |
| 4 | best_party | 3 | paired | +0.13716 | +0.02819 |
| 4 | cost_aware | 3 | paired | +0.13716 | +0.02819 |
| 4 | diversity_selection | 3 | paired | +0.13627 | +0.04013 |
| 4 | dynamic_selection | 3 | paired | +0.09605 | +0.02990 |
| 4 | equal_weights | 3 | paired | +0.13627 | +0.04013 |
| 4 | exhaustive_selection | 3 | paired | +0.13627 | +0.04013 |
| 4 | forward_selection | 3 | paired | +0.13627 | +0.04013 |
| 4 | learned_weights | 3 | paired | +0.13653 | +0.04037 |
| 4 | stacking | 3 | paired | +0.14727 | +0.04238 |
| 4 | threshold | 3 | paired | +0.13627 | +0.04013 |
| 4 | top_k | 3 | paired | +0.13627 | +0.04013 |
| 5 | – | 3 | paired | +0.13716 | +0.02819 |
| 7 | – | 1 | paired | +0.12685 | +0.01079 |
| 8 | backward_elimination | 6 | paired | -0.01012 | +0.00222 |
| 8 | best_party | 6 | paired | -0.01860 | -0.01871 |
| 8 | cost_aware | 6 | paired | -0.01860 | -0.01871 |
| 8 | diversity_selection | 6 | paired | -0.01012 | +0.00222 |
| 8 | dynamic_selection | 6 | paired | -0.05426 | -0.01036 |
| 8 | equal_weights | 6 | paired | -0.01012 | +0.00222 |
| 8 | exhaustive_selection | 6 | paired | -0.01012 | +0.00222 |
| 8 | forward_selection | 6 | paired | -0.01012 | +0.00222 |
| 8 | learned_weights | 6 | paired | -0.01135 | +0.00104 |
| 8 | stacking | 6 | paired | -0.01238 | +0.00039 |
| 8 | threshold | 6 | paired | -0.01012 | +0.00222 |
| 8 | top_k | 6 | paired | -0.01012 | +0.00222 |
| 9 | – | 6 | paired | -0.02163 | -0.02818 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08433 | +0.01771 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08433 | +0.01771 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08433 | +0.01771 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01393 | +0.00651 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07263 | +0.01942 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08433 | +0.01771 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07816 | +0.01911 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08099 | +0.01941 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08433 | +0.01771 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08180 | +0.00676 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08180 | +0.00676 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08079 | +0.00360 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08433 | +0.01771 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.5432 | 0.5497 | – | – | – |
| 2 | – | – | 169.4724 | – | backward_elimination 0.3519, best_party 0.2737, cost_aware 0.2683, diversity_selection 0.2882, dynamic_selection 0.6619, equal_weights 0.5478, exhaustive_selection 0.3843, forward_selection 0.2431, learned_weights 0.6482, stacking 0.4736, threshold 0.2559, top_k 0.3154 | 98369536 | – |
| 3 | – | – | 5.9028 | 0.5084 | – | – | – |
| 4 | – | – | 317.5700 | – | backward_elimination 0.5176, best_party 0.3056, cost_aware 0.2938, diversity_selection 0.6256, dynamic_selection 0.5574, equal_weights 0.5791, exhaustive_selection 0.4929, forward_selection 0.5574, learned_weights 0.5462, stacking 0.4548, threshold 0.6026, top_k 0.7708 | 101351424 | – |
| 5 | – | – | 0.0487 | 0.3653 | – | 15110144 | – |
| 6 | – | – | 270.9971 | 0.6245 | – | – | – |
| 7 | – | – | 0.0647 | 0.3385 | – | 12349440 | – |
| 8 | – | – | 321.6097 | – | backward_elimination 0.7343, best_party 0.2611, cost_aware 0.2356, diversity_selection 0.5776, dynamic_selection 0.3873, equal_weights 0.4438, exhaustive_selection 0.5723, forward_selection 0.6056, learned_weights 0.6010, stacking 0.6346, threshold 0.6025, top_k 0.6246 | 95260672 | – |
| 9 | – | – | 0.0427 | 0.3506 | – | 13438976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
