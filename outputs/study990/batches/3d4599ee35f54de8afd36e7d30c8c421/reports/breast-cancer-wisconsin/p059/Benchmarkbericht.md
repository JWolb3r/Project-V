# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90478 | 0.91228 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90478 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88573 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89468 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89468 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89683 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89683 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90575 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90372 | 0.91228 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89683 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90575 | 0.91228 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93495 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.01826 | +0.01754 |
| 1 | best_party | 4 | paired | +0.02753 | +0.02632 |
| 1 | cost_aware | 4 | paired | +0.01826 | +0.01754 |
| 1 | diversity_selection | 4 | paired | +0.01826 | +0.01754 |
| 1 | dynamic_selection | 4 | paired | -0.00985 | -0.00877 |
| 1 | equal_weights | 4 | paired | -0.01983 | -0.01754 |
| 1 | exhaustive_selection | 4 | paired | +0.01826 | +0.01754 |
| 1 | forward_selection | 4 | paired | +0.01826 | +0.01754 |
| 1 | learned_weights | 4 | paired | +0.02753 | +0.02632 |
| 1 | stacking | 4 | paired | +0.00909 | +0.00877 |
| 1 | threshold | 4 | paired | -0.00901 | -0.00877 |
| 1 | top_k | 4 | paired | +0.02753 | +0.02632 |
| 2 | – | 4 | paired | +0.02753 | +0.02632 |
| 3 | – | 8 | paired | +0.02020 | +0.01754 |
| 5 | – | 7 | paired | +0.00995 | +0.00877 |
| 6 | backward_elimination | 7 | paired | +0.00897 | +0.00877 |
| 6 | best_party | 7 | paired | +0.00995 | +0.00877 |
| 6 | cost_aware | 7 | paired | +0.00995 | +0.00877 |
| 6 | diversity_selection | 7 | paired | -0.01007 | -0.00877 |
| 6 | dynamic_selection | 7 | paired | -0.00112 | +0.00000 |
| 6 | equal_weights | 7 | paired | -0.00112 | +0.00000 |
| 6 | exhaustive_selection | 7 | paired | +0.00103 | +0.00000 |
| 6 | forward_selection | 7 | paired | +0.00103 | +0.00000 |
| 6 | learned_weights | 7 | paired | +0.00995 | +0.00877 |
| 6 | stacking | 7 | paired | +0.00791 | +0.00877 |
| 6 | threshold | 7 | paired | -0.01134 | -0.00877 |
| 6 | top_k | 7 | paired | +0.00103 | +0.00000 |
| 9 | backward_elimination | 8 | paired | +0.02020 | +0.01754 |
| 9 | best_party | 8 | paired | +0.02020 | +0.01754 |
| 9 | cost_aware | 8 | paired | +0.02020 | +0.01754 |
| 9 | diversity_selection | 8 | paired | +0.01960 | +0.01754 |
| 9 | dynamic_selection | 8 | paired | +0.00822 | +0.00877 |
| 9 | equal_weights | 8 | paired | -0.00899 | -0.00877 |
| 9 | exhaustive_selection | 8 | paired | +0.02020 | +0.01754 |
| 9 | forward_selection | 8 | paired | +0.02020 | +0.01754 |
| 9 | learned_weights | 8 | paired | +0.02020 | +0.01754 |
| 9 | stacking | 8 | paired | +0.01057 | +0.00877 |
| 9 | threshold | 8 | paired | +0.02020 | +0.01754 |
| 9 | top_k | 8 | paired | +0.02020 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00998 | -0.00877 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01316 | +0.01170 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01625 | +0.01462 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01581 | +0.01462 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01922 | +0.01754 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01922 | +0.01754 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00092 | +0.00000 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01614 | +0.01462 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00926 | +0.00877 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00919 | +0.00877 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01922 | +0.01754 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00005 | +0.00000 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01316 | +0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2094 | – | backward_elimination 0.0153, best_party 0.0060, cost_aware 0.0106, diversity_selection 0.0092, dynamic_selection 0.0139, equal_weights 0.0161, exhaustive_selection 0.0071, forward_selection 0.0091, learned_weights 0.0221, stacking 0.0275, threshold 0.0126, top_k 0.0047 | 311296 | – |
| 2 | – | – | 0.0142 | 0.0033 | – | 20480 | – |
| 3 | – | – | 0.0114 | 0.0032 | – | 16384 | – |
| 4 | – | – | 0.0042 | 0.0025 | – | – | – |
| 5 | – | – | 0.0116 | 0.0035 | – | 16384 | – |
| 6 | – | – | 0.1707 | – | backward_elimination 0.0140, best_party 0.0034, cost_aware 0.0087, diversity_selection 0.0102, dynamic_selection 0.0223, equal_weights 0.0277, exhaustive_selection 0.0081, forward_selection 0.0082, learned_weights 0.0198, stacking 0.0580, threshold 0.0165, top_k 0.0090 | 20480 | – |
| 7 | – | – | 0.0033 | 0.0026 | – | – | – |
| 8 | – | – | 0.0033 | 0.0024 | – | – | – |
| 9 | – | – | 0.3244 | – | backward_elimination 0.0192, best_party 0.0064, cost_aware 0.0048, diversity_selection 0.0080, dynamic_selection 0.0203, equal_weights 0.0184, exhaustive_selection 0.0051, forward_selection 0.0048, learned_weights 0.0141, stacking 0.0139, threshold 0.0034, top_k 0.0034 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
