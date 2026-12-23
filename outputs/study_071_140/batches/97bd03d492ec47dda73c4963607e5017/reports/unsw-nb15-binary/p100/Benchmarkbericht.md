# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84818 | 0.85910 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85501 | 0.86637 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84818 | 0.85910 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86371 | 0.87561 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86046 | 0.87207 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85334 | 0.86368 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86318 | 0.87403 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85334 | 0.86368 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87375 | 0.88529 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86902 | 0.88022 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86900 | 0.88063 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85518 | 0.86562 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86900 | 0.88063 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86900 | 0.88063 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85518 | 0.86562 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86876 | 0.88001 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85518 | 0.86562 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85518 | 0.86562 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85518 | 0.86562 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86873 | 0.88027 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86590 | 0.87697 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86900 | 0.88063 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85518 | 0.86562 |
| 7 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 8 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87377 | 0.88531 |
| 9 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86378 | 0.87568 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00206 | +0.00054 |
| 1 | best_party | 7 | paired | -0.00206 | +0.00054 |
| 1 | cost_aware | 7 | paired | -0.00206 | +0.00054 |
| 1 | diversity_selection | 7 | paired | -0.01766 | -0.01604 |
| 1 | dynamic_selection | 7 | paired | -0.01083 | -0.00877 |
| 1 | equal_weights | 7 | paired | -0.01766 | -0.01604 |
| 1 | exhaustive_selection | 7 | paired | -0.00206 | +0.00054 |
| 1 | forward_selection | 7 | paired | -0.00206 | +0.00054 |
| 1 | learned_weights | 7 | paired | -0.00213 | +0.00047 |
| 1 | stacking | 7 | paired | -0.00538 | -0.00307 |
| 1 | threshold | 7 | paired | -0.00206 | +0.00054 |
| 1 | top_k | 7 | paired | -0.00206 | +0.00054 |
| 3 | backward_elimination | 4 | paired | +0.00776 | +0.01012 |
| 3 | best_party | 4 | paired | +0.00776 | +0.01012 |
| 3 | cost_aware | 4 | paired | +0.00776 | +0.01012 |
| 3 | diversity_selection | 4 | paired | -0.01267 | -0.01151 |
| 3 | dynamic_selection | 4 | paired | -0.00283 | -0.00116 |
| 3 | equal_weights | 4 | paired | -0.01267 | -0.01151 |
| 3 | exhaustive_selection | 4 | paired | +0.00776 | +0.01012 |
| 3 | forward_selection | 4 | paired | +0.00776 | +0.01012 |
| 3 | learned_weights | 4 | paired | +0.00774 | +0.01009 |
| 3 | stacking | 4 | paired | +0.00301 | +0.00502 |
| 3 | threshold | 4 | paired | +0.00776 | +0.01012 |
| 3 | top_k | 4 | paired | +0.00776 | +0.01012 |
| 5 | – | 2 | paired | +0.00282 | +0.00524 |
| 6 | backward_elimination | 2 | paired | -0.01100 | -0.00977 |
| 6 | best_party | 2 | paired | +0.00282 | +0.00524 |
| 6 | cost_aware | 2 | paired | +0.00282 | +0.00524 |
| 6 | diversity_selection | 2 | paired | -0.01100 | -0.00977 |
| 6 | dynamic_selection | 2 | paired | +0.00258 | +0.00461 |
| 6 | equal_weights | 2 | paired | -0.01100 | -0.00977 |
| 6 | exhaustive_selection | 2 | paired | -0.01100 | -0.00977 |
| 6 | forward_selection | 2 | paired | -0.01100 | -0.00977 |
| 6 | learned_weights | 2 | paired | +0.00255 | +0.00488 |
| 6 | stacking | 2 | paired | -0.00028 | +0.00158 |
| 6 | threshold | 2 | paired | +0.00282 | +0.00524 |
| 6 | top_k | 2 | paired | -0.01100 | -0.00977 |
| 8 | – | 4 | paired | +0.00776 | +0.01012 |
| 9 | – | 7 | paired | -0.00206 | +0.00054 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00177 | +0.00030 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00177 | +0.00030 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00284 | +0.00530 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00177 | +0.00030 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01378 | -0.01244 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00284 | +0.00530 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01378 | -0.01244 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00088 | +0.00118 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00284 | +0.00530 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00177 | +0.00030 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00369 | -0.00177 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00284 | +0.00530 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00272 | +0.00515 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.7237 | – | backward_elimination 0.3346, best_party 0.2779, cost_aware 0.2833, diversity_selection 0.4034, dynamic_selection 0.4077, equal_weights 0.4202, exhaustive_selection 0.3028, forward_selection 0.3024, learned_weights 0.3915, stacking 0.4044, threshold 0.2869, top_k 0.2595 | – | – |
| 2 | – | – | 6.9861 | 0.4476 | – | – | – |
| 3 | – | – | 4.3258 | – | backward_elimination 0.2819, best_party 0.2790, cost_aware 0.3286, diversity_selection 0.4388, dynamic_selection 0.3738, equal_weights 0.3711, exhaustive_selection 0.2682, forward_selection 0.2565, learned_weights 0.4457, stacking 0.4495, threshold 0.3070, top_k 0.2885 | – | – |
| 4 | – | – | 4.4664 | 0.3571 | – | – | – |
| 5 | – | – | 0.0088 | 0.2024 | – | – | – |
| 6 | – | – | 2.0563 | – | backward_elimination 0.4497, best_party 0.1885, cost_aware 0.1870, diversity_selection 0.3941, dynamic_selection 0.4153, equal_weights 0.3903, exhaustive_selection 0.4810, forward_selection 0.4816, learned_weights 0.4758, stacking 0.4029, threshold 0.1692, top_k 0.3987 | – | – |
| 7 | – | – | 11.7057 | 0.4266 | – | – | – |
| 8 | – | – | 0.0078 | 0.3340 | – | – | – |
| 9 | – | – | 0.0082 | 0.3041 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
