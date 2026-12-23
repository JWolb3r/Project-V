# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 2 | bank-marketing | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64277 | 0.88477 |
| 3 | bank-marketing | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64277 | 0.88477 |
| 3 | bank-marketing | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64277 | 0.88477 |
| 3 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64277 | 0.88477 |
| 3 | bank-marketing | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64277 | 0.88477 |
| 3 | bank-marketing | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.63460 | 0.88621 |
| 3 | bank-marketing | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64277 | 0.88477 |
| 3 | bank-marketing | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64277 | 0.88477 |
| 4 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 4 | bank-marketing | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 4 | bank-marketing | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 4 | bank-marketing | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 4 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46991 | 0.88311 |
| 4 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 4 | bank-marketing | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 4 | bank-marketing | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53852 | 0.88831 |
| 4 | bank-marketing | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60957 | 0.88964 |
| 4 | bank-marketing | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 4 | bank-marketing | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60680 | 0.89262 |
| 5 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 6 | bank-marketing | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.03086 | +0.01449 |
| 2 | – | 7 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 9 | paired | -0.16492 | +0.00608 |
| 3 | best_party | 9 | paired | +0.00892 | +0.00785 |
| 3 | cost_aware | 9 | paired | +0.00892 | +0.00785 |
| 3 | diversity_selection | 9 | paired | +0.00892 | +0.00785 |
| 3 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 3 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 3 | exhaustive_selection | 9 | paired | +0.00892 | +0.00785 |
| 3 | forward_selection | 9 | paired | +0.00892 | +0.00785 |
| 3 | learned_weights | 9 | paired | -0.16492 | +0.00608 |
| 3 | stacking | 9 | paired | +0.00075 | +0.00929 |
| 3 | threshold | 9 | paired | +0.00892 | +0.00785 |
| 3 | top_k | 9 | paired | +0.00892 | +0.00785 |
| 4 | backward_elimination | 5 | paired | -0.03086 | +0.01449 |
| 4 | best_party | 5 | paired | -0.03086 | +0.01449 |
| 4 | cost_aware | 5 | paired | -0.03086 | +0.01449 |
| 4 | diversity_selection | 5 | paired | -0.03086 | +0.01449 |
| 4 | dynamic_selection | 5 | paired | -0.16873 | +0.00487 |
| 4 | equal_weights | 5 | paired | -0.16776 | +0.00498 |
| 4 | exhaustive_selection | 5 | paired | -0.03086 | +0.01449 |
| 4 | forward_selection | 5 | paired | -0.03086 | +0.01449 |
| 4 | learned_weights | 5 | paired | -0.09914 | +0.01017 |
| 4 | stacking | 5 | paired | -0.02809 | +0.01150 |
| 4 | threshold | 5 | paired | -0.03086 | +0.01449 |
| 4 | top_k | 5 | paired | -0.03086 | +0.01449 |
| 6 | – | 9 | paired | -0.16492 | +0.00608 |
| 8 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 7 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 7 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 7 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00731 | +0.00745 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00731 | +0.00745 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11089 | +0.00369 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00731 | +0.00745 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00731 | +0.00745 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00731 | +0.00745 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08802 | +0.00542 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06526 | +0.00686 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00731 | +0.00745 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06526 | +0.00686 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00911 | +0.00693 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00731 | +0.00745 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0160 | 0.0276 | – | 532480 | – |
| 2 | – | – | 0.0333 | 0.0308 | – | 950272 | – |
| 3 | – | – | 18.7616 | – | backward_elimination 0.0329, best_party 0.0192, cost_aware 0.0203, diversity_selection 0.0348, dynamic_selection 0.0775, equal_weights 0.0632, exhaustive_selection 0.0272, forward_selection 0.0211, learned_weights 0.0910, stacking 0.0894, threshold 0.0183, top_k 0.0356 | 5038080 | – |
| 4 | – | – | 36.8851 | – | backward_elimination 0.0198, best_party 0.0174, cost_aware 0.0178, diversity_selection 0.0219, dynamic_selection 0.0713, equal_weights 0.0644, exhaustive_selection 0.0203, forward_selection 0.0168, learned_weights 0.0694, stacking 0.0775, threshold 0.0175, top_k 0.0196 | 6397952 | – |
| 5 | – | – | 21.4022 | 0.0470 | – | – | – |
| 6 | – | – | 0.0166 | 0.0366 | – | 16384 | – |
| 7 | – | – | 0.3195 | 0.0506 | – | – | – |
| 8 | – | – | 0.8706 | – | backward_elimination 0.0271, best_party 0.0255, cost_aware 0.0240, diversity_selection 0.0237, dynamic_selection 0.0902, equal_weights 0.0773, exhaustive_selection 0.0238, forward_selection 0.0242, learned_weights 0.0707, stacking 0.0604, threshold 0.0710, top_k 0.0170 | 6533120 | – |
| 9 | – | – | 19.8516 | 0.0462 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
