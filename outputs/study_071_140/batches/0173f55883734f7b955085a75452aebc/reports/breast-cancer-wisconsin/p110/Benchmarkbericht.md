# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91559 | 0.92105 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97186 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91383 | 0.92105 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.99053 | 0.99123 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.03599 | -0.03509 |
| 4 | backward_elimination | 2 | paired | -0.02883 | -0.02632 |
| 4 | best_party | 2 | paired | -0.02883 | -0.02632 |
| 4 | cost_aware | 2 | paired | -0.02883 | -0.02632 |
| 4 | diversity_selection | 2 | paired | -0.02883 | -0.02632 |
| 4 | dynamic_selection | 2 | paired | -0.01904 | -0.01754 |
| 4 | equal_weights | 2 | paired | -0.01947 | -0.01754 |
| 4 | exhaustive_selection | 2 | paired | -0.02883 | -0.02632 |
| 4 | forward_selection | 2 | paired | -0.02883 | -0.02632 |
| 4 | learned_weights | 2 | paired | -0.02883 | -0.02632 |
| 4 | stacking | 2 | paired | -0.00909 | -0.00877 |
| 4 | threshold | 2 | paired | -0.01947 | -0.01754 |
| 4 | top_k | 2 | paired | -0.02883 | -0.02632 |
| 5 | backward_elimination | 3 | paired | -0.00935 | -0.00877 |
| 5 | best_party | 3 | paired | -0.03774 | -0.03509 |
| 5 | cost_aware | 3 | paired | -0.00935 | -0.00877 |
| 5 | diversity_selection | 3 | paired | -0.00935 | -0.00877 |
| 5 | dynamic_selection | 3 | paired | -0.01937 | -0.01754 |
| 5 | equal_weights | 3 | paired | -0.01860 | -0.01754 |
| 5 | exhaustive_selection | 3 | paired | -0.00935 | -0.00877 |
| 5 | forward_selection | 3 | paired | -0.00935 | -0.00877 |
| 5 | learned_weights | 3 | paired | -0.00935 | -0.00877 |
| 5 | stacking | 3 | paired | -0.01860 | -0.01754 |
| 5 | threshold | 3 | paired | -0.01860 | -0.01754 |
| 5 | top_k | 3 | paired | -0.00935 | -0.00877 |
| 7 | backward_elimination | 6 | paired | +0.02904 | +0.02632 |
| 7 | best_party | 6 | paired | +0.00979 | +0.00877 |
| 7 | cost_aware | 6 | paired | +0.00979 | +0.00877 |
| 7 | diversity_selection | 6 | paired | +0.02904 | +0.02632 |
| 7 | dynamic_selection | 6 | paired | +0.01947 | +0.01754 |
| 7 | equal_weights | 6 | paired | +0.00979 | +0.00877 |
| 7 | exhaustive_selection | 6 | paired | +0.02904 | +0.02632 |
| 7 | forward_selection | 6 | paired | +0.02904 | +0.02632 |
| 7 | learned_weights | 6 | paired | +0.00979 | +0.00877 |
| 7 | stacking | 6 | paired | +0.01947 | +0.01754 |
| 7 | threshold | 6 | paired | +0.00979 | +0.00877 |
| 7 | top_k | 6 | paired | +0.02904 | +0.02632 |
| 8 | – | 2 | paired | -0.02883 | -0.02632 |
| 9 | – | 6 | paired | +0.00979 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00942 | -0.00877 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00274 | -0.00292 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00942 | -0.00877 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01893 | -0.01754 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00946 | -0.00877 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01834 | -0.01754 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00946 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0015 | 0.0019 | – | – | – |
| 2 | – | – | 0.0060 | 0.0011 | – | – | – |
| 3 | – | – | 0.0059 | 0.0011 | – | – | – |
| 4 | – | – | 0.0215 | – | backward_elimination 0.0039, best_party 0.0018, cost_aware 0.0017, diversity_selection 0.0035, dynamic_selection 0.0046, equal_weights 0.0046, exhaustive_selection 0.0034, forward_selection 0.0032, learned_weights 0.0045, stacking 0.0051, threshold 0.0050, top_k 0.0018 | – | – |
| 5 | – | – | 0.0219 | – | backward_elimination 0.0034, best_party 0.0018, cost_aware 0.0031, diversity_selection 0.0031, dynamic_selection 0.0048, equal_weights 0.0045, exhaustive_selection 0.0033, forward_selection 0.0033, learned_weights 0.0046, stacking 0.0048, threshold 0.0048, top_k 0.0031 | – | – |
| 6 | – | – | 0.0069 | 0.0012 | – | – | – |
| 7 | – | – | 0.0232 | – | backward_elimination 0.0031, best_party 0.0017, cost_aware 0.0018, diversity_selection 0.0033, dynamic_selection 0.0045, equal_weights 0.0045, exhaustive_selection 0.0030, forward_selection 0.0033, learned_weights 0.0047, stacking 0.0045, threshold 0.0049, top_k 0.0034 | – | – |
| 8 | – | – | 0.0014 | 0.0017 | – | – | – |
| 9 | – | – | 0.0016 | 0.0019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
