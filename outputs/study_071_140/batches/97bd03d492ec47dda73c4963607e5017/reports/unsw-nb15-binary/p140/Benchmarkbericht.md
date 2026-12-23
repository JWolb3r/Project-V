# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89651 | 0.90489 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90061 | 0.90915 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89395 | 0.90266 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89651 | 0.90489 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89426 | 0.90294 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89651 | 0.90489 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89651 | 0.90489 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89651 | 0.90489 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90059 | 0.90894 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90105 | 0.90956 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89651 | 0.90489 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89651 | 0.90489 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88558 | 0.89463 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89340 | 0.90163 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87990 | 0.88826 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87990 | 0.88826 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89340 | 0.90163 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89465 | 0.90290 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89655 | 0.90465 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89340 | 0.90163 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89340 | 0.90163 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87990 | 0.88826 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89496 | 0.90306 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89655 | 0.90465 |
| 5 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87990 | 0.88826 |
| 6 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88823 | 0.89714 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88475 | 0.89370 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89648 | 0.90456 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88718 | 0.89577 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88718 | 0.89577 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89648 | 0.90456 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89840 | 0.90684 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89880 | 0.90710 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89648 | 0.90456 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89648 | 0.90456 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88802 | 0.89655 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89912 | 0.90739 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89880 | 0.90710 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89648 | 0.90456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00656 | +0.00673 |
| 1 | best_party | 7 | paired | +0.01066 | +0.01099 |
| 1 | cost_aware | 7 | paired | +0.00400 | +0.00450 |
| 1 | diversity_selection | 7 | paired | +0.00656 | +0.00673 |
| 1 | dynamic_selection | 7 | paired | +0.00431 | +0.00478 |
| 1 | equal_weights | 7 | paired | +0.00656 | +0.00673 |
| 1 | exhaustive_selection | 7 | paired | +0.00656 | +0.00673 |
| 1 | forward_selection | 7 | paired | +0.00656 | +0.00673 |
| 1 | learned_weights | 7 | paired | +0.01065 | +0.01078 |
| 1 | stacking | 7 | paired | +0.01110 | +0.01139 |
| 1 | threshold | 7 | paired | +0.00656 | +0.00673 |
| 1 | top_k | 7 | paired | +0.00656 | +0.00673 |
| 3 | – | 7 | paired | -0.00437 | -0.00354 |
| 5 | backward_elimination | 4 | paired | +0.00312 | +0.00313 |
| 5 | best_party | 4 | paired | -0.01039 | -0.01024 |
| 5 | cost_aware | 4 | paired | -0.01039 | -0.01024 |
| 5 | diversity_selection | 4 | paired | +0.00312 | +0.00313 |
| 5 | dynamic_selection | 4 | paired | +0.00437 | +0.00441 |
| 5 | equal_weights | 4 | paired | +0.00626 | +0.00616 |
| 5 | exhaustive_selection | 4 | paired | +0.00312 | +0.00313 |
| 5 | forward_selection | 4 | paired | +0.00312 | +0.00313 |
| 5 | learned_weights | 4 | paired | -0.01039 | -0.01024 |
| 5 | stacking | 4 | paired | +0.00468 | +0.00456 |
| 5 | threshold | 4 | paired | +0.00626 | +0.00616 |
| 5 | top_k | 4 | paired | -0.01039 | -0.01024 |
| 6 | – | 2 | paired | -0.00259 | -0.00182 |
| 8 | – | 4 | paired | -0.00554 | -0.00480 |
| 9 | backward_elimination | 2 | paired | +0.00566 | +0.00559 |
| 9 | best_party | 2 | paired | -0.00363 | -0.00319 |
| 9 | cost_aware | 2 | paired | -0.00363 | -0.00319 |
| 9 | diversity_selection | 2 | paired | +0.00566 | +0.00559 |
| 9 | dynamic_selection | 2 | paired | +0.00758 | +0.00788 |
| 9 | equal_weights | 2 | paired | +0.00799 | +0.00813 |
| 9 | exhaustive_selection | 2 | paired | +0.00566 | +0.00559 |
| 9 | forward_selection | 2 | paired | +0.00566 | +0.00559 |
| 9 | learned_weights | 2 | paired | -0.00280 | -0.00241 |
| 9 | stacking | 2 | paired | +0.00830 | +0.00842 |
| 9 | threshold | 2 | paired | +0.00799 | +0.00813 |
| 9 | top_k | 2 | paired | +0.00566 | +0.00559 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00511 | +0.00515 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00803 | +0.00813 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00085 | -0.00062 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00511 | +0.00515 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00061 | +0.00070 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00694 | +0.00701 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00112 | -0.00081 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00416 | -0.00338 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00694 | +0.00701 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00511 | +0.00515 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00511 | +0.00515 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00334 | -0.00298 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00542 | +0.00569 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.4321 | – | backward_elimination 0.9244, best_party 0.2627, cost_aware 0.4952, diversity_selection 0.9107, dynamic_selection 0.9059, equal_weights 0.8816, exhaustive_selection 1.0416, forward_selection 0.9829, learned_weights 0.9720, stacking 0.9994, threshold 1.0336, top_k 0.9592 | – | – |
| 2 | – | – | 2.3444 | 0.5936 | – | – | – |
| 3 | – | – | 0.0124 | 0.5315 | – | – | – |
| 4 | – | – | 2.3764 | 0.5663 | – | – | – |
| 5 | – | – | 2.6821 | – | backward_elimination 0.5170, best_party 0.2474, cost_aware 0.2479, diversity_selection 0.5610, dynamic_selection 0.9685, equal_weights 0.9520, exhaustive_selection 0.5716, forward_selection 0.5230, learned_weights 1.0051, stacking 1.0039, threshold 1.0052, top_k 0.2522 | – | – |
| 6 | – | – | 0.0087 | 0.4717 | – | – | – |
| 7 | – | – | 2.5150 | 0.5738 | – | – | – |
| 8 | – | – | 0.0089 | 0.5038 | – | – | – |
| 9 | – | – | 2.3240 | – | backward_elimination 0.7844, best_party 0.2723, cost_aware 0.2758, diversity_selection 0.6408, dynamic_selection 0.8876, equal_weights 0.8982, exhaustive_selection 0.6986, forward_selection 0.6831, learned_weights 0.9165, stacking 0.8951, threshold 0.8965, top_k 0.6854 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
