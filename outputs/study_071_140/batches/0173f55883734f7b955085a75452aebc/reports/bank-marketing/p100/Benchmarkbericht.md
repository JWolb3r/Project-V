# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 2 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 3 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 4 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 5 | bank-marketing | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47088 | 0.88322 |
| 5 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52978 | 0.88864 |
| 5 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61132 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61767 | 0.89207 |
| 5 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61392 | 0.89152 |
| 6 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 7 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 8 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47084 | 0.88311 |
| 8 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52097 | 0.88721 |
| 8 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58872 | 0.89119 |
| 8 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60960 | 0.89052 |
| 8 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61225 | 0.89185 |
| 9 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47470 | 0.88356 |
| 9 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.52441 | 0.88765 |
| 9 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61302 | 0.89163 |
| 9 | bank-marketing | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61712 | 0.89163 |
| 9 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62711 | 0.89174 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00054 | +0.00044 |
| 3 | – | 2 | paired | -0.00524 | +0.00033 |
| 5 | backward_elimination | 4 | paired | +0.00054 | +0.00044 |
| 5 | best_party | 4 | paired | +0.00054 | +0.00044 |
| 5 | cost_aware | 4 | paired | +0.00054 | +0.00044 |
| 5 | diversity_selection | 4 | paired | +0.00054 | +0.00044 |
| 5 | dynamic_selection | 4 | paired | -0.14250 | -0.00785 |
| 5 | equal_weights | 4 | paired | -0.08360 | -0.00243 |
| 5 | exhaustive_selection | 4 | paired | +0.00054 | +0.00044 |
| 5 | forward_selection | 4 | paired | +0.00054 | +0.00044 |
| 5 | learned_weights | 4 | paired | -0.00205 | +0.00044 |
| 5 | stacking | 4 | paired | +0.00430 | +0.00100 |
| 5 | threshold | 4 | paired | +0.00054 | +0.00044 |
| 5 | top_k | 4 | paired | +0.00054 | +0.00044 |
| 6 | – | 7 | paired | +0.00436 | +0.00077 |
| 8 | backward_elimination | 2 | paired | -0.00524 | +0.00033 |
| 8 | best_party | 2 | paired | -0.00524 | +0.00033 |
| 8 | cost_aware | 2 | paired | -0.00524 | +0.00033 |
| 8 | diversity_selection | 2 | paired | -0.00524 | +0.00033 |
| 8 | dynamic_selection | 2 | paired | -0.14665 | -0.00840 |
| 8 | equal_weights | 2 | paired | -0.09652 | -0.00431 |
| 8 | exhaustive_selection | 2 | paired | -0.00524 | +0.00033 |
| 8 | forward_selection | 2 | paired | -0.00524 | +0.00033 |
| 8 | learned_weights | 2 | paired | -0.02877 | -0.00033 |
| 8 | stacking | 2 | paired | -0.00789 | -0.00100 |
| 8 | threshold | 2 | paired | -0.00524 | +0.00033 |
| 8 | top_k | 2 | paired | -0.00524 | +0.00033 |
| 9 | backward_elimination | 7 | paired | +0.00436 | +0.00077 |
| 9 | best_party | 7 | paired | +0.00436 | +0.00077 |
| 9 | cost_aware | 7 | paired | +0.00436 | +0.00077 |
| 9 | diversity_selection | 7 | paired | +0.00436 | +0.00077 |
| 9 | dynamic_selection | 7 | paired | -0.14805 | -0.00741 |
| 9 | equal_weights | 7 | paired | -0.09834 | -0.00332 |
| 9 | exhaustive_selection | 7 | paired | +0.00436 | +0.00077 |
| 9 | forward_selection | 7 | paired | +0.00436 | +0.00077 |
| 9 | learned_weights | 7 | paired | -0.00973 | +0.00066 |
| 9 | stacking | 7 | paired | -0.00563 | +0.00066 |
| 9 | threshold | 7 | paired | +0.00436 | +0.00077 |
| 9 | top_k | 7 | paired | +0.00436 | +0.00077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.09282 | -0.00335 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01352 | +0.00026 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00308 | +0.00022 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.14573 | -0.00789 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00011 | +0.00052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0034 | 0.0181 | – | – | – |
| 2 | – | – | 0.2263 | 0.0221 | – | – | – |
| 3 | – | – | 0.0031 | 0.0153 | – | – | – |
| 4 | – | – | 0.2213 | 0.0216 | – | – | – |
| 5 | – | – | 0.2304 | – | backward_elimination 0.0131, best_party 0.0124, cost_aware 0.0125, diversity_selection 0.0126, dynamic_selection 0.0217, equal_weights 0.0204, exhaustive_selection 0.0125, forward_selection 0.0124, learned_weights 0.0213, stacking 0.0205, threshold 0.0128, top_k 0.0115 | – | – |
| 6 | – | – | 0.0033 | 0.0166 | – | – | – |
| 7 | – | – | 0.2248 | 0.0217 | – | – | – |
| 8 | – | – | 0.2274 | – | backward_elimination 0.0120, best_party 0.0110, cost_aware 0.0105, diversity_selection 0.0112, dynamic_selection 0.0221, equal_weights 0.0210, exhaustive_selection 0.0098, forward_selection 0.0110, learned_weights 0.0209, stacking 0.0207, threshold 0.0105, top_k 0.0101 | – | – |
| 9 | – | – | 0.2271 | – | backward_elimination 0.0121, best_party 0.0115, cost_aware 0.0114, diversity_selection 0.0109, dynamic_selection 0.0207, equal_weights 0.0207, exhaustive_selection 0.0108, forward_selection 0.0118, learned_weights 0.0224, stacking 0.0207, threshold 0.0113, top_k 0.0124 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
