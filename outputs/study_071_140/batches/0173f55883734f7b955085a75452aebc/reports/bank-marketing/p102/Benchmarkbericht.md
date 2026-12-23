# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47084 | 0.88311 |
| 2 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 3 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46991 | 0.88311 |
| 3 | bank-marketing | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48031 | 0.88389 |
| 3 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51423 | 0.88665 |
| 3 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60868 | 0.89063 |
| 3 | bank-marketing | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51423 | 0.88665 |
| 3 | bank-marketing | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 4 | bank-marketing | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47140 | 0.88190 |
| 5 | bank-marketing | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 6 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47370 | 0.88334 |
| 7 | bank-marketing | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47750 | 0.88367 |
| 7 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53332 | 0.88831 |
| 7 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61593 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51852 | 0.88709 |
| 7 | bank-marketing | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 8 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 9 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46987 | 0.88300 |
| 9 | bank-marketing | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48126 | 0.88400 |
| 9 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52363 | 0.88765 |
| 9 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60955 | 0.88875 |
| 9 | bank-marketing | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.14254 | -0.00796 |
| 3 | backward_elimination | 8 | paired | -0.00957 | +0.00122 |
| 3 | best_party | 8 | paired | -0.00957 | +0.00122 |
| 3 | cost_aware | 8 | paired | -0.00957 | +0.00122 |
| 3 | diversity_selection | 8 | paired | -0.00957 | +0.00122 |
| 3 | dynamic_selection | 8 | paired | -0.15284 | -0.00785 |
| 3 | equal_weights | 8 | paired | -0.14244 | -0.00708 |
| 3 | exhaustive_selection | 8 | paired | -0.00957 | +0.00122 |
| 3 | forward_selection | 8 | paired | -0.00957 | +0.00122 |
| 3 | learned_weights | 8 | paired | -0.10852 | -0.00431 |
| 3 | stacking | 8 | paired | -0.01407 | -0.00033 |
| 3 | threshold | 8 | paired | -0.10852 | -0.00431 |
| 3 | top_k | 8 | paired | -0.00957 | +0.00122 |
| 4 | – | 2 | paired | -0.14609 | -0.00962 |
| 5 | – | 8 | paired | -0.00957 | +0.00122 |
| 7 | backward_elimination | 6 | paired | -0.00153 | +0.00044 |
| 7 | best_party | 6 | paired | -0.00153 | +0.00044 |
| 7 | cost_aware | 6 | paired | -0.00153 | +0.00044 |
| 7 | diversity_selection | 6 | paired | -0.00153 | +0.00044 |
| 7 | dynamic_selection | 6 | paired | -0.13967 | -0.00774 |
| 7 | equal_weights | 6 | paired | -0.13588 | -0.00741 |
| 7 | exhaustive_selection | 6 | paired | -0.00153 | +0.00044 |
| 7 | forward_selection | 6 | paired | -0.00153 | +0.00044 |
| 7 | learned_weights | 6 | paired | -0.08006 | -0.00276 |
| 7 | stacking | 6 | paired | +0.00255 | +0.00000 |
| 7 | threshold | 6 | paired | -0.09486 | -0.00398 |
| 7 | top_k | 6 | paired | -0.00153 | +0.00044 |
| 9 | backward_elimination | 2 | paired | -0.01312 | +0.00044 |
| 9 | best_party | 2 | paired | -0.01312 | +0.00044 |
| 9 | cost_aware | 2 | paired | -0.01312 | +0.00044 |
| 9 | diversity_selection | 2 | paired | -0.01312 | +0.00044 |
| 9 | dynamic_selection | 2 | paired | -0.14762 | -0.00851 |
| 9 | equal_weights | 2 | paired | -0.13623 | -0.00752 |
| 9 | exhaustive_selection | 2 | paired | -0.01312 | +0.00044 |
| 9 | forward_selection | 2 | paired | -0.01312 | +0.00044 |
| 9 | learned_weights | 2 | paired | -0.09386 | -0.00387 |
| 9 | stacking | 2 | paired | -0.00794 | -0.00276 |
| 9 | threshold | 2 | paired | -0.01312 | +0.00044 |
| 9 | top_k | 2 | paired | -0.01312 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00649 | -0.00103 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07217 | -0.00262 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14671 | -0.00804 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13818 | -0.00734 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09940 | -0.00546 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09415 | -0.00365 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0031 | 0.0132 | – | – | – |
| 2 | – | – | 0.2256 | 0.0227 | – | – | – |
| 3 | – | – | 0.2941 | – | backward_elimination 0.0104, best_party 0.0099, cost_aware 0.0095, diversity_selection 0.0098, dynamic_selection 0.0265, equal_weights 0.0272, exhaustive_selection 0.0096, forward_selection 0.0094, learned_weights 0.0256, stacking 0.0253, threshold 0.0166, top_k 0.0086 | – | – |
| 4 | – | – | 0.0030 | 0.0131 | – | – | – |
| 5 | – | – | 0.0031 | 0.0152 | – | – | – |
| 6 | – | – | 0.2450 | 0.0222 | – | – | – |
| 7 | – | – | 0.3250 | – | backward_elimination 0.0100, best_party 0.0097, cost_aware 0.0095, diversity_selection 0.0094, dynamic_selection 0.0253, equal_weights 0.0247, exhaustive_selection 0.0099, forward_selection 0.0098, learned_weights 0.0253, stacking 0.0253, threshold 0.0173, top_k 0.0095 | – | – |
| 8 | – | – | 0.2188 | 0.0221 | – | – | – |
| 9 | – | – | 0.2914 | – | backward_elimination 0.0102, best_party 0.0100, cost_aware 0.0105, diversity_selection 0.0098, dynamic_selection 0.0273, equal_weights 0.0260, exhaustive_selection 0.0096, forward_selection 0.0096, learned_weights 0.0267, stacking 0.0263, threshold 0.0105, top_k 0.0107 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
