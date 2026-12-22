# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.98115 | 0.98246 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00020 | +0.00000 |
| 2 | best_party | 1 | paired | +0.00020 | +0.00000 |
| 2 | cost_aware | 1 | paired | +0.00020 | +0.00000 |
| 2 | diversity_selection | 1 | paired | -0.01904 | -0.01754 |
| 2 | dynamic_selection | 1 | paired | -0.00968 | -0.00877 |
| 2 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 1 | paired | +0.00020 | +0.00000 |
| 2 | forward_selection | 1 | paired | +0.00020 | +0.00000 |
| 2 | learned_weights | 1 | paired | +0.00020 | +0.00000 |
| 2 | stacking | 1 | paired | -0.01865 | -0.01754 |
| 2 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 2 | top_k | 1 | paired | +0.00020 | +0.00000 |
| 3 | backward_elimination | 4 | paired | +0.01034 | +0.00877 |
| 3 | best_party | 4 | paired | -0.00812 | -0.00877 |
| 3 | cost_aware | 4 | paired | -0.00812 | -0.00877 |
| 3 | diversity_selection | 4 | paired | +0.01970 | +0.01754 |
| 3 | dynamic_selection | 4 | paired | +0.01034 | +0.00877 |
| 3 | equal_weights | 4 | paired | +0.01970 | +0.01754 |
| 3 | exhaustive_selection | 4 | paired | +0.01034 | +0.00877 |
| 3 | forward_selection | 4 | paired | +0.01970 | +0.01754 |
| 3 | learned_weights | 4 | paired | -0.02775 | -0.02632 |
| 3 | stacking | 4 | paired | +0.00991 | +0.00877 |
| 3 | threshold | 4 | paired | +0.01970 | +0.01754 |
| 3 | top_k | 4 | paired | +0.01970 | +0.01754 |
| 6 | – | 5 | paired | +0.00979 | +0.00877 |
| 7 | backward_elimination | 5 | paired | +0.00979 | +0.00877 |
| 7 | best_party | 5 | paired | +0.00979 | +0.00877 |
| 7 | cost_aware | 5 | paired | +0.00979 | +0.00877 |
| 7 | diversity_selection | 5 | paired | +0.00979 | +0.00877 |
| 7 | dynamic_selection | 5 | paired | +0.00979 | +0.00877 |
| 7 | equal_weights | 5 | paired | +0.00979 | +0.00877 |
| 7 | exhaustive_selection | 5 | paired | +0.00979 | +0.00877 |
| 7 | forward_selection | 5 | paired | +0.00979 | +0.00877 |
| 7 | learned_weights | 5 | paired | +0.00979 | +0.00877 |
| 7 | stacking | 5 | paired | +0.00979 | +0.00877 |
| 7 | threshold | 5 | paired | +0.00979 | +0.00877 |
| 7 | top_k | 5 | paired | +0.00979 | +0.00877 |
| 8 | – | 4 | paired | -0.01937 | -0.01754 |
| 9 | – | 1 | paired | -0.02883 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00677 | +0.00585 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00983 | +0.00877 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00348 | +0.00292 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00990 | +0.00877 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00592 | -0.00585 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00990 | +0.00877 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00677 | +0.00585 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00348 | +0.00292 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00983 | +0.00877 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00062 | +0.00000 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00035 | +0.00000 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00062 | +0.00000 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01280 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0055 | 0.0010 | – | – | – |
| 2 | – | – | 0.0218 | – | backward_elimination 0.0025, best_party 0.0019, cost_aware 0.0017, diversity_selection 0.0032, dynamic_selection 0.0046, equal_weights 0.0048, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0047, stacking 0.0044, threshold 0.0048, top_k 0.0020 | – | – |
| 3 | – | – | 0.0230 | – | backward_elimination 0.0032, best_party 0.0018, cost_aware 0.0018, diversity_selection 0.0047, dynamic_selection 0.0051, equal_weights 0.0048, exhaustive_selection 0.0030, forward_selection 0.0049, learned_weights 0.0051, stacking 0.0049, threshold 0.0044, top_k 0.0045 | – | – |
| 4 | – | – | 0.0061 | 0.0011 | – | – | – |
| 5 | – | – | 0.0067 | 0.0012 | – | – | – |
| 6 | – | – | 0.0015 | 0.0019 | – | – | – |
| 7 | – | – | 0.0218 | – | backward_elimination 0.0034, best_party 0.0017, cost_aware 0.0017, diversity_selection 0.0031, dynamic_selection 0.0045, equal_weights 0.0044, exhaustive_selection 0.0030, forward_selection 0.0030, learned_weights 0.0045, stacking 0.0048, threshold 0.0044, top_k 0.0038 | – | – |
| 8 | – | – | 0.0015 | 0.0018 | – | – | – |
| 9 | – | – | 0.0015 | 0.0019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
