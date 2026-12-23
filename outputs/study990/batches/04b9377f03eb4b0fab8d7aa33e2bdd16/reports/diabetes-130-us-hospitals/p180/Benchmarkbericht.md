# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35557 | 0.53643 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23637 | 0.54356 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24500 | 0.54607 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35295 | 0.56774 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36420 | 0.56922 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23907 | 0.54150 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23362 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29657 | 0.55270 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32685 | 0.55701 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31418 | 0.55128 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23361 | 0.53944 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37410 | 0.56063 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35557 | 0.53643 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35557 | 0.53643 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35557 | 0.53643 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35073 | 0.56904 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23713 | 0.54333 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.25749 | 0.54924 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35557 | 0.53643 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35557 | 0.53643 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34535 | 0.57505 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36724 | 0.58121 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35073 | 0.56904 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35557 | 0.53643 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.12109 | -0.00611 |
| 3 | backward_elimination | 6 | paired | -0.01268 | -0.02009 |
| 3 | best_party | 6 | paired | -0.01268 | -0.02009 |
| 3 | cost_aware | 6 | paired | -0.01268 | -0.02009 |
| 3 | diversity_selection | 6 | paired | -0.01268 | -0.02009 |
| 3 | dynamic_selection | 6 | paired | -0.15041 | -0.03716 |
| 3 | equal_weights | 6 | paired | -0.14177 | -0.03465 |
| 3 | exhaustive_selection | 6 | paired | -0.01268 | -0.02009 |
| 3 | forward_selection | 6 | paired | -0.01268 | -0.02009 |
| 3 | learned_weights | 6 | paired | -0.03383 | -0.01298 |
| 3 | stacking | 6 | paired | -0.02258 | -0.01150 |
| 3 | threshold | 6 | paired | -0.01268 | -0.02009 |
| 3 | top_k | 6 | paired | -0.01268 | -0.02009 |
| 5 | backward_elimination | 4 | paired | +0.08057 | +0.01184 |
| 5 | best_party | 4 | paired | +0.08057 | +0.01184 |
| 5 | cost_aware | 4 | paired | +0.08057 | +0.01184 |
| 5 | diversity_selection | 4 | paired | +0.08057 | +0.01184 |
| 5 | dynamic_selection | 4 | paired | +0.00546 | +0.00206 |
| 5 | equal_weights | 4 | paired | +0.00001 | +0.00000 |
| 5 | exhaustive_selection | 4 | paired | +0.08057 | +0.01184 |
| 5 | forward_selection | 4 | paired | +0.08057 | +0.01184 |
| 5 | learned_weights | 4 | paired | +0.06296 | +0.01326 |
| 5 | stacking | 4 | paired | +0.09324 | +0.01757 |
| 5 | threshold | 4 | paired | +0.08057 | +0.01184 |
| 5 | top_k | 4 | paired | +0.08057 | +0.01184 |
| 7 | – | 4 | paired | +0.00000 | +0.00000 |
| 8 | – | 6 | paired | -0.01268 | -0.02009 |
| 9 | backward_elimination | 1 | paired | +0.12109 | -0.00611 |
| 9 | best_party | 1 | paired | +0.12109 | -0.00611 |
| 9 | cost_aware | 1 | paired | +0.12109 | -0.00611 |
| 9 | diversity_selection | 1 | paired | +0.11625 | +0.02650 |
| 9 | dynamic_selection | 1 | paired | +0.00265 | +0.00079 |
| 9 | equal_weights | 1 | paired | +0.02301 | +0.00670 |
| 9 | exhaustive_selection | 1 | paired | +0.12109 | -0.00611 |
| 9 | forward_selection | 1 | paired | +0.12109 | -0.00611 |
| 9 | learned_weights | 1 | paired | +0.11087 | +0.03251 |
| 9 | stacking | 1 | paired | +0.13276 | +0.03867 |
| 9 | threshold | 1 | paired | +0.11625 | +0.02650 |
| 9 | top_k | 1 | paired | +0.12109 | -0.00611 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06138 | +0.00609 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04743 | -0.01144 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.04667 | +0.01093 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06781 | +0.01491 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03614 | -0.00873 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06299 | -0.00478 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06299 | -0.00478 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03958 | -0.00932 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06299 | -0.00478 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06299 | -0.00478 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06299 | -0.00478 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06299 | -0.00478 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06138 | +0.00609 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.3203 | 0.6137 | – | – | – |
| 2 | – | – | 0.0409 | 0.3533 | – | 15872000 | – |
| 3 | – | – | 330.5091 | – | backward_elimination 0.2872, best_party 0.2968, cost_aware 0.3099, diversity_selection 0.2281, dynamic_selection 0.5830, equal_weights 0.5930, exhaustive_selection 0.3028, forward_selection 0.2851, learned_weights 0.6848, stacking 0.6433, threshold 0.2650, top_k 0.2702 | 95084544 | – |
| 4 | – | – | 6.3198 | 0.5900 | – | – | – |
| 5 | – | – | 269.4666 | – | backward_elimination 0.0893, best_party 0.0938, cost_aware 0.0620, diversity_selection 0.0609, dynamic_selection 0.6736, equal_weights 0.7817, exhaustive_selection 0.0745, forward_selection 0.0736, learned_weights 0.6904, stacking 0.5857, threshold 0.0639, top_k 0.0581 | 99348480 | – |
| 6 | – | – | 239.8075 | 0.4431 | – | – | – |
| 7 | – | – | 0.0404 | 0.3280 | – | 13078528 | – |
| 8 | – | – | 0.0348 | 0.3158 | – | 13512704 | – |
| 9 | – | – | 280.4076 | – | backward_elimination 0.2738, best_party 0.3192, cost_aware 0.2743, diversity_selection 0.4730, dynamic_selection 0.6226, equal_weights 0.7282, exhaustive_selection 0.3246, forward_selection 0.3435, learned_weights 0.6740, stacking 0.6294, threshold 0.4058, top_k 0.4435 | 92692480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
