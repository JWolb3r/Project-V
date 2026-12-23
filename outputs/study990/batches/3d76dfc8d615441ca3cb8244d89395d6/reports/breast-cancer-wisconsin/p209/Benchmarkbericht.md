# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84202 | 0.85088 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96230 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 7 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93137 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95158 | 0.95614 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93221 | 0.93860 |
| 9 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.01694 | -0.01754 |
| 4 | – | 3 | paired | +0.00937 | +0.00877 |
| 5 | backward_elimination | 3 | paired | -0.00927 | -0.00877 |
| 5 | best_party | 3 | paired | -0.11990 | -0.11404 |
| 5 | cost_aware | 3 | paired | -0.00927 | -0.00877 |
| 5 | diversity_selection | 3 | paired | -0.00927 | -0.00877 |
| 5 | dynamic_selection | 3 | paired | -0.01968 | -0.01754 |
| 5 | equal_weights | 3 | paired | -0.00042 | +0.00000 |
| 5 | exhaustive_selection | 3 | paired | -0.00927 | -0.00877 |
| 5 | forward_selection | 3 | paired | -0.00927 | -0.00877 |
| 5 | learned_weights | 3 | paired | +0.00937 | +0.00877 |
| 5 | stacking | 3 | paired | +0.00039 | +0.00000 |
| 5 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 5 | top_k | 3 | paired | -0.00927 | -0.00877 |
| 7 | – | 2 | paired | -0.03599 | -0.03509 |
| 8 | backward_elimination | 2 | paired | +0.00055 | +0.00000 |
| 8 | best_party | 2 | paired | -0.03599 | -0.03509 |
| 8 | cost_aware | 2 | paired | -0.03599 | -0.03509 |
| 8 | diversity_selection | 2 | paired | +0.00055 | +0.00000 |
| 8 | dynamic_selection | 2 | paired | +0.00055 | +0.00000 |
| 8 | equal_weights | 2 | paired | +0.00055 | +0.00000 |
| 8 | exhaustive_selection | 2 | paired | -0.03599 | -0.03509 |
| 8 | forward_selection | 2 | paired | -0.03599 | -0.03509 |
| 8 | learned_weights | 2 | paired | -0.00871 | -0.00877 |
| 8 | stacking | 2 | paired | +0.00106 | +0.00000 |
| 8 | threshold | 2 | paired | -0.01860 | -0.01754 |
| 8 | top_k | 2 | paired | -0.03599 | -0.03509 |
| 9 | backward_elimination | 6 | paired | +0.01995 | +0.01754 |
| 9 | best_party | 6 | paired | -0.01694 | -0.01754 |
| 9 | cost_aware | 6 | paired | -0.01694 | -0.01754 |
| 9 | diversity_selection | 6 | paired | -0.00933 | -0.00877 |
| 9 | dynamic_selection | 6 | paired | -0.01017 | -0.00877 |
| 9 | equal_weights | 6 | paired | -0.01017 | -0.00877 |
| 9 | exhaustive_selection | 6 | paired | +0.01995 | +0.01754 |
| 9 | forward_selection | 6 | paired | +0.01995 | +0.01754 |
| 9 | learned_weights | 6 | paired | -0.01694 | -0.01754 |
| 9 | stacking | 6 | paired | +0.01004 | +0.00877 |
| 9 | threshold | 6 | paired | -0.00933 | -0.00877 |
| 9 | top_k | 6 | paired | +0.01995 | +0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00335 | -0.00292 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00543 | -0.00585 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01452 | -0.01462 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00844 | -0.00877 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00977 | -0.00877 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00844 | -0.00877 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00844 | -0.00877 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05761 | -0.05556 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00383 | +0.00292 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02073 | -0.02047 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00374 | +0.00292 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00945 | -0.00877 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00602 | -0.00585 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0112 | 0.0051 | – | 20480 | – |
| 2 | – | – | 0.0039 | 0.0035 | – | – | – |
| 3 | – | – | 0.0029 | 0.0056 | – | – | – |
| 4 | – | – | 0.0086 | 0.0033 | – | 24576 | – |
| 5 | – | – | 0.0965 | – | backward_elimination 0.0080, best_party 0.0043, cost_aware 0.0235, diversity_selection 0.0100, dynamic_selection 0.0166, equal_weights 0.0148, exhaustive_selection 0.0100, forward_selection 0.0076, learned_weights 0.0217, stacking 0.0236, threshold 0.0226, top_k 0.0066 | 479232 | – |
| 6 | – | – | 0.0042 | 0.0042 | – | – | – |
| 7 | – | – | 0.0118 | 0.0050 | – | 20480 | – |
| 8 | – | – | 0.1288 | – | backward_elimination 0.0102, best_party 0.0039, cost_aware 0.0040, diversity_selection 0.0106, dynamic_selection 0.0297, equal_weights 0.0308, exhaustive_selection 0.0038, forward_selection 0.0039, learned_weights 0.0374, stacking 0.0261, threshold 0.0197, top_k 0.0040 | 20480 | – |
| 9 | – | – | 0.1345 | – | backward_elimination 0.0092, best_party 0.0040, cost_aware 0.0041, diversity_selection 0.0158, dynamic_selection 0.0249, equal_weights 0.0265, exhaustive_selection 0.0124, forward_selection 0.0279, learned_weights 0.0440, stacking 0.0140, threshold 0.0160, top_k 0.0150 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
