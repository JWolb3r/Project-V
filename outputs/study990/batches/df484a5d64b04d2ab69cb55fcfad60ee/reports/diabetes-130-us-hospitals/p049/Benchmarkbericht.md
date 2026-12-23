# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34795 | 0.36602 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.14042 | 0.15700 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29698 | 0.30161 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23468 | 0.54326 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36574 | 0.43223 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18592 | 0.18541 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32382 | 0.38662 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23895 | 0.53905 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.22961 | 0.23183 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19676 | 0.20390 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.22961 | 0.23183 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.22961 | 0.23183 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28366 | 0.28627 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.10700 | 0.13582 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.22961 | 0.23183 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.22961 | 0.23183 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.10780 | 0.13577 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24039 | 0.54121 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19676 | 0.20390 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.22961 | 0.23183 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32633 | 0.39107 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19676 | 0.20390 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31540 | 0.33404 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.10275 | +0.11594 |
| 1 | best_party | 9 | paired | +0.10275 | +0.11594 |
| 1 | cost_aware | 9 | paired | +0.10275 | +0.11594 |
| 1 | diversity_selection | 9 | paired | +0.10275 | +0.11594 |
| 1 | dynamic_selection | 9 | paired | +0.13531 | +0.14792 |
| 1 | equal_weights | 9 | paired | -0.07222 | -0.06110 |
| 1 | exhaustive_selection | 9 | paired | +0.10275 | +0.11594 |
| 1 | forward_selection | 9 | paired | +0.10275 | +0.11594 |
| 1 | learned_weights | 9 | paired | +0.08433 | +0.08351 |
| 1 | stacking | 9 | paired | +0.02203 | +0.32516 |
| 1 | threshold | 9 | paired | +0.10275 | +0.11594 |
| 1 | top_k | 9 | paired | +0.10275 | +0.11594 |
| 3 | backward_elimination | 2 | paired | +0.08213 | +0.14817 |
| 3 | best_party | 2 | paired | +0.08213 | +0.14817 |
| 3 | cost_aware | 2 | paired | +0.08213 | +0.14817 |
| 3 | diversity_selection | 2 | paired | +0.08213 | +0.14817 |
| 3 | dynamic_selection | 2 | paired | +0.12154 | +0.18932 |
| 3 | equal_weights | 2 | paired | -0.05828 | -0.05750 |
| 3 | exhaustive_selection | 2 | paired | +0.08213 | +0.14817 |
| 3 | forward_selection | 2 | paired | +0.08213 | +0.14817 |
| 3 | learned_weights | 2 | paired | +0.07963 | +0.14372 |
| 3 | stacking | 2 | paired | -0.00524 | +0.29614 |
| 3 | threshold | 2 | paired | +0.08213 | +0.14817 |
| 3 | top_k | 2 | paired | +0.08213 | +0.14817 |
| 4 | backward_elimination | 5 | paired | +0.02545 | +0.02389 |
| 4 | best_party | 5 | paired | -0.00740 | -0.00404 |
| 4 | cost_aware | 5 | paired | +0.02545 | +0.02389 |
| 4 | diversity_selection | 5 | paired | +0.02545 | +0.02389 |
| 4 | dynamic_selection | 5 | paired | +0.07950 | +0.07833 |
| 4 | equal_weights | 5 | paired | -0.09715 | -0.07212 |
| 4 | exhaustive_selection | 5 | paired | +0.02545 | +0.02389 |
| 4 | forward_selection | 5 | paired | +0.02545 | +0.02389 |
| 4 | learned_weights | 5 | paired | -0.09636 | -0.07217 |
| 4 | stacking | 5 | paired | +0.03623 | +0.33327 |
| 4 | threshold | 5 | paired | -0.00740 | -0.00404 |
| 4 | top_k | 5 | paired | +0.02545 | +0.02389 |
| 6 | – | 2 | paired | +0.08213 | +0.14817 |
| 7 | – | 5 | paired | -0.00740 | -0.00404 |
| 8 | – | 9 | paired | +0.10275 | +0.11594 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07011 | +0.09600 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.05916 | +0.08669 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07011 | +0.09600 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01767 | +0.31819 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07011 | +0.09600 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.05916 | +0.08669 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02253 | +0.05169 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07011 | +0.09600 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07589 | -0.06357 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07011 | +0.09600 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07011 | +0.09600 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.05916 | +0.08669 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.11212 | +0.13852 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6810 | – | backward_elimination 0.5284, best_party 0.6647, cost_aware 0.5973, diversity_selection 0.8098, dynamic_selection 2.2306, equal_weights 2.3370, exhaustive_selection 0.5587, forward_selection 0.5067, learned_weights 2.5315, stacking 1.8327, threshold 0.5406, top_k 0.5976 | 95879168 | – |
| 2 | – | – | 5.6704 | 1.7649 | – | – | – |
| 3 | – | – | 2.0516 | – | backward_elimination 0.7201, best_party 0.6192, cost_aware 0.6267, diversity_selection 0.5807, dynamic_selection 1.9711, equal_weights 2.1503, exhaustive_selection 0.7137, forward_selection 0.4975, learned_weights 1.9278, stacking 2.0786, threshold 0.5290, top_k 0.5629 | 101044224 | – |
| 4 | – | – | 2.0025 | – | backward_elimination 1.1664, best_party 0.5155, cost_aware 1.2527, diversity_selection 1.2224, dynamic_selection 2.2854, equal_weights 1.7195, exhaustive_selection 1.0989, forward_selection 1.8481, learned_weights 2.1622, stacking 1.7067, threshold 0.5557, top_k 1.1501 | 92094464 | – |
| 5 | – | – | 4.9511 | 1.3601 | – | – | – |
| 6 | – | – | 0.0407 | 0.7843 | – | 22224896 | – |
| 7 | – | – | 0.0412 | 0.8304 | – | 28200960 | – |
| 8 | – | – | 0.0440 | 0.6922 | – | 25542656 | – |
| 9 | – | – | 5.2920 | 1.3366 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
