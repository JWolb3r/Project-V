# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87264 | 0.88115 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87264 | 0.88115 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87264 | 0.88115 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88456 | 0.89325 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88401 | 0.89262 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88456 | 0.89325 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87264 | 0.88115 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87264 | 0.88115 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87398 | 0.88247 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87994 | 0.88842 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88456 | 0.89325 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87264 | 0.88115 |
| 2 | unsw-nb15-binary | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87055 | 0.87990 |
| 3 | unsw-nb15-binary | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.88531 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87360 | 0.88261 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87055 | 0.87990 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87055 | 0.87990 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87360 | 0.88261 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87660 | 0.88582 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87360 | 0.88261 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87360 | 0.88261 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87360 | 0.88261 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87117 | 0.88046 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.88573 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87360 | 0.88261 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87360 | 0.88261 |
| 5 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 6 | unsw-nb15-binary | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87264 | 0.88115 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89292 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.88531 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87671 | 0.88531 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89292 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88655 | 0.89504 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89292 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89292 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89292 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87785 | 0.88638 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88525 | 0.89380 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89292 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.88449 | 0.89292 |
| 8 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00039 | -0.00030 |
| 1 | best_party | 9 | paired | -0.00039 | -0.00030 |
| 1 | cost_aware | 9 | paired | -0.00039 | -0.00030 |
| 1 | diversity_selection | 9 | paired | +0.01153 | +0.01181 |
| 1 | dynamic_selection | 9 | paired | +0.01098 | +0.01117 |
| 1 | equal_weights | 9 | paired | +0.01153 | +0.01181 |
| 1 | exhaustive_selection | 9 | paired | -0.00039 | -0.00030 |
| 1 | forward_selection | 9 | paired | -0.00039 | -0.00030 |
| 1 | learned_weights | 9 | paired | +0.00094 | +0.00102 |
| 1 | stacking | 9 | paired | +0.00691 | +0.00697 |
| 1 | threshold | 9 | paired | +0.01153 | +0.01181 |
| 1 | top_k | 9 | paired | -0.00039 | -0.00030 |
| 2 | – | 8 | paired | -0.00639 | -0.00559 |
| 3 | – | 5 | paired | -0.00270 | -0.00269 |
| 4 | backward_elimination | 8 | paired | -0.00334 | -0.00289 |
| 4 | best_party | 8 | paired | -0.00639 | -0.00559 |
| 4 | cost_aware | 8 | paired | -0.00639 | -0.00559 |
| 4 | diversity_selection | 8 | paired | -0.00334 | -0.00289 |
| 4 | dynamic_selection | 8 | paired | -0.00033 | +0.00033 |
| 4 | equal_weights | 8 | paired | -0.00334 | -0.00289 |
| 4 | exhaustive_selection | 8 | paired | -0.00334 | -0.00289 |
| 4 | forward_selection | 8 | paired | -0.00334 | -0.00289 |
| 4 | learned_weights | 8 | paired | -0.00577 | -0.00504 |
| 4 | stacking | 8 | paired | -0.00023 | +0.00024 |
| 4 | threshold | 8 | paired | -0.00334 | -0.00289 |
| 4 | top_k | 8 | paired | -0.00334 | -0.00289 |
| 6 | – | 9 | paired | -0.00039 | -0.00030 |
| 7 | backward_elimination | 5 | paired | +0.00507 | +0.00492 |
| 7 | best_party | 5 | paired | -0.00270 | -0.00269 |
| 7 | cost_aware | 5 | paired | -0.00270 | -0.00269 |
| 7 | diversity_selection | 5 | paired | +0.00507 | +0.00492 |
| 7 | dynamic_selection | 5 | paired | +0.00713 | +0.00704 |
| 7 | equal_weights | 5 | paired | +0.00507 | +0.00492 |
| 7 | exhaustive_selection | 5 | paired | +0.00507 | +0.00492 |
| 7 | forward_selection | 5 | paired | +0.00507 | +0.00492 |
| 7 | learned_weights | 5 | paired | -0.00157 | -0.00162 |
| 7 | stacking | 5 | paired | +0.00584 | +0.00579 |
| 7 | threshold | 5 | paired | +0.00507 | +0.00492 |
| 7 | top_k | 5 | paired | +0.00507 | +0.00492 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00592 | +0.00618 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00442 | +0.00461 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00442 | +0.00461 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00316 | -0.00286 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00213 | -0.00188 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00417 | +0.00433 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00045 | +0.00058 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00316 | -0.00286 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00045 | +0.00058 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00442 | +0.00461 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00045 | +0.00058 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00316 | -0.00286 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00045 | +0.00058 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 277.4779 | – | backward_elimination 2.0537, best_party 1.6307, cost_aware 1.2658, diversity_selection 2.8840, dynamic_selection 2.1862, equal_weights 3.0748, exhaustive_selection 1.1750, forward_selection 1.7579, learned_weights 1.9394, stacking 2.0227, threshold 1.8776, top_k 1.2340 | 26669056 | – |
| 2 | – | – | 0.0942 | 1.6059 | – | 3522560 | – |
| 3 | – | – | 0.0813 | 1.8330 | – | 3391488 | – |
| 4 | – | – | 197.5048 | – | backward_elimination 2.8415, best_party 1.3510, cost_aware 1.9848, diversity_selection 2.4418, dynamic_selection 2.4434, equal_weights 2.6202, exhaustive_selection 2.1807, forward_selection 1.8420, learned_weights 1.8325, stacking 2.0196, threshold 1.9258, top_k 2.4615 | 23166976 | – |
| 5 | – | – | 151.1085 | 2.5583 | – | – | – |
| 6 | – | – | 0.1413 | 1.7661 | – | 4034560 | – |
| 7 | – | – | 262.6074 | – | backward_elimination 2.1093, best_party 1.5408, cost_aware 1.3226, diversity_selection 2.1369, dynamic_selection 2.6017, equal_weights 2.2694, exhaustive_selection 3.2368, forward_selection 2.2463, learned_weights 1.8466, stacking 2.4434, threshold 2.1971, top_k 3.0576 | 23613440 | – |
| 8 | – | – | 156.9028 | 1.6828 | – | – | – |
| 9 | – | – | 160.9483 | 1.4752 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
