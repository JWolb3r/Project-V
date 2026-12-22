# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91559 | 0.92105 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91383 | 0.92105 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93221 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02883 | -0.02632 |
| 3 | – | 4 | paired | -0.03599 | -0.03509 |
| 6 | backward_elimination | 5 | paired | +0.02904 | +0.02632 |
| 6 | best_party | 5 | paired | +0.00979 | +0.00877 |
| 6 | cost_aware | 5 | paired | +0.00979 | +0.00877 |
| 6 | diversity_selection | 5 | paired | +0.02904 | +0.02632 |
| 6 | dynamic_selection | 5 | paired | +0.01947 | +0.01754 |
| 6 | equal_weights | 5 | paired | +0.00979 | +0.00877 |
| 6 | exhaustive_selection | 5 | paired | +0.02904 | +0.02632 |
| 6 | forward_selection | 5 | paired | +0.02904 | +0.02632 |
| 6 | learned_weights | 5 | paired | +0.00979 | +0.00877 |
| 6 | stacking | 5 | paired | +0.01947 | +0.01754 |
| 6 | threshold | 5 | paired | +0.00979 | +0.00877 |
| 6 | top_k | 5 | paired | +0.02904 | +0.02632 |
| 7 | – | 5 | paired | +0.00979 | +0.00877 |
| 8 | backward_elimination | 4 | paired | -0.00935 | -0.00877 |
| 8 | best_party | 4 | paired | -0.03774 | -0.03509 |
| 8 | cost_aware | 4 | paired | -0.00935 | -0.00877 |
| 8 | diversity_selection | 4 | paired | -0.00935 | -0.00877 |
| 8 | dynamic_selection | 4 | paired | -0.01937 | -0.01754 |
| 8 | equal_weights | 4 | paired | -0.01860 | -0.01754 |
| 8 | exhaustive_selection | 4 | paired | -0.00935 | -0.00877 |
| 8 | forward_selection | 4 | paired | -0.00935 | -0.00877 |
| 8 | learned_weights | 4 | paired | -0.00935 | -0.00877 |
| 8 | stacking | 4 | paired | -0.01860 | -0.01754 |
| 8 | threshold | 4 | paired | -0.01860 | -0.01754 |
| 8 | top_k | 4 | paired | -0.00935 | -0.00877 |
| 9 | backward_elimination | 1 | paired | -0.02883 | -0.02632 |
| 9 | best_party | 1 | paired | -0.02883 | -0.02632 |
| 9 | cost_aware | 1 | paired | -0.02883 | -0.02632 |
| 9 | diversity_selection | 1 | paired | -0.02883 | -0.02632 |
| 9 | dynamic_selection | 1 | paired | -0.01904 | -0.01754 |
| 9 | equal_weights | 1 | paired | -0.01947 | -0.01754 |
| 9 | exhaustive_selection | 1 | paired | -0.02883 | -0.02632 |
| 9 | forward_selection | 1 | paired | -0.02883 | -0.02632 |
| 9 | learned_weights | 1 | paired | -0.02883 | -0.02632 |
| 9 | stacking | 1 | paired | -0.00909 | -0.00877 |
| 9 | threshold | 1 | paired | -0.01947 | -0.01754 |
| 9 | top_k | 1 | paired | -0.02883 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01893 | -0.01754 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00946 | -0.00877 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00942 | -0.00877 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01834 | -0.01754 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00942 | -0.00877 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00274 | -0.00292 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00304 | -0.00292 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00631 | -0.00585 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00946 | -0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0060 | 0.0011 | – | – | – |
| 2 | – | – | 0.0015 | 0.0017 | – | – | – |
| 3 | – | – | 0.0015 | 0.0018 | – | – | – |
| 4 | – | – | 0.0057 | 0.0010 | – | – | – |
| 5 | – | – | 0.0069 | 0.0012 | – | – | – |
| 6 | – | – | 0.0219 | – | backward_elimination 0.0040, best_party 0.0019, cost_aware 0.0017, diversity_selection 0.0032, dynamic_selection 0.0050, equal_weights 0.0045, exhaustive_selection 0.0032, forward_selection 0.0033, learned_weights 0.0045, stacking 0.0045, threshold 0.0051, top_k 0.0034 | – | – |
| 7 | – | – | 0.0015 | 0.0018 | – | – | – |
| 8 | – | – | 0.0224 | – | backward_elimination 0.0034, best_party 0.0018, cost_aware 0.0031, diversity_selection 0.0030, dynamic_selection 0.0048, equal_weights 0.0045, exhaustive_selection 0.0032, forward_selection 0.0033, learned_weights 0.0046, stacking 0.0048, threshold 0.0048, top_k 0.0031 | – | – |
| 9 | – | – | 0.0218 | – | backward_elimination 0.0031, best_party 0.0016, cost_aware 0.0016, diversity_selection 0.0032, dynamic_selection 0.0046, equal_weights 0.0044, exhaustive_selection 0.0030, forward_selection 0.0030, learned_weights 0.0048, stacking 0.0045, threshold 0.0047, top_k 0.0018 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
