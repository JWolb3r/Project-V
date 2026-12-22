# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95311 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91383 | 0.92105 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.91383 | 0.92105 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95158 | 0.95614 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92382 | 0.92982 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90372 | 0.91228 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94223 | 0.94737 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.00000 | +0.00000 |
| 2 | best_party | 8 | paired | +0.00000 | +0.00000 |
| 2 | cost_aware | 8 | paired | +0.00000 | +0.00000 |
| 2 | diversity_selection | 8 | paired | +0.00000 | +0.00000 |
| 2 | dynamic_selection | 8 | paired | +0.00979 | +0.00877 |
| 2 | equal_weights | 8 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 8 | paired | +0.00000 | +0.00000 |
| 2 | forward_selection | 8 | paired | +0.00000 | +0.00000 |
| 2 | learned_weights | 8 | paired | +0.00000 | +0.00000 |
| 2 | stacking | 8 | paired | +0.01947 | +0.01754 |
| 2 | threshold | 8 | paired | +0.00979 | +0.00877 |
| 2 | top_k | 8 | paired | +0.00000 | +0.00000 |
| 3 | – | 4 | paired | -0.02697 | -0.02632 |
| 5 | backward_elimination | 1 | paired | -0.03942 | -0.03509 |
| 5 | best_party | 1 | paired | -0.04797 | -0.04386 |
| 5 | cost_aware | 1 | paired | -0.04797 | -0.04386 |
| 5 | diversity_selection | 1 | paired | -0.04797 | -0.04386 |
| 5 | dynamic_selection | 1 | paired | -0.02883 | -0.02632 |
| 5 | equal_weights | 1 | paired | -0.02938 | -0.02632 |
| 5 | exhaustive_selection | 1 | paired | -0.04797 | -0.04386 |
| 5 | forward_selection | 1 | paired | -0.04797 | -0.04386 |
| 5 | learned_weights | 1 | paired | -0.03942 | -0.03509 |
| 5 | stacking | 1 | paired | -0.02785 | -0.02632 |
| 5 | threshold | 1 | paired | -0.03942 | -0.03509 |
| 5 | top_k | 1 | paired | -0.04797 | -0.04386 |
| 6 | backward_elimination | 4 | paired | -0.01788 | -0.01754 |
| 6 | best_party | 4 | paired | -0.02697 | -0.02632 |
| 6 | cost_aware | 4 | paired | -0.02697 | -0.02632 |
| 6 | diversity_selection | 4 | paired | -0.01788 | -0.01754 |
| 6 | dynamic_selection | 4 | paired | -0.03774 | -0.03509 |
| 6 | equal_weights | 4 | paired | -0.03774 | -0.03509 |
| 6 | exhaustive_selection | 4 | paired | -0.01788 | -0.01754 |
| 6 | forward_selection | 4 | paired | -0.01788 | -0.01754 |
| 6 | learned_weights | 4 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 4 | paired | -0.02775 | -0.02632 |
| 6 | threshold | 4 | paired | -0.04786 | -0.04386 |
| 6 | top_k | 4 | paired | -0.00935 | -0.00877 |
| 7 | – | 1 | paired | -0.02832 | -0.02632 |
| 9 | – | 8 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02195 | -0.02047 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01910 | -0.01754 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02195 | -0.02047 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01843 | -0.01754 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02237 | -0.02047 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02498 | -0.02339 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02498 | -0.02339 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01314 | -0.01170 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01893 | -0.01754 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01204 | -0.01170 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02583 | -0.02339 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01911 | -0.01754 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02195 | -0.02047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0063 | 0.0012 | – | – | – |
| 2 | – | – | 0.0400 | – | backward_elimination 0.0030, best_party 0.0020, cost_aware 0.0020, diversity_selection 0.0022, dynamic_selection 0.0084, equal_weights 0.0109, exhaustive_selection 0.0022, forward_selection 0.0024, learned_weights 0.0092, stacking 0.0122, threshold 0.0071, top_k 0.0019 | – | – |
| 3 | – | – | 0.0014 | 0.0020 | – | – | – |
| 4 | – | – | 0.0062 | 0.0014 | – | – | – |
| 5 | – | – | 0.0395 | – | backward_elimination 0.0070, best_party 0.0019, cost_aware 0.0020, diversity_selection 0.0023, dynamic_selection 0.0092, equal_weights 0.0103, exhaustive_selection 0.0018, forward_selection 0.0018, learned_weights 0.0081, stacking 0.0087, threshold 0.0048, top_k 0.0019 | – | – |
| 6 | – | – | 0.0387 | – | backward_elimination 0.0068, best_party 0.0019, cost_aware 0.0023, diversity_selection 0.0068, dynamic_selection 0.0081, equal_weights 0.0084, exhaustive_selection 0.0069, forward_selection 0.0069, learned_weights 0.0087, stacking 0.0087, threshold 0.0084, top_k 0.0037 | – | – |
| 7 | – | – | 0.0016 | 0.0020 | – | – | – |
| 8 | – | – | 0.0065 | 0.0012 | – | – | – |
| 9 | – | – | 0.0015 | 0.0018 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
