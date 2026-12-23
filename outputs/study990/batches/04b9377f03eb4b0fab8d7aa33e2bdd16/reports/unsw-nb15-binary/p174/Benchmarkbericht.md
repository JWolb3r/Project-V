# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83956 | 0.85055 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88574 | 0.89457 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79243 | 0.80663 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85648 | 0.86714 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88574 | 0.89457 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88235 | 0.89082 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87542 | 0.88379 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88574 | 0.89457 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88574 | 0.89457 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87335 | 0.88205 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88703 | 0.89579 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88288 | 0.89144 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88288 | 0.89144 |
| 3 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87083 | 0.88031 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78643 | 0.79917 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86925 | 0.87824 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87083 | 0.88031 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86425 | 0.87342 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82856 | 0.83634 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87083 | 0.88031 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87083 | 0.88031 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86430 | 0.87308 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87290 | 0.88185 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86925 | 0.87824 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86925 | 0.87824 |
| 5 | unsw-nb15-binary | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70921 | 0.71105 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88484 | 0.89346 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83956 | 0.85055 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88484 | 0.89346 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88484 | 0.89346 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86783 | 0.87863 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83676 | 0.84754 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88484 | 0.89346 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88484 | 0.89346 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84498 | 0.85602 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88508 | 0.89362 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83956 | 0.85055 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88484 | 0.89346 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78643 | 0.79917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.03986 | -0.03745 |
| 2 | backward_elimination | 8 | paired | +0.01271 | +0.01312 |
| 2 | best_party | 8 | paired | -0.08060 | -0.07481 |
| 2 | cost_aware | 8 | paired | -0.01655 | -0.01431 |
| 2 | diversity_selection | 8 | paired | +0.01271 | +0.01312 |
| 2 | dynamic_selection | 8 | paired | +0.00932 | +0.00938 |
| 2 | equal_weights | 8 | paired | +0.00239 | +0.00234 |
| 2 | exhaustive_selection | 8 | paired | +0.01271 | +0.01312 |
| 2 | forward_selection | 8 | paired | +0.01271 | +0.01312 |
| 2 | learned_weights | 8 | paired | +0.00032 | +0.00060 |
| 2 | stacking | 8 | paired | +0.01400 | +0.01434 |
| 2 | threshold | 8 | paired | +0.00985 | +0.00999 |
| 2 | top_k | 8 | paired | +0.00985 | +0.00999 |
| 4 | backward_elimination | 6 | paired | -0.00611 | -0.00518 |
| 4 | best_party | 6 | paired | -0.09050 | -0.08632 |
| 4 | cost_aware | 6 | paired | -0.00769 | -0.00725 |
| 4 | diversity_selection | 6 | paired | -0.00611 | -0.00518 |
| 4 | dynamic_selection | 6 | paired | -0.01269 | -0.01207 |
| 4 | equal_weights | 6 | paired | -0.04838 | -0.04915 |
| 4 | exhaustive_selection | 6 | paired | -0.00611 | -0.00518 |
| 4 | forward_selection | 6 | paired | -0.00611 | -0.00518 |
| 4 | learned_weights | 6 | paired | -0.01264 | -0.01241 |
| 4 | stacking | 6 | paired | -0.00404 | -0.00364 |
| 4 | threshold | 6 | paired | -0.00769 | -0.00725 |
| 4 | top_k | 6 | paired | -0.00769 | -0.00725 |
| 5 | – | 8 | paired | -0.16382 | -0.17040 |
| 7 | backward_elimination | 3 | paired | +0.00542 | +0.00546 |
| 7 | best_party | 3 | paired | -0.03986 | -0.03745 |
| 7 | cost_aware | 3 | paired | +0.00542 | +0.00546 |
| 7 | diversity_selection | 3 | paired | +0.00542 | +0.00546 |
| 7 | dynamic_selection | 3 | paired | -0.01159 | -0.00937 |
| 7 | equal_weights | 3 | paired | -0.04265 | -0.04046 |
| 7 | exhaustive_selection | 3 | paired | +0.00542 | +0.00546 |
| 7 | forward_selection | 3 | paired | +0.00542 | +0.00546 |
| 7 | learned_weights | 3 | paired | -0.03444 | -0.03198 |
| 7 | stacking | 3 | paired | +0.00566 | +0.00562 |
| 7 | threshold | 3 | paired | -0.03986 | -0.03745 |
| 7 | top_k | 3 | paired | +0.00542 | +0.00546 |
| 9 | – | 6 | paired | -0.09050 | -0.08632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00401 | +0.00447 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00401 | +0.00447 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00401 | +0.00447 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00253 | +0.00273 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00627 | -0.00537 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01256 | -0.01157 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00521 | +0.00544 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00401 | +0.00447 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09806 | -0.09806 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07032 | -0.06619 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01559 | -0.01460 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02955 | -0.02909 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00499 | -0.00402 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0451 | 0.8943 | – | 3784704 | – |
| 2 | – | – | 600.1716 | – | backward_elimination 2.3834, best_party 0.8326, cost_aware 0.9608, diversity_selection 3.2441, dynamic_selection 4.1379, equal_weights 4.3126, exhaustive_selection 2.1014, forward_selection 4.1824, learned_weights 5.3948, stacking 6.0116, threshold 4.1169, top_k 2.4087 | 27144192 | – |
| 3 | – | – | 173.2244 | 2.3497 | – | – | – |
| 4 | – | – | 314.2501 | – | backward_elimination 3.5743, best_party 0.6901, cost_aware 1.2343, diversity_selection 3.1261, dynamic_selection 3.6060, equal_weights 4.6932, exhaustive_selection 3.6893, forward_selection 2.9821, learned_weights 2.8435, stacking 2.8768, threshold 1.1160, top_k 1.1904 | 24252416 | – |
| 5 | – | – | 0.0647 | 0.6556 | – | 3592192 | – |
| 6 | – | – | 159.6653 | 2.3248 | – | – | – |
| 7 | – | – | 540.1832 | – | backward_elimination 1.9902, best_party 0.3996, cost_aware 2.0709, diversity_selection 2.3889, dynamic_selection 2.9338, equal_weights 3.2169, exhaustive_selection 2.1597, forward_selection 2.1759, learned_weights 3.3714, stacking 3.9517, threshold 0.7702, top_k 1.5069 | 23445504 | – |
| 8 | – | – | 166.2977 | 1.6720 | – | – | – |
| 9 | – | – | 0.0533 | 0.7262 | – | 2510848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
