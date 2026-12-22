# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47374 | 0.88345 |
| 1 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48691 | 0.88466 |
| 1 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53156 | 0.88798 |
| 1 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61052 | 0.89085 |
| 1 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53135 | 0.88477 |
| 3 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47374 | 0.88345 |
| 3 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48409 | 0.88433 |
| 3 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51598 | 0.88687 |
| 3 | bank-marketing | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.88997 |
| 3 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47367 | 0.88322 |
| 5 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48130 | 0.88411 |
| 5 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52449 | 0.88776 |
| 5 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61607 | 0.89119 |
| 5 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 7 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47250 | 0.88245 |
| 8 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00957 | +0.00122 |
| 1 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 1 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 1 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | dynamic_selection | 9 | paired | -0.14901 | -0.00752 |
| 1 | equal_weights | 9 | paired | -0.13584 | -0.00630 |
| 1 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | learned_weights | 9 | paired | -0.09119 | -0.00299 |
| 1 | stacking | 9 | paired | -0.01223 | -0.00011 |
| 1 | threshold | 9 | paired | -0.00957 | +0.00122 |
| 1 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 2 | – | 8 | paired | -0.08203 | -0.00630 |
| 3 | backward_elimination | 4 | paired | -0.01257 | +0.00044 |
| 3 | best_party | 4 | paired | -0.01257 | +0.00044 |
| 3 | cost_aware | 4 | paired | -0.01257 | +0.00044 |
| 3 | diversity_selection | 4 | paired | -0.01257 | +0.00044 |
| 3 | dynamic_selection | 4 | paired | -0.14375 | -0.00807 |
| 3 | equal_weights | 4 | paired | -0.13340 | -0.00719 |
| 3 | exhaustive_selection | 4 | paired | -0.01257 | +0.00044 |
| 3 | forward_selection | 4 | paired | -0.01257 | +0.00044 |
| 3 | learned_weights | 4 | paired | -0.10151 | -0.00464 |
| 3 | stacking | 4 | paired | -0.01278 | -0.00155 |
| 3 | threshold | 4 | paired | -0.01257 | +0.00044 |
| 3 | top_k | 4 | paired | -0.01257 | +0.00044 |
| 5 | backward_elimination | 8 | paired | -0.00153 | +0.00044 |
| 5 | best_party | 8 | paired | -0.00153 | +0.00044 |
| 5 | cost_aware | 8 | paired | -0.00153 | +0.00044 |
| 5 | diversity_selection | 8 | paired | -0.00153 | +0.00044 |
| 5 | dynamic_selection | 8 | paired | -0.13971 | -0.00785 |
| 5 | equal_weights | 8 | paired | -0.13208 | -0.00697 |
| 5 | exhaustive_selection | 8 | paired | -0.00153 | +0.00044 |
| 5 | forward_selection | 8 | paired | -0.00153 | +0.00044 |
| 5 | learned_weights | 8 | paired | -0.08889 | -0.00332 |
| 5 | stacking | 8 | paired | +0.00269 | +0.00011 |
| 5 | threshold | 8 | paired | -0.00153 | +0.00044 |
| 5 | top_k | 8 | paired | -0.00153 | +0.00044 |
| 6 | – | 4 | paired | -0.01257 | +0.00044 |
| 7 | – | 9 | paired | -0.15025 | -0.00851 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09387 | -0.00365 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00744 | -0.00052 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08162 | -0.00479 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00789 | +0.00070 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13377 | -0.00682 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14416 | -0.00781 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2953 | – | backward_elimination 0.0118, best_party 0.0091, cost_aware 0.0094, diversity_selection 0.0086, dynamic_selection 0.0269, equal_weights 0.0256, exhaustive_selection 0.0085, forward_selection 0.0088, learned_weights 0.0255, stacking 0.0254, threshold 0.0084, top_k 0.0088 | – | – |
| 2 | – | – | 0.0031 | 0.0140 | – | – | – |
| 3 | – | – | 0.3023 | – | backward_elimination 0.0089, best_party 0.0086, cost_aware 0.0083, diversity_selection 0.0083, dynamic_selection 0.0263, equal_weights 0.0254, exhaustive_selection 0.0081, forward_selection 0.0077, learned_weights 0.0245, stacking 0.0242, threshold 0.0081, top_k 0.0078 | – | – |
| 4 | – | – | 0.2245 | 0.0236 | – | – | – |
| 5 | – | – | 0.3225 | – | backward_elimination 0.0101, best_party 0.0093, cost_aware 0.0103, diversity_selection 0.0102, dynamic_selection 0.0254, equal_weights 0.0253, exhaustive_selection 0.0100, forward_selection 0.0098, learned_weights 0.0244, stacking 0.0248, threshold 0.0100, top_k 0.0096 | – | – |
| 6 | – | – | 0.0031 | 0.0125 | – | – | – |
| 7 | – | – | 0.0031 | 0.0146 | – | – | – |
| 8 | – | – | 0.2179 | 0.0208 | – | – | – |
| 9 | – | – | 0.2228 | 0.0223 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
