# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.76316 | 0.78947 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.76553 | 0.78070 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.15159 | -0.13158 |
| 2 | backward_elimination | 9 | paired | +0.00985 | +0.00877 |
| 2 | best_party | 9 | paired | +0.00985 | +0.00877 |
| 2 | cost_aware | 9 | paired | +0.00985 | +0.00877 |
| 2 | diversity_selection | 9 | paired | +0.00985 | +0.00877 |
| 2 | dynamic_selection | 9 | paired | +0.00985 | +0.00877 |
| 2 | equal_weights | 9 | paired | +0.00907 | +0.00877 |
| 2 | exhaustive_selection | 9 | paired | +0.00985 | +0.00877 |
| 2 | forward_selection | 9 | paired | +0.00985 | +0.00877 |
| 2 | learned_weights | 9 | paired | +0.00985 | +0.00877 |
| 2 | stacking | 9 | paired | +0.00985 | +0.00877 |
| 2 | threshold | 9 | paired | +0.00985 | +0.00877 |
| 2 | top_k | 9 | paired | +0.00985 | +0.00877 |
| 3 | – | 4 | paired | -0.15907 | -0.14912 |
| 5 | backward_elimination | 8 | paired | -0.00112 | +0.00000 |
| 5 | best_party | 8 | paired | -0.00112 | +0.00000 |
| 5 | cost_aware | 8 | paired | -0.00112 | +0.00000 |
| 5 | diversity_selection | 8 | paired | -0.00112 | +0.00000 |
| 5 | dynamic_selection | 8 | paired | -0.00112 | +0.00000 |
| 5 | equal_weights | 8 | paired | +0.00897 | +0.00877 |
| 5 | exhaustive_selection | 8 | paired | -0.00112 | +0.00000 |
| 5 | forward_selection | 8 | paired | -0.00112 | +0.00000 |
| 5 | learned_weights | 8 | paired | -0.00112 | +0.00000 |
| 5 | stacking | 8 | paired | -0.00112 | +0.00000 |
| 5 | threshold | 8 | paired | -0.00112 | +0.00000 |
| 5 | top_k | 8 | paired | -0.00112 | +0.00000 |
| 6 | – | 8 | paired | -0.00112 | +0.00000 |
| 7 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 4 | paired | +0.01763 | +0.01754 |
| 7 | cost_aware | 4 | paired | +0.01763 | +0.01754 |
| 7 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 4 | paired | +0.02753 | +0.02632 |
| 7 | equal_weights | 4 | paired | +0.00000 | +0.00000 |
| 7 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 4 | paired | +0.02753 | +0.02632 |
| 7 | stacking | 4 | paired | +0.02753 | +0.02632 |
| 7 | threshold | 4 | paired | +0.01763 | +0.01754 |
| 7 | top_k | 4 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01209 | +0.01170 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00879 | +0.00877 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10393 | -0.09357 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00879 | +0.00877 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01209 | +0.01170 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01209 | +0.01170 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00879 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0124 | 0.0048 | – | 16384 | – |
| 2 | – | – | 0.0974 | – | backward_elimination 0.0039, best_party 0.0055, cost_aware 0.0057, diversity_selection 0.0054, dynamic_selection 0.0096, equal_weights 0.0299, exhaustive_selection 0.0052, forward_selection 0.0039, learned_weights 0.0055, stacking 0.0063, threshold 0.0038, top_k 0.0043 | 24576 | – |
| 3 | – | – | 0.0185 | 0.0046 | – | 20480 | – |
| 4 | – | – | 0.0039 | 0.0022 | – | – | – |
| 5 | – | – | 0.0755 | – | backward_elimination 0.0052, best_party 0.0073, cost_aware 0.0050, diversity_selection 0.0049, dynamic_selection 0.0091, equal_weights 0.0155, exhaustive_selection 0.0078, forward_selection 0.0058, learned_weights 0.0101, stacking 0.0087, threshold 0.0077, top_k 0.0055 | 20480 | – |
| 6 | – | – | 0.0179 | 0.0053 | – | 16384 | – |
| 7 | – | – | 0.0799 | – | backward_elimination 0.0082, best_party 0.0054, cost_aware 0.0058, diversity_selection 0.0085, dynamic_selection 0.0104, equal_weights 0.0086, exhaustive_selection 0.0090, forward_selection 0.0091, learned_weights 0.0081, stacking 0.0716, threshold 0.0052, top_k 0.0092 | 327680 | – |
| 8 | – | – | 0.0075 | 0.0025 | – | – | – |
| 9 | – | – | 0.0047 | 0.0038 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
