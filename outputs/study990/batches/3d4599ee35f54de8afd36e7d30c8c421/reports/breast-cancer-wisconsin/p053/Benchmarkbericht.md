# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89683 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89683 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87254 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88798 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67264 | 0.70175 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.73201 | 0.77193 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90256 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85639 | 0.86842 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86669 | 0.87719 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90256 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88308 | 0.89474 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84410 | 0.85965 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90256 | 0.91228 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87686 | 0.88596 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87410 | 0.88596 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86669 | 0.87719 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88446 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71581 | 0.75439 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.05653 | +0.05263 |
| 1 | best_party | 9 | paired | -0.01792 | -0.01754 |
| 1 | cost_aware | 9 | paired | -0.01792 | -0.01754 |
| 1 | diversity_selection | 9 | paired | +0.05653 | +0.05263 |
| 1 | dynamic_selection | 9 | paired | +0.01746 | +0.01754 |
| 1 | equal_weights | 9 | paired | -0.04221 | -0.03509 |
| 1 | exhaustive_selection | 9 | paired | +0.05653 | +0.05263 |
| 1 | forward_selection | 9 | paired | +0.05653 | +0.05263 |
| 1 | learned_weights | 9 | paired | -0.00997 | -0.00877 |
| 1 | stacking | 9 | paired | +0.04716 | +0.04386 |
| 1 | threshold | 9 | paired | -0.02677 | -0.02632 |
| 1 | top_k | 9 | paired | +0.05653 | +0.05263 |
| 2 | – | 7 | paired | -0.25197 | -0.22807 |
| 3 | – | 8 | paired | -0.16380 | -0.13158 |
| 4 | backward_elimination | 8 | paired | +0.00676 | +0.00877 |
| 4 | best_party | 8 | paired | -0.03942 | -0.03509 |
| 4 | cost_aware | 8 | paired | -0.02911 | -0.02632 |
| 4 | diversity_selection | 8 | paired | +0.00676 | +0.00877 |
| 4 | dynamic_selection | 8 | paired | -0.01273 | -0.00877 |
| 4 | equal_weights | 8 | paired | -0.05170 | -0.04386 |
| 4 | exhaustive_selection | 8 | paired | +0.02802 | +0.02632 |
| 4 | forward_selection | 8 | paired | +0.00676 | +0.00877 |
| 4 | learned_weights | 8 | paired | -0.01894 | -0.01754 |
| 4 | stacking | 8 | paired | -0.02171 | -0.01754 |
| 4 | threshold | 8 | paired | -0.02911 | -0.02632 |
| 4 | top_k | 8 | paired | -0.01134 | -0.00877 |
| 5 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 5 | best_party | 7 | paired | +0.00760 | +0.00877 |
| 5 | cost_aware | 7 | paired | +0.00909 | +0.00877 |
| 5 | diversity_selection | 7 | paired | +0.00909 | +0.00877 |
| 5 | dynamic_selection | 7 | paired | +0.00909 | +0.00877 |
| 5 | equal_weights | 7 | paired | -0.01983 | -0.01754 |
| 5 | exhaustive_selection | 7 | paired | +0.00909 | +0.00877 |
| 5 | forward_selection | 7 | paired | +0.00909 | +0.00877 |
| 5 | learned_weights | 7 | paired | +0.02753 | +0.02632 |
| 5 | stacking | 7 | paired | +0.00000 | +0.00000 |
| 5 | threshold | 7 | paired | +0.00909 | +0.00877 |
| 5 | top_k | 7 | paired | +0.00909 | +0.00877 |
| 6 | – | 9 | paired | -0.19894 | -0.16667 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01658 | -0.01462 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03121 | +0.02924 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01265 | -0.01170 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01809 | +0.01754 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00461 | +0.00585 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00046 | -0.00000 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02413 | +0.02339 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00849 | +0.00877 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02413 | +0.02339 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20490 | -0.17544 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01560 | -0.01462 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03791 | -0.03216 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02110 | +0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2064 | – | backward_elimination 0.0095, best_party 0.0038, cost_aware 0.0036, diversity_selection 0.0084, dynamic_selection 0.0408, equal_weights 0.0127, exhaustive_selection 0.0080, forward_selection 0.0179, learned_weights 0.0292, stacking 0.0228, threshold 0.0091, top_k 0.0191 | 24576 | – |
| 2 | – | – | 0.1207 | 0.0036 | – | 20480 | – |
| 3 | – | – | 0.0165 | 0.0033 | – | 32768 | – |
| 4 | – | – | 0.2194 | – | backward_elimination 0.0082, best_party 0.0034, cost_aware 0.0086, diversity_selection 0.0091, dynamic_selection 0.0424, equal_weights 0.0133, exhaustive_selection 0.0062, forward_selection 0.0078, learned_weights 0.0256, stacking 0.0230, threshold 0.0399, top_k 0.0195 | 20480 | – |
| 5 | – | – | 0.2123 | – | backward_elimination 0.0274, best_party 0.0077, cost_aware 0.0414, diversity_selection 0.0211, dynamic_selection 0.0240, equal_weights 0.0228, exhaustive_selection 0.0096, forward_selection 0.0059, learned_weights 0.0479, stacking 0.0126, threshold 0.0134, top_k 0.0107 | 352256 | – |
| 6 | – | – | 0.0456 | 0.0032 | – | 20480 | – |
| 7 | – | – | 0.0045 | 0.0028 | – | – | – |
| 8 | – | – | 0.0035 | 0.0026 | – | – | – |
| 9 | – | – | 0.0037 | 0.0043 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
