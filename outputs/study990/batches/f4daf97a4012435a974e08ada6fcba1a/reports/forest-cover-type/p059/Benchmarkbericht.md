# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16743 | 0.15268 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.21927 | 0.29480 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.07490 | 0.05612 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17180 | 0.16765 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41102 | 0.68135 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 2 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.11892 | 0.07100 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.20201 | 0.21758 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.07174 | 0.05393 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.05647 | 0.03589 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38276 | 0.62663 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.19473 | 0.10858 |
| 4 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15247 | 0.14457 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.11231 | 0.06050 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15247 | 0.14457 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15247 | 0.14457 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17878 | 0.20630 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.06170 | 0.05718 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15247 | 0.14457 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15247 | 0.14457 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.11204 | 0.06038 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39838 | 0.64923 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.11231 | 0.06050 |
| 5 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.13598 | 0.13501 |
| 6 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16991 | 0.16700 |
| 7 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 8 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.11231 | 0.06050 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.04081 | +0.07736 |
| 1 | best_party | 9 | paired | +0.04081 | +0.07736 |
| 1 | cost_aware | 9 | paired | +0.04081 | +0.07736 |
| 1 | diversity_selection | 9 | paired | +0.03833 | +0.06304 |
| 1 | dynamic_selection | 9 | paired | +0.09017 | +0.20516 |
| 1 | equal_weights | 9 | paired | -0.05420 | -0.03353 |
| 1 | exhaustive_selection | 9 | paired | +0.04081 | +0.07736 |
| 1 | forward_selection | 9 | paired | +0.04081 | +0.07736 |
| 1 | learned_weights | 9 | paired | +0.04270 | +0.07800 |
| 1 | stacking | 9 | paired | +0.28192 | +0.59171 |
| 1 | threshold | 9 | paired | +0.04081 | +0.07736 |
| 1 | top_k | 9 | paired | +0.04081 | +0.07736 |
| 2 | – | 7 | paired | +0.06641 | +0.01978 |
| 3 | backward_elimination | 7 | paired | -0.00939 | -0.01780 |
| 3 | best_party | 7 | paired | +0.06641 | +0.01978 |
| 3 | cost_aware | 7 | paired | +0.06641 | +0.01978 |
| 3 | diversity_selection | 7 | paired | +0.06641 | +0.01978 |
| 3 | dynamic_selection | 7 | paired | +0.07369 | +0.12878 |
| 3 | equal_weights | 7 | paired | -0.05658 | -0.03486 |
| 3 | exhaustive_selection | 7 | paired | +0.06641 | +0.01978 |
| 3 | forward_selection | 7 | paired | +0.06641 | +0.01978 |
| 3 | learned_weights | 7 | paired | -0.07184 | -0.05291 |
| 3 | stacking | 7 | paired | +0.25445 | +0.53783 |
| 3 | threshold | 7 | paired | +0.06641 | +0.01978 |
| 3 | top_k | 7 | paired | +0.06641 | +0.01978 |
| 5 | backward_elimination | 4 | paired | +0.02767 | +0.05774 |
| 5 | best_party | 4 | paired | -0.01249 | -0.02633 |
| 5 | cost_aware | 4 | paired | +0.02767 | +0.05774 |
| 5 | diversity_selection | 4 | paired | +0.02767 | +0.05774 |
| 5 | dynamic_selection | 4 | paired | +0.05398 | +0.11947 |
| 5 | equal_weights | 4 | paired | -0.06310 | -0.02965 |
| 5 | exhaustive_selection | 4 | paired | +0.02767 | +0.05774 |
| 5 | forward_selection | 4 | paired | +0.02767 | +0.05774 |
| 5 | learned_weights | 4 | paired | -0.01276 | -0.02645 |
| 5 | stacking | 4 | paired | +0.27357 | +0.56240 |
| 5 | threshold | 4 | paired | -0.01249 | -0.02633 |
| 5 | top_k | 4 | paired | +0.01117 | +0.04817 |
| 6 | – | 9 | paired | +0.04081 | +0.07736 |
| 8 | – | 4 | paired | -0.01249 | -0.02633 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03947 | +0.04844 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.04497 | +0.05163 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05796 | -0.03268 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03158 | +0.02360 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.04414 | +0.04685 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07261 | +0.15114 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03158 | +0.02360 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01970 | +0.03910 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.26998 | +0.56398 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.04497 | +0.05163 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.04497 | +0.05163 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01397 | -0.00045 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03158 | +0.02360 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.7789 | – | backward_elimination 0.7985, best_party 0.7279, cost_aware 1.0695, diversity_selection 1.2980, dynamic_selection 4.1192, equal_weights 3.1891, exhaustive_selection 0.6001, forward_selection 0.9313, learned_weights 3.1589, stacking 2.4324, threshold 0.6417, top_k 0.4654 | 19554304 | – |
| 2 | – | – | 0.2293 | 0.9478 | – | 14925824 | – |
| 3 | – | – | 4.8637 | – | backward_elimination 2.3280, best_party 0.4808, cost_aware 0.5047, diversity_selection 0.5140, dynamic_selection 2.5597, equal_weights 2.2921, exhaustive_selection 0.4960, forward_selection 0.4781, learned_weights 2.4864, stacking 2.5081, threshold 0.5973, top_k 0.5280 | 25628672 | – |
| 4 | – | – | 3.7589 | 2.6397 | – | – | – |
| 5 | – | – | 6.2035 | – | backward_elimination 1.5874, best_party 0.5566, cost_aware 1.3566, diversity_selection 1.1884, dynamic_selection 2.5840, equal_weights 3.1903, exhaustive_selection 2.1769, forward_selection 1.9005, learned_weights 4.5445, stacking 4.6474, threshold 0.8474, top_k 2.1949 | 19656704 | – |
| 6 | – | – | 0.2543 | 1.2814 | – | 13983744 | – |
| 7 | – | – | 4.2650 | 2.2978 | – | – | – |
| 8 | – | – | 0.2112 | 1.3176 | – | 18358272 | – |
| 9 | – | – | 3.5198 | 2.9428 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
