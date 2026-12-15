# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90575 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92297 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90575 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93495 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90478 | 0.91228 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88573 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89683 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89683 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90372 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88446 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89683 | 0.90351 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.02020 | +0.01754 |
| 2 | – | 6 | paired | +0.00995 | +0.00877 |
| 3 | backward_elimination | 7 | paired | +0.02020 | +0.01754 |
| 3 | best_party | 7 | paired | +0.02020 | +0.01754 |
| 3 | cost_aware | 7 | paired | +0.02020 | +0.01754 |
| 3 | diversity_selection | 7 | paired | +0.01960 | +0.01754 |
| 3 | dynamic_selection | 7 | paired | +0.00822 | +0.00877 |
| 3 | equal_weights | 7 | paired | -0.00899 | -0.00877 |
| 3 | exhaustive_selection | 7 | paired | +0.02020 | +0.01754 |
| 3 | forward_selection | 7 | paired | +0.02020 | +0.01754 |
| 3 | learned_weights | 7 | paired | +0.02020 | +0.01754 |
| 3 | stacking | 7 | paired | +0.01057 | +0.00877 |
| 3 | threshold | 7 | paired | +0.02020 | +0.01754 |
| 3 | top_k | 7 | paired | +0.02020 | +0.01754 |
| 5 | – | 4 | paired | +0.02753 | +0.02632 |
| 8 | backward_elimination | 4 | paired | +0.01826 | +0.01754 |
| 8 | best_party | 4 | paired | +0.02753 | +0.02632 |
| 8 | cost_aware | 4 | paired | +0.01826 | +0.01754 |
| 8 | diversity_selection | 4 | paired | +0.01826 | +0.01754 |
| 8 | dynamic_selection | 4 | paired | -0.00985 | -0.00877 |
| 8 | equal_weights | 4 | paired | -0.01983 | -0.01754 |
| 8 | exhaustive_selection | 4 | paired | +0.01826 | +0.01754 |
| 8 | forward_selection | 4 | paired | +0.01826 | +0.01754 |
| 8 | learned_weights | 4 | paired | +0.02753 | +0.02632 |
| 8 | stacking | 4 | paired | +0.00909 | +0.00877 |
| 8 | threshold | 4 | paired | -0.00901 | -0.00877 |
| 8 | top_k | 4 | paired | +0.02753 | +0.02632 |
| 9 | backward_elimination | 6 | paired | +0.00897 | +0.00877 |
| 9 | best_party | 6 | paired | +0.00995 | +0.00877 |
| 9 | cost_aware | 6 | paired | +0.00995 | +0.00877 |
| 9 | diversity_selection | 6 | paired | -0.01007 | -0.00877 |
| 9 | dynamic_selection | 6 | paired | -0.00112 | +0.00000 |
| 9 | equal_weights | 6 | paired | -0.00112 | +0.00000 |
| 9 | exhaustive_selection | 6 | paired | +0.00103 | +0.00000 |
| 9 | forward_selection | 6 | paired | +0.00103 | +0.00000 |
| 9 | learned_weights | 6 | paired | +0.00995 | +0.00877 |
| 9 | stacking | 6 | paired | +0.00791 | +0.00877 |
| 9 | threshold | 6 | paired | -0.01134 | -0.00877 |
| 9 | top_k | 6 | paired | +0.00103 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01922 | +0.01754 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01581 | +0.01462 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00092 | +0.00000 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01614 | +0.01462 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01316 | +0.01170 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00005 | +0.00000 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00926 | +0.00877 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01316 | +0.01170 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01922 | +0.01754 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00998 | -0.00877 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01922 | +0.01754 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01625 | +0.01462 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00919 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0265 | 0.0063 | – | 0 | – |
| 2 | – | – | 0.0258 | 0.0048 | – | 16384 | – |
| 3 | – | – | 0.2109 | – | backward_elimination 0.0042, best_party 0.0044, cost_aware 0.0059, diversity_selection 0.0076, dynamic_selection 0.0360, equal_weights 0.0261, exhaustive_selection 0.0070, forward_selection 0.0094, learned_weights 0.0157, stacking 0.0170, threshold 0.0038, top_k 0.0034 | 20480 | – |
| 4 | – | – | 0.0060 | 0.0026 | – | – | – |
| 5 | – | – | 0.0270 | 0.0049 | – | 20480 | – |
| 6 | – | – | 0.0046 | 0.0036 | – | – | – |
| 7 | – | – | 0.0182 | 0.0037 | – | – | – |
| 8 | – | – | 0.2762 | – | backward_elimination 0.0056, best_party 0.0037, cost_aware 0.0094, diversity_selection 0.0078, dynamic_selection 0.0119, equal_weights 0.0211, exhaustive_selection 0.0218, forward_selection 0.0144, learned_weights 0.0311, stacking 0.0278, threshold 0.0098, top_k 0.0051 | 311296 | – |
| 9 | – | – | 0.3664 | – | backward_elimination 0.0090, best_party 0.0034, cost_aware 0.0128, diversity_selection 0.0471, dynamic_selection 0.0147, equal_weights 0.0215, exhaustive_selection 0.0106, forward_selection 0.0239, learned_weights 0.0273, stacking 0.0197, threshold 0.0161, top_k 0.0085 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
