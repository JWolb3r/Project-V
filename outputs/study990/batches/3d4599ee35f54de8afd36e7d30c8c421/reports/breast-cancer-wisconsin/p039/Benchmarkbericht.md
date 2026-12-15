# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90372 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89347 | 0.90351 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90478 | 0.91228 |
| 3 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 4 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 5 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.94399 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.02753 | +0.02632 |
| 2 | – | 7 | paired | +0.02924 | +0.02632 |
| 3 | backward_elimination | 6 | paired | -0.01134 | -0.00877 |
| 3 | best_party | 6 | paired | -0.01134 | -0.00877 |
| 3 | cost_aware | 6 | paired | -0.01134 | -0.00877 |
| 3 | diversity_selection | 6 | paired | -0.01134 | -0.00877 |
| 3 | dynamic_selection | 6 | paired | +0.00791 | +0.00877 |
| 3 | equal_weights | 6 | paired | +0.00897 | +0.00877 |
| 3 | exhaustive_selection | 6 | paired | -0.01134 | -0.00877 |
| 3 | forward_selection | 6 | paired | -0.01134 | -0.00877 |
| 3 | learned_weights | 6 | paired | -0.01134 | -0.00877 |
| 3 | stacking | 6 | paired | -0.00234 | +0.00000 |
| 3 | threshold | 6 | paired | +0.00897 | +0.00877 |
| 3 | top_k | 6 | paired | -0.01134 | -0.00877 |
| 4 | – | 6 | paired | -0.01134 | -0.00877 |
| 8 | backward_elimination | 5 | paired | +0.02753 | +0.02632 |
| 8 | best_party | 5 | paired | +0.02753 | +0.02632 |
| 8 | cost_aware | 5 | paired | +0.02753 | +0.02632 |
| 8 | diversity_selection | 5 | paired | +0.02753 | +0.02632 |
| 8 | dynamic_selection | 5 | paired | +0.02753 | +0.02632 |
| 8 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 5 | paired | +0.02753 | +0.02632 |
| 8 | forward_selection | 5 | paired | +0.02753 | +0.02632 |
| 8 | learned_weights | 5 | paired | +0.01826 | +0.01754 |
| 8 | stacking | 5 | paired | +0.01826 | +0.01754 |
| 8 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 5 | paired | +0.02753 | +0.02632 |
| 9 | backward_elimination | 7 | paired | +0.02924 | +0.02632 |
| 9 | best_party | 7 | paired | +0.02924 | +0.02632 |
| 9 | cost_aware | 7 | paired | +0.02924 | +0.02632 |
| 9 | diversity_selection | 7 | paired | +0.02924 | +0.02632 |
| 9 | dynamic_selection | 7 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 7 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 7 | paired | +0.02924 | +0.02632 |
| 9 | forward_selection | 7 | paired | +0.02924 | +0.02632 |
| 9 | learned_weights | 7 | paired | +0.01057 | +0.00877 |
| 9 | stacking | 7 | paired | +0.01057 | +0.00877 |
| 9 | threshold | 7 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 7 | paired | +0.02924 | +0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00583 | +0.00585 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00299 | +0.00292 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00299 | +0.00292 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00883 | +0.00877 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01514 | +0.01462 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01181 | +0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0418 | 0.0033 | – | 20480 | – |
| 2 | – | – | 0.0752 | 0.0034 | – | 16384 | – |
| 3 | – | – | 0.0611 | – | backward_elimination 0.0041, best_party 0.0141, cost_aware 0.0063, diversity_selection 0.0036, dynamic_selection 0.0105, equal_weights 0.0133, exhaustive_selection 0.0045, forward_selection 0.0044, learned_weights 0.0082, stacking 0.0149, threshold 0.0124, top_k 0.0047 | 24576 | – |
| 4 | – | – | 0.0151 | 0.0035 | – | 16384 | – |
| 5 | – | – | 0.0044 | 0.0025 | – | – | – |
| 6 | – | – | 0.0032 | 0.0023 | – | – | – |
| 7 | – | – | 0.0031 | 0.0023 | – | – | – |
| 8 | – | – | 0.0791 | – | backward_elimination 0.0096, best_party 0.0050, cost_aware 0.0060, diversity_selection 0.0058, dynamic_selection 0.0087, equal_weights 0.0112, exhaustive_selection 0.0062, forward_selection 0.0038, learned_weights 0.0245, stacking 0.0104, threshold 0.0054, top_k 0.0035 | 364544 | – |
| 9 | – | – | 0.0825 | – | backward_elimination 0.0055, best_party 0.0050, cost_aware 0.0082, diversity_selection 0.0054, dynamic_selection 0.0090, equal_weights 0.0092, exhaustive_selection 0.0104, forward_selection 0.0054, learned_weights 0.0104, stacking 0.0079, threshold 0.0085, top_k 0.0034 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
