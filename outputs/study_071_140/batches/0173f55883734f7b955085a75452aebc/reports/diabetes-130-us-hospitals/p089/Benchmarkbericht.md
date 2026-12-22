# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23370 | 0.53944 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23361 | 0.53944 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39300 | 0.58710 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23487 | 0.54331 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23489 | 0.54336 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38732 | 0.58610 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35547 | 0.58314 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35130 | 0.57741 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23448 | 0.54254 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23448 | 0.54254 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39585 | 0.59008 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35927 | 0.58239 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.06296 | +0.02054 |
| 3 | backward_elimination | 8 | paired | +0.04490 | +0.01287 |
| 3 | best_party | 8 | paired | +0.04490 | +0.01287 |
| 3 | cost_aware | 8 | paired | +0.04490 | +0.01287 |
| 3 | diversity_selection | 8 | paired | +0.04490 | +0.01287 |
| 3 | dynamic_selection | 8 | paired | -0.07270 | -0.02510 |
| 3 | equal_weights | 8 | paired | -0.07279 | -0.02510 |
| 3 | exhaustive_selection | 8 | paired | +0.04490 | +0.01287 |
| 3 | forward_selection | 8 | paired | +0.04490 | +0.01287 |
| 3 | learned_weights | 8 | paired | +0.04490 | +0.01287 |
| 3 | stacking | 8 | paired | +0.08659 | +0.02256 |
| 3 | threshold | 8 | paired | +0.04490 | +0.01287 |
| 3 | top_k | 8 | paired | +0.04490 | +0.01287 |
| 4 | – | 6 | paired | +0.04303 | +0.01318 |
| 5 | backward_elimination | 6 | paired | +0.04303 | +0.01318 |
| 5 | best_party | 6 | paired | +0.04303 | +0.01318 |
| 5 | cost_aware | 6 | paired | +0.04303 | +0.01318 |
| 5 | diversity_selection | 6 | paired | +0.04303 | +0.01318 |
| 5 | dynamic_selection | 6 | paired | -0.07757 | -0.02665 |
| 5 | equal_weights | 6 | paired | -0.07755 | -0.02660 |
| 5 | exhaustive_selection | 6 | paired | +0.04303 | +0.01318 |
| 5 | forward_selection | 6 | paired | +0.04303 | +0.01318 |
| 5 | learned_weights | 6 | paired | +0.04303 | +0.01318 |
| 5 | stacking | 6 | paired | +0.07488 | +0.01614 |
| 5 | threshold | 6 | paired | +0.04303 | +0.01318 |
| 5 | top_k | 6 | paired | +0.04303 | +0.01318 |
| 7 | – | 8 | paired | +0.04490 | +0.01287 |
| 9 | backward_elimination | 1 | paired | +0.06296 | +0.02054 |
| 9 | best_party | 1 | paired | +0.06296 | +0.02054 |
| 9 | cost_aware | 1 | paired | +0.06296 | +0.02054 |
| 9 | diversity_selection | 1 | paired | +0.06296 | +0.02054 |
| 9 | dynamic_selection | 1 | paired | -0.06183 | -0.01931 |
| 9 | equal_weights | 1 | paired | -0.06183 | -0.01931 |
| 9 | exhaustive_selection | 1 | paired | +0.06296 | +0.02054 |
| 9 | forward_selection | 1 | paired | +0.06296 | +0.02054 |
| 9 | learned_weights | 1 | paired | +0.06296 | +0.02054 |
| 9 | stacking | 1 | paired | +0.09954 | +0.02823 |
| 9 | threshold | 1 | paired | +0.06296 | +0.02054 |
| 9 | top_k | 1 | paired | +0.06296 | +0.02054 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.07070 | -0.02369 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.07072 | -0.02367 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08701 | +0.02231 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05030 | +0.01553 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.1906 | 0.3586 | – | – | – |
| 2 | – | – | 0.0631 | 0.3764 | – | – | – |
| 3 | – | – | 12.1527 | – | backward_elimination 0.3330, best_party 0.3345, cost_aware 0.3416, diversity_selection 0.3279, dynamic_selection 1.2162, equal_weights 1.2335, exhaustive_selection 0.3436, forward_selection 0.3543, learned_weights 1.2145, stacking 1.2433, threshold 0.3451, top_k 0.3418 | – | – |
| 4 | – | – | 0.0572 | 0.3124 | – | – | – |
| 5 | – | – | 11.8423 | – | backward_elimination 0.3413, best_party 0.3150, cost_aware 0.2972, diversity_selection 0.2971, dynamic_selection 1.1722, equal_weights 1.1426, exhaustive_selection 0.2501, forward_selection 0.2501, learned_weights 0.9569, stacking 0.9467, threshold 0.2425, top_k 0.2427 | – | – |
| 6 | – | – | 7.5852 | 0.4244 | – | – | – |
| 7 | – | – | 0.0624 | 0.3429 | – | – | – |
| 8 | – | – | 7.1893 | 0.3665 | – | – | – |
| 9 | – | – | 12.3488 | – | backward_elimination 0.2321, best_party 0.2289, cost_aware 0.2304, diversity_selection 0.2341, dynamic_selection 0.8988, equal_weights 0.8763, exhaustive_selection 0.2291, forward_selection 0.2312, learned_weights 0.8908, stacking 0.9236, threshold 0.2580, top_k 0.2444 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
