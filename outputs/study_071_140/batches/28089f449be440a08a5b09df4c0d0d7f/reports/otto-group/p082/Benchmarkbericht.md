# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41846 | 0.59567 |
| 2 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 3 | otto-group | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31598 | 0.54913 |
| 4 | otto-group | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50925 | 0.68908 |
| 4 | otto-group | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44312 | 0.59963 |
| 4 | otto-group | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51315 | 0.68382 |
| 4 | otto-group | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50568 | 0.69150 |
| 4 | otto-group | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54722 | 0.71105 |
| 4 | otto-group | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49908 | 0.68746 |
| 4 | otto-group | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50925 | 0.68908 |
| 4 | otto-group | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50925 | 0.68908 |
| 4 | otto-group | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51257 | 0.68754 |
| 4 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70442 | 0.76963 |
| 4 | otto-group | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.44312 | 0.59963 |
| 4 | otto-group | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51315 | 0.68382 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38892 | 0.59300 |
| 7 | otto-group | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51906 | 0.68665 |
| 7 | otto-group | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45367 | 0.58880 |
| 7 | otto-group | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51906 | 0.68665 |
| 7 | otto-group | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51906 | 0.68665 |
| 7 | otto-group | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55280 | 0.71550 |
| 7 | otto-group | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50829 | 0.69659 |
| 7 | otto-group | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51906 | 0.68665 |
| 7 | otto-group | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51906 | 0.68665 |
| 7 | otto-group | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49983 | 0.69425 |
| 7 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70214 | 0.77335 |
| 7 | otto-group | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.45367 | 0.58880 |
| 7 | otto-group | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51572 | 0.69675 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 9 | otto-group | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51880 | 0.69683 |
| 9 | otto-group | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.43161 | 0.62694 |
| 9 | otto-group | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51269 | 0.68883 |
| 9 | otto-group | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51880 | 0.69683 |
| 9 | otto-group | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55621 | 0.71679 |
| 9 | otto-group | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51916 | 0.70103 |
| 9 | otto-group | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51880 | 0.69683 |
| 9 | otto-group | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51880 | 0.69683 |
| 9 | otto-group | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49205 | 0.69013 |
| 9 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70349 | 0.77069 |
| 9 | otto-group | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49980 | 0.69158 |
| 9 | otto-group | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51916 | 0.70103 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.16429 | -0.13801 |
| 3 | – | 8 | paired | -0.26380 | -0.18156 |
| 4 | backward_elimination | 8 | paired | -0.07054 | -0.04161 |
| 4 | best_party | 8 | paired | -0.13667 | -0.13106 |
| 4 | cost_aware | 8 | paired | -0.06664 | -0.04686 |
| 4 | diversity_selection | 8 | paired | -0.07411 | -0.03919 |
| 4 | dynamic_selection | 8 | paired | -0.03256 | -0.01963 |
| 4 | equal_weights | 8 | paired | -0.08071 | -0.04323 |
| 4 | exhaustive_selection | 8 | paired | -0.07054 | -0.04161 |
| 4 | forward_selection | 8 | paired | -0.07054 | -0.04161 |
| 4 | learned_weights | 8 | paired | -0.06721 | -0.04315 |
| 4 | stacking | 8 | paired | +0.12464 | +0.03895 |
| 4 | threshold | 8 | paired | -0.13667 | -0.13106 |
| 4 | top_k | 8 | paired | -0.06664 | -0.04686 |
| 6 | – | 2 | paired | -0.18515 | -0.13744 |
| 7 | backward_elimination | 2 | paired | -0.05502 | -0.04379 |
| 7 | best_party | 2 | paired | -0.12041 | -0.14165 |
| 7 | cost_aware | 2 | paired | -0.05502 | -0.04379 |
| 7 | diversity_selection | 2 | paired | -0.05502 | -0.04379 |
| 7 | dynamic_selection | 2 | paired | -0.02128 | -0.01495 |
| 7 | equal_weights | 2 | paired | -0.06579 | -0.03386 |
| 7 | exhaustive_selection | 2 | paired | -0.05502 | -0.04379 |
| 7 | forward_selection | 2 | paired | -0.05502 | -0.04379 |
| 7 | learned_weights | 2 | paired | -0.07425 | -0.03620 |
| 7 | stacking | 2 | paired | +0.12806 | +0.04291 |
| 7 | threshold | 2 | paired | -0.12041 | -0.14165 |
| 7 | top_k | 2 | paired | -0.05836 | -0.03369 |
| 9 | backward_elimination | 5 | paired | -0.06395 | -0.03685 |
| 9 | best_party | 5 | paired | -0.15114 | -0.10674 |
| 9 | cost_aware | 5 | paired | -0.07006 | -0.04484 |
| 9 | diversity_selection | 5 | paired | -0.06395 | -0.03685 |
| 9 | dynamic_selection | 5 | paired | -0.02654 | -0.01689 |
| 9 | equal_weights | 5 | paired | -0.06359 | -0.03264 |
| 9 | exhaustive_selection | 5 | paired | -0.06395 | -0.03685 |
| 9 | forward_selection | 5 | paired | -0.06395 | -0.03685 |
| 9 | learned_weights | 5 | paired | -0.09070 | -0.04355 |
| 9 | stacking | 5 | paired | +0.12074 | +0.03701 |
| 9 | threshold | 5 | paired | -0.08295 | -0.04210 |
| 9 | top_k | 5 | paired | -0.06359 | -0.03264 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20442 | -0.15234 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07739 | -0.04097 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13607 | -0.12648 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02679 | -0.01716 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12448 | +0.03962 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06436 | -0.03994 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06390 | -0.04517 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06317 | -0.04075 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07003 | -0.03658 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11334 | -0.10493 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06286 | -0.03773 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06317 | -0.04075 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06317 | -0.04075 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0920 | 0.1281 | – | – | – |
| 2 | – | – | 2.7327 | 0.0906 | – | – | – |
| 3 | – | – | 0.0363 | 0.0685 | – | – | – |
| 4 | – | – | 6.9697 | – | backward_elimination 0.3611, best_party 0.1558, cost_aware 0.2647, diversity_selection 0.2428, dynamic_selection 0.3848, equal_weights 0.3853, exhaustive_selection 0.2898, forward_selection 0.2769, learned_weights 0.3539, stacking 0.3733, threshold 0.0817, top_k 0.1551 | – | – |
| 5 | – | – | 3.0371 | 0.0948 | – | – | – |
| 6 | – | – | 0.0460 | 0.0863 | – | – | – |
| 7 | – | – | 6.9665 | – | backward_elimination 0.2489, best_party 0.0634, cost_aware 0.3046, diversity_selection 0.3079, dynamic_selection 0.4712, equal_weights 0.4322, exhaustive_selection 0.2668, forward_selection 0.2393, learned_weights 0.3469, stacking 0.4310, threshold 0.0974, top_k 0.3257 | – | – |
| 8 | – | – | 3.3390 | 0.1054 | – | – | – |
| 9 | – | – | 7.2009 | – | backward_elimination 0.2791, best_party 0.0599, cost_aware 0.2049, diversity_selection 0.3220, dynamic_selection 0.5136, equal_weights 0.3839, exhaustive_selection 0.3563, forward_selection 0.3421, learned_weights 0.3494, stacking 0.3456, threshold 0.1949, top_k 0.3229 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
