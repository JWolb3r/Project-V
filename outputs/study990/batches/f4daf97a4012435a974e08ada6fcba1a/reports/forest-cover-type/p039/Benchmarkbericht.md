# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16576 | 0.18713 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.13096 | 0.12861 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.13769 | 0.12355 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26513 | 0.61289 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.08324 | 0.07468 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12597 | 0.13754 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.07767 | 0.08601 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26662 | 0.60708 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.12335 | 0.11344 |
| 3 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.08324 | 0.07468 |
| 4 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.09253 | 0.11898 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.11869 | 0.11443 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.06101 | 0.05639 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32844 | 0.59847 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 5 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 6 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 7 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15530 | 0.11565 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14025 | 0.12363 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.01194 | +0.03484 |
| 1 | best_party | 6 | paired | +0.01194 | +0.03484 |
| 1 | cost_aware | 6 | paired | +0.01194 | +0.03484 |
| 1 | diversity_selection | 6 | paired | +0.01194 | +0.03484 |
| 1 | dynamic_selection | 6 | paired | +0.03745 | +0.09834 |
| 1 | equal_weights | 6 | paired | +0.00265 | +0.03982 |
| 1 | exhaustive_selection | 6 | paired | +0.01194 | +0.03484 |
| 1 | forward_selection | 6 | paired | +0.01194 | +0.03484 |
| 1 | learned_weights | 6 | paired | +0.00937 | +0.03476 |
| 1 | stacking | 6 | paired | +0.13681 | +0.52410 |
| 1 | threshold | 6 | paired | +0.01194 | +0.03484 |
| 1 | top_k | 6 | paired | +0.01194 | +0.03484 |
| 2 | backward_elimination | 4 | paired | -0.00146 | +0.02661 |
| 2 | best_party | 4 | paired | -0.04156 | -0.01215 |
| 2 | cost_aware | 4 | paired | -0.00146 | +0.02661 |
| 2 | diversity_selection | 4 | paired | -0.00146 | +0.02661 |
| 2 | dynamic_selection | 4 | paired | +0.00117 | +0.05070 |
| 2 | equal_weights | 4 | paired | -0.00146 | +0.02661 |
| 2 | exhaustive_selection | 4 | paired | -0.00146 | +0.02661 |
| 2 | forward_selection | 4 | paired | -0.00146 | +0.02661 |
| 2 | learned_weights | 4 | paired | -0.04713 | -0.00082 |
| 2 | stacking | 4 | paired | +0.14182 | +0.52024 |
| 2 | threshold | 4 | paired | -0.00146 | +0.02661 |
| 2 | top_k | 4 | paired | -0.00146 | +0.02661 |
| 3 | – | 4 | paired | -0.04156 | -0.01215 |
| 5 | backward_elimination | 8 | paired | +0.02620 | +0.02601 |
| 5 | best_party | 8 | paired | +0.02620 | +0.02601 |
| 5 | cost_aware | 8 | paired | +0.02620 | +0.02601 |
| 5 | diversity_selection | 8 | paired | +0.02620 | +0.02601 |
| 5 | dynamic_selection | 8 | paired | -0.03657 | +0.02934 |
| 5 | equal_weights | 8 | paired | -0.01041 | +0.02478 |
| 5 | exhaustive_selection | 8 | paired | +0.02620 | +0.02601 |
| 5 | forward_selection | 8 | paired | +0.02620 | +0.02601 |
| 5 | learned_weights | 8 | paired | -0.06808 | -0.03325 |
| 5 | stacking | 8 | paired | +0.19934 | +0.50883 |
| 5 | threshold | 8 | paired | +0.02620 | +0.02601 |
| 5 | top_k | 8 | paired | +0.02620 | +0.02601 |
| 7 | – | 8 | paired | +0.02620 | +0.02601 |
| 9 | – | 6 | paired | +0.01194 | +0.03484 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03528 | +0.00023 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00307 | +0.03040 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.15932 | +0.51772 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01223 | +0.02915 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00068 | +0.05946 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00114 | +0.01623 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00114 | +0.01623 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1885 | – | backward_elimination 0.9176, best_party 0.8500, cost_aware 0.9160, diversity_selection 0.7484, dynamic_selection 1.8553, equal_weights 1.5925, exhaustive_selection 0.8306, forward_selection 0.9600, learned_weights 1.6860, stacking 1.5105, threshold 0.7980, top_k 0.7321 | 26587136 | – |
| 2 | – | – | 2.5750 | – | backward_elimination 2.0811, best_party 0.7009, cost_aware 1.4598, diversity_selection 1.2952, dynamic_selection 1.4446, equal_weights 1.4616, exhaustive_selection 1.5641, forward_selection 1.2968, learned_weights 1.2355, stacking 1.9211, threshold 3.0064, top_k 2.6636 | 25063424 | – |
| 3 | – | – | 0.1972 | 1.1783 | – | 19345408 | – |
| 4 | – | – | 3.2311 | 1.6460 | – | – | – |
| 5 | – | – | 2.3019 | – | backward_elimination 1.7226, best_party 1.3654, cost_aware 1.3310, diversity_selection 2.3130, dynamic_selection 3.1424, equal_weights 2.8326, exhaustive_selection 1.6844, forward_selection 1.4032, learned_weights 3.1069, stacking 3.1348, threshold 2.0948, top_k 1.2480 | 21016576 | – |
| 6 | – | – | 2.5990 | 1.3404 | – | – | – |
| 7 | – | – | 0.1814 | 1.2580 | – | 15396864 | – |
| 8 | – | – | 2.8797 | 1.5834 | – | – | – |
| 9 | – | – | 0.1952 | 1.2422 | – | 13463552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
