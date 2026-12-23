# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87686 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87686 | 0.88596 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90372 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90372 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87686 | 0.88596 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 7 | paired | -0.01894 | -0.01754 |
| 1 | cost_aware | 7 | paired | -0.01894 | -0.01754 |
| 1 | diversity_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 7 | paired | +0.00791 | +0.00877 |
| 1 | equal_weights | 7 | paired | +0.00897 | +0.00877 |
| 1 | exhaustive_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 7 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 7 | paired | -0.00890 | -0.00877 |
| 1 | stacking | 7 | paired | +0.00791 | +0.00877 |
| 1 | threshold | 7 | paired | +0.00897 | +0.00877 |
| 1 | top_k | 7 | paired | +0.00000 | +0.00000 |
| 2 | – | 3 | paired | +0.02697 | +0.02632 |
| 4 | – | 7 | paired | -0.01894 | -0.01754 |
| 5 | backward_elimination | 8 | paired | +0.00985 | +0.00877 |
| 5 | best_party | 8 | paired | +0.01823 | +0.01754 |
| 5 | cost_aware | 8 | paired | +0.01823 | +0.01754 |
| 5 | diversity_selection | 8 | paired | +0.00985 | +0.00877 |
| 5 | dynamic_selection | 8 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 8 | paired | +0.00907 | +0.00877 |
| 5 | exhaustive_selection | 8 | paired | +0.00985 | +0.00877 |
| 5 | forward_selection | 8 | paired | +0.00985 | +0.00877 |
| 5 | learned_weights | 8 | paired | +0.01823 | +0.01754 |
| 5 | stacking | 8 | paired | +0.00907 | +0.00877 |
| 5 | threshold | 8 | paired | +0.00907 | +0.00877 |
| 5 | top_k | 8 | paired | +0.01823 | +0.01754 |
| 6 | – | 8 | paired | +0.01823 | +0.01754 |
| 9 | backward_elimination | 3 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 3 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 3 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 3 | paired | -0.00901 | -0.00877 |
| 9 | equal_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 3 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 3 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 3 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 3 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00037 | -0.00000 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00024 | +0.00000 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00875 | +0.00877 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00024 | +0.00000 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00311 | +0.00292 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00585 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00328 | +0.00292 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00566 | +0.00585 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00608 | +0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1382 | – | backward_elimination 0.0285, best_party 0.0042, cost_aware 0.0065, diversity_selection 0.0407, dynamic_selection 0.0129, equal_weights 0.0133, exhaustive_selection 0.0103, forward_selection 0.0108, learned_weights 0.0129, stacking 0.0138, threshold 0.0140, top_k 0.0057 | 20480 | – |
| 2 | – | – | 0.0227 | 0.0031 | – | 12288 | – |
| 3 | – | – | 0.0042 | 0.0025 | – | – | – |
| 4 | – | – | 0.0128 | 0.0033 | – | 16384 | – |
| 5 | – | – | 0.0792 | – | backward_elimination 0.0095, best_party 0.0076, cost_aware 0.0082, diversity_selection 0.0068, dynamic_selection 0.0252, equal_weights 0.0117, exhaustive_selection 0.0106, forward_selection 0.0087, learned_weights 0.0147, stacking 0.0149, threshold 0.0259, top_k 0.0046 | 24576 | – |
| 6 | – | – | 0.0369 | 0.0031 | – | 16384 | – |
| 7 | – | – | 0.0033 | 0.0022 | – | – | – |
| 8 | – | – | 0.0036 | 0.0025 | – | – | – |
| 9 | – | – | 0.1350 | – | backward_elimination 0.0049, best_party 0.0035, cost_aware 0.0034, diversity_selection 0.0042, dynamic_selection 0.0262, equal_weights 0.0123, exhaustive_selection 0.0101, forward_selection 0.0060, learned_weights 0.0127, stacking 0.0134, threshold 0.0148, top_k 0.0049 | 307200 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
