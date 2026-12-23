# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87919 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90478 | 0.91228 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.04542 | -0.04386 |
| 2 | – | 9 | paired | -0.00092 | +0.00000 |
| 4 | backward_elimination | 9 | paired | +0.01894 | +0.01754 |
| 4 | best_party | 9 | paired | -0.00092 | +0.00000 |
| 4 | cost_aware | 9 | paired | -0.00092 | +0.00000 |
| 4 | diversity_selection | 9 | paired | +0.01894 | +0.01754 |
| 4 | dynamic_selection | 9 | paired | +0.00907 | +0.00877 |
| 4 | equal_weights | 9 | paired | -0.00092 | +0.00000 |
| 4 | exhaustive_selection | 9 | paired | +0.01894 | +0.01754 |
| 4 | forward_selection | 9 | paired | +0.01894 | +0.01754 |
| 4 | learned_weights | 9 | paired | +0.00907 | +0.00877 |
| 4 | stacking | 9 | paired | +0.00084 | +0.00000 |
| 4 | threshold | 9 | paired | -0.00092 | +0.00000 |
| 4 | top_k | 9 | paired | +0.01894 | +0.01754 |
| 5 | – | 8 | paired | +0.02802 | +0.02632 |
| 6 | backward_elimination | 3 | paired | -0.00078 | +0.00000 |
| 6 | best_party | 3 | paired | +0.01826 | +0.01754 |
| 6 | cost_aware | 3 | paired | +0.01826 | +0.01754 |
| 6 | diversity_selection | 3 | paired | +0.01763 | +0.01754 |
| 6 | dynamic_selection | 3 | paired | -0.00078 | +0.00000 |
| 6 | equal_weights | 3 | paired | -0.00985 | -0.00877 |
| 6 | exhaustive_selection | 3 | paired | +0.01763 | +0.01754 |
| 6 | forward_selection | 3 | paired | +0.01763 | +0.01754 |
| 6 | learned_weights | 3 | paired | +0.02753 | +0.02632 |
| 6 | stacking | 3 | paired | -0.00078 | +0.00000 |
| 6 | threshold | 3 | paired | -0.00985 | -0.00877 |
| 6 | top_k | 3 | paired | +0.01826 | +0.01754 |
| 7 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 7 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 7 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 7 | diversity_selection | 8 | paired | -0.00112 | +0.00000 |
| 7 | dynamic_selection | 8 | paired | -0.00112 | +0.00000 |
| 7 | equal_weights | 8 | paired | +0.00897 | +0.00877 |
| 7 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 7 | learned_weights | 8 | paired | +0.03789 | +0.03509 |
| 7 | stacking | 8 | paired | -0.00112 | +0.00000 |
| 7 | threshold | 8 | paired | +0.00897 | +0.00877 |
| 7 | top_k | 8 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00578 | +0.00585 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01240 | +0.01170 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01182 | +0.01170 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02483 | +0.02339 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00605 | +0.00585 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00239 | +0.00292 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00060 | -0.00000 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01219 | +0.01170 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00035 | +0.00000 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00578 | +0.00585 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00060 | -0.00000 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01219 | +0.01170 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00610 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0193 | 0.0047 | – | 20480 | – |
| 2 | – | – | 0.0144 | 0.0045 | – | 16384 | – |
| 3 | – | – | 0.0056 | 0.0036 | – | – | – |
| 4 | – | – | 0.3484 | – | backward_elimination 0.0145, best_party 0.0060, cost_aware 0.0036, diversity_selection 0.0064, dynamic_selection 0.0244, equal_weights 0.0122, exhaustive_selection 0.0058, forward_selection 0.0161, learned_weights 0.0370, stacking 0.0417, threshold 0.0138, top_k 0.0096 | 24576 | – |
| 5 | – | – | 0.0243 | 0.0052 | – | 16384 | – |
| 6 | – | – | 0.3020 | – | backward_elimination 0.0106, best_party 0.0033, cost_aware 0.0036, diversity_selection 0.0112, dynamic_selection 0.0188, equal_weights 0.0128, exhaustive_selection 0.0091, forward_selection 0.0112, learned_weights 0.0208, stacking 0.0205, threshold 0.0181, top_k 0.0035 | 315392 | – |
| 7 | – | – | 0.2268 | – | backward_elimination 0.0090, best_party 0.0037, cost_aware 0.0035, diversity_selection 0.0150, dynamic_selection 0.0189, equal_weights 0.0227, exhaustive_selection 0.0065, forward_selection 0.0071, learned_weights 0.0405, stacking 0.0339, threshold 0.0171, top_k 0.0304 | 20480 | – |
| 8 | – | – | 0.0074 | 0.0074 | – | – | – |
| 9 | – | – | 0.0045 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
