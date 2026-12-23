# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 2 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 3 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.08324 | 0.07468 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.16576 | 0.18713 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.13096 | 0.12861 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.13769 | 0.12355 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26513 | 0.61289 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 4 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.14025 | 0.12363 |
| 5 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.08324 | 0.07468 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12597 | 0.13754 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.07767 | 0.08601 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26662 | 0.60708 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.12335 | 0.11344 |
| 7 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.09253 | 0.11898 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.11869 | 0.11443 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.06101 | 0.05639 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32844 | 0.59847 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.15530 | 0.11565 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.01194 | +0.03484 |
| 2 | – | 8 | paired | +0.02620 | +0.02601 |
| 3 | – | 5 | paired | -0.04156 | -0.01215 |
| 4 | backward_elimination | 7 | paired | +0.01194 | +0.03484 |
| 4 | best_party | 7 | paired | +0.01194 | +0.03484 |
| 4 | cost_aware | 7 | paired | +0.01194 | +0.03484 |
| 4 | diversity_selection | 7 | paired | +0.01194 | +0.03484 |
| 4 | dynamic_selection | 7 | paired | +0.03745 | +0.09834 |
| 4 | equal_weights | 7 | paired | +0.00265 | +0.03982 |
| 4 | exhaustive_selection | 7 | paired | +0.01194 | +0.03484 |
| 4 | forward_selection | 7 | paired | +0.01194 | +0.03484 |
| 4 | learned_weights | 7 | paired | +0.00937 | +0.03476 |
| 4 | stacking | 7 | paired | +0.13681 | +0.52410 |
| 4 | threshold | 7 | paired | +0.01194 | +0.03484 |
| 4 | top_k | 7 | paired | +0.01194 | +0.03484 |
| 6 | backward_elimination | 5 | paired | -0.00146 | +0.02661 |
| 6 | best_party | 5 | paired | -0.04156 | -0.01215 |
| 6 | cost_aware | 5 | paired | -0.00146 | +0.02661 |
| 6 | diversity_selection | 5 | paired | -0.00146 | +0.02661 |
| 6 | dynamic_selection | 5 | paired | +0.00117 | +0.05070 |
| 6 | equal_weights | 5 | paired | -0.00146 | +0.02661 |
| 6 | exhaustive_selection | 5 | paired | -0.00146 | +0.02661 |
| 6 | forward_selection | 5 | paired | -0.00146 | +0.02661 |
| 6 | learned_weights | 5 | paired | -0.04713 | -0.00082 |
| 6 | stacking | 5 | paired | +0.14182 | +0.52024 |
| 6 | threshold | 5 | paired | -0.00146 | +0.02661 |
| 6 | top_k | 5 | paired | -0.00146 | +0.02661 |
| 9 | backward_elimination | 8 | paired | +0.02620 | +0.02601 |
| 9 | best_party | 8 | paired | +0.02620 | +0.02601 |
| 9 | cost_aware | 8 | paired | +0.02620 | +0.02601 |
| 9 | diversity_selection | 8 | paired | +0.02620 | +0.02601 |
| 9 | dynamic_selection | 8 | paired | -0.03657 | +0.02934 |
| 9 | equal_weights | 8 | paired | -0.01041 | +0.02478 |
| 9 | exhaustive_selection | 8 | paired | +0.02620 | +0.02601 |
| 9 | forward_selection | 8 | paired | +0.02620 | +0.02601 |
| 9 | learned_weights | 8 | paired | -0.06808 | -0.03325 |
| 9 | stacking | 8 | paired | +0.19934 | +0.50883 |
| 9 | threshold | 8 | paired | +0.02620 | +0.02601 |
| 9 | top_k | 8 | paired | +0.02620 | +0.02601 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.15932 | +0.51772 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00068 | +0.05946 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00307 | +0.03040 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00114 | +0.01623 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00114 | +0.01623 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03528 | +0.00023 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1699 | 0.9138 | – | 13156352 | – |
| 2 | – | – | 0.2379 | 1.2760 | – | 14475264 | – |
| 3 | – | – | 0.2157 | 1.2553 | – | 19214336 | – |
| 4 | – | – | 1.7449 | – | backward_elimination 0.8375, best_party 0.9971, cost_aware 0.7944, diversity_selection 0.7977, dynamic_selection 1.4913, equal_weights 1.2903, exhaustive_selection 0.5882, forward_selection 0.7014, learned_weights 1.6672, stacking 1.3892, threshold 0.6310, top_k 0.7090 | 26021888 | – |
| 5 | – | – | 3.0602 | 1.5722 | – | – | – |
| 6 | – | – | 2.3009 | – | backward_elimination 1.3574, best_party 0.7319, cost_aware 1.2686, diversity_selection 1.2553, dynamic_selection 3.1602, equal_weights 2.3637, exhaustive_selection 2.3117, forward_selection 2.4450, learned_weights 5.7402, stacking 3.3881, threshold 2.5259, top_k 3.7759 | 25436160 | – |
| 7 | – | – | 2.6948 | 1.6065 | – | – | – |
| 8 | – | – | 3.1106 | 1.7522 | – | – | – |
| 9 | – | – | 2.1070 | – | backward_elimination 1.5716, best_party 1.6884, cost_aware 1.3636, diversity_selection 1.5928, dynamic_selection 3.4836, equal_weights 2.4285, exhaustive_selection 1.1342, forward_selection 1.3516, learned_weights 2.9982, stacking 2.9666, threshold 1.3274, top_k 1.2929 | 20369408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
