# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78523 | 0.81579 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89683 | 0.90351 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89683 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89683 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90372 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93137 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90575 | 0.91228 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.12951 | -0.10526 |
| 2 | – | 6 | paired | +0.00103 | +0.00000 |
| 3 | backward_elimination | 4 | paired | +0.03688 | +0.03509 |
| 3 | best_party | 4 | paired | +0.01034 | +0.00877 |
| 3 | cost_aware | 4 | paired | +0.03688 | +0.03509 |
| 3 | diversity_selection | 4 | paired | +0.00909 | +0.00877 |
| 3 | dynamic_selection | 4 | paired | +0.01826 | +0.01754 |
| 3 | equal_weights | 4 | paired | +0.01826 | +0.01754 |
| 3 | exhaustive_selection | 4 | paired | +0.03688 | +0.03509 |
| 3 | forward_selection | 4 | paired | +0.03688 | +0.03509 |
| 3 | learned_weights | 4 | paired | +0.02753 | +0.02632 |
| 3 | stacking | 4 | paired | +0.01826 | +0.01754 |
| 3 | threshold | 4 | paired | +0.01826 | +0.01754 |
| 3 | top_k | 4 | paired | +0.03688 | +0.03509 |
| 5 | backward_elimination | 6 | paired | +0.00897 | +0.00877 |
| 5 | best_party | 6 | paired | +0.00103 | +0.00000 |
| 5 | cost_aware | 6 | paired | +0.00103 | +0.00000 |
| 5 | diversity_selection | 6 | paired | +0.00995 | +0.00877 |
| 5 | dynamic_selection | 6 | paired | +0.00791 | +0.00877 |
| 5 | equal_weights | 6 | paired | -0.00112 | +0.00000 |
| 5 | exhaustive_selection | 6 | paired | +0.00897 | +0.00877 |
| 5 | forward_selection | 6 | paired | +0.00897 | +0.00877 |
| 5 | learned_weights | 6 | paired | +0.04573 | +0.04386 |
| 5 | stacking | 6 | paired | +0.03556 | +0.03509 |
| 5 | threshold | 6 | paired | -0.00112 | +0.00000 |
| 5 | top_k | 6 | paired | +0.00897 | +0.00877 |
| 8 | – | 4 | paired | -0.01983 | -0.01754 |
| 9 | backward_elimination | 7 | paired | -0.00899 | -0.00877 |
| 9 | best_party | 7 | paired | -0.00899 | -0.00877 |
| 9 | cost_aware | 7 | paired | -0.00899 | -0.00877 |
| 9 | diversity_selection | 7 | paired | +0.00985 | +0.00877 |
| 9 | dynamic_selection | 7 | paired | -0.00092 | +0.00000 |
| 9 | equal_weights | 7 | paired | -0.00092 | +0.00000 |
| 9 | exhaustive_selection | 7 | paired | -0.00899 | -0.00877 |
| 9 | forward_selection | 7 | paired | -0.00899 | -0.00877 |
| 9 | learned_weights | 7 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 7 | paired | +0.00907 | +0.00877 |
| 9 | threshold | 7 | paired | +0.00907 | +0.00877 |
| 9 | top_k | 7 | paired | -0.00899 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00963 | +0.00877 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00541 | +0.00585 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00964 | +0.00877 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02097 | +0.02047 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00079 | +0.00000 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00874 | +0.00877 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04944 | -0.04094 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01229 | +0.01170 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.00877 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02442 | +0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0184 | 0.0065 | – | 16384 | – |
| 2 | – | – | 0.0197 | 0.0062 | – | 16384 | – |
| 3 | – | – | 0.2863 | – | backward_elimination 0.0184, best_party 0.0083, cost_aware 0.0096, diversity_selection 0.0161, dynamic_selection 0.0379, equal_weights 0.0132, exhaustive_selection 0.0093, forward_selection 0.0056, learned_weights 0.0120, stacking 0.0662, threshold 0.0851, top_k 0.0453 | 307200 | – |
| 4 | – | – | 0.0070 | 0.0035 | – | – | – |
| 5 | – | – | 0.2936 | – | backward_elimination 0.0198, best_party 0.0055, cost_aware 0.0071, diversity_selection 0.0198, dynamic_selection 0.0209, equal_weights 0.0225, exhaustive_selection 0.0120, forward_selection 0.0068, learned_weights 0.0405, stacking 0.0171, threshold 0.0317, top_k 0.0134 | 20480 | – |
| 6 | – | – | 0.0049 | 0.0044 | – | – | – |
| 7 | – | – | 0.0049 | 0.0028 | – | – | – |
| 8 | – | – | 0.0149 | 0.0269 | – | 20480 | – |
| 9 | – | – | 0.2799 | – | backward_elimination 0.0128, best_party 0.0078, cost_aware 0.0089, diversity_selection 0.0086, dynamic_selection 0.0434, equal_weights 0.0203, exhaustive_selection 0.0066, forward_selection 0.0039, learned_weights 0.0282, stacking 0.0247, threshold 0.0188, top_k 0.0058 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
