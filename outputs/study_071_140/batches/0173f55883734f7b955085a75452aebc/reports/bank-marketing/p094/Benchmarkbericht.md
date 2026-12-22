# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 1 | bank-marketing | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 1 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 1 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 1 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47084 | 0.88311 |
| 1 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50900 | 0.88610 |
| 1 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 1 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 1 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61886 | 0.89141 |
| 1 | bank-marketing | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61795 | 0.89108 |
| 1 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 1 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 2 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51356 | 0.88687 |
| 2 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52465 | 0.88798 |
| 2 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 2 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52827 | 0.88765 |
| 2 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61724 | 0.88809 |
| 2 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52465 | 0.88798 |
| 2 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 5 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60424 | 0.89185 |
| 6 | bank-marketing | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47088 | 0.88322 |
| 6 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51016 | 0.88665 |
| 6 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60123 | 0.88975 |
| 6 | bank-marketing | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.60684 | 0.88997 |
| 6 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61286 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62643 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00368 | +0.00100 |
| 1 | best_party | 9 | paired | +0.00368 | +0.00100 |
| 1 | cost_aware | 9 | paired | +0.00368 | +0.00100 |
| 1 | diversity_selection | 9 | paired | +0.00368 | +0.00100 |
| 1 | dynamic_selection | 9 | paired | -0.15191 | -0.00785 |
| 1 | equal_weights | 9 | paired | -0.11374 | -0.00487 |
| 1 | exhaustive_selection | 9 | paired | +0.00368 | +0.00100 |
| 1 | forward_selection | 9 | paired | +0.00368 | +0.00100 |
| 1 | learned_weights | 9 | paired | -0.00389 | +0.00044 |
| 1 | stacking | 9 | paired | -0.00480 | +0.00011 |
| 1 | threshold | 9 | paired | +0.00368 | +0.00100 |
| 1 | top_k | 9 | paired | +0.00368 | +0.00100 |
| 2 | backward_elimination | 3 | paired | -0.01325 | +0.00033 |
| 2 | best_party | 3 | paired | -0.01325 | +0.00033 |
| 2 | cost_aware | 3 | paired | -0.01325 | +0.00033 |
| 2 | diversity_selection | 3 | paired | -0.01325 | +0.00033 |
| 2 | dynamic_selection | 3 | paired | -0.10393 | -0.00464 |
| 2 | equal_weights | 3 | paired | -0.09285 | -0.00354 |
| 2 | exhaustive_selection | 3 | paired | -0.01325 | +0.00033 |
| 2 | forward_selection | 3 | paired | -0.01325 | +0.00033 |
| 2 | learned_weights | 3 | paired | -0.08923 | -0.00387 |
| 2 | stacking | 3 | paired | -0.00025 | -0.00343 |
| 2 | threshold | 3 | paired | -0.09285 | -0.00354 |
| 2 | top_k | 3 | paired | -0.01325 | +0.00033 |
| 4 | – | 7 | paired | -0.00052 | +0.00000 |
| 5 | – | 3 | paired | -0.01325 | +0.00033 |
| 6 | backward_elimination | 7 | paired | -0.00052 | +0.00000 |
| 6 | best_party | 7 | paired | -0.00052 | +0.00000 |
| 6 | cost_aware | 7 | paired | -0.00052 | +0.00000 |
| 6 | diversity_selection | 7 | paired | -0.00052 | +0.00000 |
| 6 | dynamic_selection | 7 | paired | -0.14250 | -0.00785 |
| 6 | equal_weights | 7 | paired | -0.10322 | -0.00442 |
| 6 | exhaustive_selection | 7 | paired | -0.00052 | +0.00000 |
| 6 | forward_selection | 7 | paired | -0.00052 | +0.00000 |
| 6 | learned_weights | 7 | paired | -0.01215 | -0.00133 |
| 6 | stacking | 7 | paired | -0.00654 | -0.00111 |
| 6 | threshold | 7 | paired | -0.00052 | +0.00000 |
| 6 | top_k | 7 | paired | -0.00052 | +0.00000 |
| 8 | – | 9 | paired | +0.00368 | +0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13278 | -0.00678 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00386 | -0.00147 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03509 | -0.00159 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02989 | -0.00085 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10327 | -0.00428 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.00044 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2187 | – | backward_elimination 0.0124, best_party 0.0113, cost_aware 0.0108, diversity_selection 0.0113, dynamic_selection 0.0232, equal_weights 0.0215, exhaustive_selection 0.0102, forward_selection 0.0109, learned_weights 0.0210, stacking 0.0207, threshold 0.0097, top_k 0.0112 | – | – |
| 2 | – | – | 0.2168 | – | backward_elimination 0.0088, best_party 0.0087, cost_aware 0.0085, diversity_selection 0.0087, dynamic_selection 0.0218, equal_weights 0.0207, exhaustive_selection 0.0084, forward_selection 0.0085, learned_weights 0.0202, stacking 0.0206, threshold 0.0205, top_k 0.0080 | – | – |
| 3 | – | – | 0.2104 | 0.0210 | – | – | – |
| 4 | – | – | 0.0034 | 0.0189 | – | – | – |
| 5 | – | – | 0.0030 | 0.0135 | – | – | – |
| 6 | – | – | 0.2248 | – | backward_elimination 0.0138, best_party 0.0132, cost_aware 0.0133, diversity_selection 0.0141, dynamic_selection 0.0231, equal_weights 0.0208, exhaustive_selection 0.0134, forward_selection 0.0134, learned_weights 0.0212, stacking 0.0206, threshold 0.0142, top_k 0.0137 | – | – |
| 7 | – | – | 0.2198 | 0.0217 | – | – | – |
| 8 | – | – | 0.0035 | 0.0163 | – | – | – |
| 9 | – | – | 0.2132 | 0.0208 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
