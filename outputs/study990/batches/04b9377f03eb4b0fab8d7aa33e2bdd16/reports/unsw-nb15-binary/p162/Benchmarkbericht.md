# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88056 | 0.88952 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87416 | 0.88301 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87416 | 0.88301 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88056 | 0.88952 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88522 | 0.89446 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88654 | 0.89664 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88056 | 0.88952 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88056 | 0.88952 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87474 | 0.88359 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87707 | 0.88597 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87416 | 0.88301 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87416 | 0.88301 |
| 2 | unsw-nb15-binary | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87416 | 0.88301 |
| 3 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 4 | unsw-nb15-binary | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84456 | 0.85409 |
| 5 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 6 | unsw-nb15-binary | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87209 | 0.88116 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88011 | 0.88953 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87209 | 0.88116 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87209 | 0.88116 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87611 | 0.88564 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88117 | 0.89074 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88428 | 0.89410 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88011 | 0.88953 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88011 | 0.88953 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87407 | 0.88310 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88329 | 0.89305 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88011 | 0.88953 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88011 | 0.88953 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87943 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86788 | 0.87680 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87943 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87943 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88437 | 0.89348 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86860 | 0.87720 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87943 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87943 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87480 | 0.88349 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88342 | 0.89233 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87943 | 0.88831 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87943 | 0.88831 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00752 | +0.00808 |
| 1 | best_party | 8 | paired | +0.00113 | +0.00156 |
| 1 | cost_aware | 8 | paired | +0.00113 | +0.00156 |
| 1 | diversity_selection | 8 | paired | +0.00752 | +0.00808 |
| 1 | dynamic_selection | 8 | paired | +0.01219 | +0.01301 |
| 1 | equal_weights | 8 | paired | +0.01350 | +0.01519 |
| 1 | exhaustive_selection | 8 | paired | +0.00752 | +0.00808 |
| 1 | forward_selection | 8 | paired | +0.00752 | +0.00808 |
| 1 | learned_weights | 8 | paired | +0.00171 | +0.00214 |
| 1 | stacking | 8 | paired | +0.00404 | +0.00452 |
| 1 | threshold | 8 | paired | +0.00113 | +0.00156 |
| 1 | top_k | 8 | paired | +0.00113 | +0.00156 |
| 2 | – | 8 | paired | +0.00113 | +0.00156 |
| 4 | – | 5 | paired | -0.03238 | -0.03140 |
| 6 | – | 3 | paired | -0.00733 | -0.00684 |
| 7 | backward_elimination | 3 | paired | +0.00069 | +0.00153 |
| 7 | best_party | 3 | paired | -0.00733 | -0.00684 |
| 7 | cost_aware | 3 | paired | -0.00733 | -0.00684 |
| 7 | diversity_selection | 3 | paired | -0.00331 | -0.00236 |
| 7 | dynamic_selection | 3 | paired | +0.00175 | +0.00274 |
| 7 | equal_weights | 3 | paired | +0.00486 | +0.00610 |
| 7 | exhaustive_selection | 3 | paired | +0.00069 | +0.00153 |
| 7 | forward_selection | 3 | paired | +0.00069 | +0.00153 |
| 7 | learned_weights | 3 | paired | -0.00535 | -0.00490 |
| 7 | stacking | 3 | paired | +0.00387 | +0.00505 |
| 7 | threshold | 3 | paired | +0.00069 | +0.00153 |
| 7 | top_k | 3 | paired | +0.00069 | +0.00153 |
| 9 | backward_elimination | 5 | paired | +0.00249 | +0.00282 |
| 9 | best_party | 5 | paired | -0.00906 | -0.00869 |
| 9 | cost_aware | 5 | paired | +0.00249 | +0.00282 |
| 9 | diversity_selection | 5 | paired | +0.00249 | +0.00282 |
| 9 | dynamic_selection | 5 | paired | +0.00743 | +0.00799 |
| 9 | equal_weights | 5 | paired | -0.00834 | -0.00829 |
| 9 | exhaustive_selection | 5 | paired | +0.00249 | +0.00282 |
| 9 | forward_selection | 5 | paired | +0.00249 | +0.00282 |
| 9 | learned_weights | 5 | paired | -0.00214 | -0.00200 |
| 9 | stacking | 5 | paired | +0.00648 | +0.00684 |
| 9 | threshold | 5 | paired | +0.00249 | +0.00282 |
| 9 | top_k | 5 | paired | +0.00249 | +0.00282 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00509 | -0.00466 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00357 | +0.00414 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00224 | +0.00284 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00192 | -0.00159 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00334 | +0.00433 |
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00144 | +0.00197 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00357 | +0.00414 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00712 | +0.00791 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00124 | -0.00082 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00480 | +0.00547 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01286 | -0.01223 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00357 | +0.00414 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00144 | +0.00197 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 300.8346 | – | backward_elimination 1.4766, best_party 0.7542, cost_aware 0.5152, diversity_selection 1.1121, dynamic_selection 2.7196, equal_weights 2.6840, exhaustive_selection 1.1958, forward_selection 0.9709, learned_weights 2.7293, stacking 2.6826, threshold 0.6868, top_k 0.4151 | 27037696 | – |
| 2 | – | – | 0.0791 | 0.7548 | – | 2846720 | – |
| 3 | – | – | 160.6814 | 1.8712 | – | – | – |
| 4 | – | – | 0.0391 | 0.7076 | – | 4366336 | – |
| 5 | – | – | 163.2170 | 1.6543 | – | – | – |
| 6 | – | – | 0.0635 | 1.3746 | – | 3973120 | – |
| 7 | – | – | 264.4162 | – | backward_elimination 3.4632, best_party 0.6380, cost_aware 0.7176, diversity_selection 1.2025, dynamic_selection 2.7221, equal_weights 2.5256, exhaustive_selection 1.9273, forward_selection 1.9765, learned_weights 2.7100, stacking 3.4494, threshold 2.5072, top_k 1.8004 | 23220224 | – |
| 8 | – | – | 149.4257 | 1.8685 | – | – | – |
| 9 | – | – | 391.7553 | – | backward_elimination 1.2468, best_party 0.7234, cost_aware 1.3656, diversity_selection 1.5488, dynamic_selection 3.5654, equal_weights 3.0153, exhaustive_selection 1.2184, forward_selection 1.6979, learned_weights 2.6075, stacking 3.6816, threshold 1.0366, top_k 1.6318 | 24502272 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
