# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.10018 | 0.06162 |
| 2 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 3 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 4 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19594 | 0.28979 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18641 | 0.29688 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18641 | 0.29688 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19594 | 0.28979 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23472 | 0.34978 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.07518 | 0.05584 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19594 | 0.28979 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19594 | 0.28979 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18954 | 0.29619 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33025 | 0.59105 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18641 | 0.29688 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19594 | 0.28979 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.14975 | 0.15031 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.09854 | 0.09647 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13584 | 0.12974 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38512 | 0.66115 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 6 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15834 | 0.09017 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13454 | 0.16913 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.10909 | 0.10517 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.09903 | 0.06160 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36372 | 0.61916 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 7 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.13550 | 0.11536 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18641 | 0.29688 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.02892 | -0.02802 |
| 2 | – | 3 | paired | +0.03353 | +0.00334 |
| 5 | backward_elimination | 4 | paired | +0.06763 | +0.20100 |
| 5 | best_party | 4 | paired | +0.05809 | +0.20808 |
| 5 | cost_aware | 4 | paired | +0.05809 | +0.20808 |
| 5 | diversity_selection | 4 | paired | +0.06763 | +0.20100 |
| 5 | dynamic_selection | 4 | paired | +0.10641 | +0.26098 |
| 5 | equal_weights | 4 | paired | -0.05313 | -0.03295 |
| 5 | exhaustive_selection | 4 | paired | +0.06763 | +0.20100 |
| 5 | forward_selection | 4 | paired | +0.06763 | +0.20100 |
| 5 | learned_weights | 4 | paired | +0.06122 | +0.20740 |
| 5 | stacking | 4 | paired | +0.20193 | +0.50226 |
| 5 | threshold | 4 | paired | +0.05809 | +0.20808 |
| 5 | top_k | 4 | paired | +0.06763 | +0.20100 |
| 6 | backward_elimination | 3 | paired | +0.03353 | +0.00334 |
| 6 | best_party | 3 | paired | +0.03353 | +0.00334 |
| 6 | cost_aware | 3 | paired | +0.03353 | +0.00334 |
| 6 | diversity_selection | 3 | paired | +0.03353 | +0.00334 |
| 6 | dynamic_selection | 3 | paired | +0.02495 | +0.06348 |
| 6 | equal_weights | 3 | paired | -0.02626 | +0.00964 |
| 6 | exhaustive_selection | 3 | paired | +0.03353 | +0.00334 |
| 6 | forward_selection | 3 | paired | +0.03353 | +0.00334 |
| 6 | learned_weights | 3 | paired | +0.01104 | +0.04291 |
| 6 | stacking | 3 | paired | +0.26031 | +0.57432 |
| 6 | threshold | 3 | paired | +0.03353 | +0.00334 |
| 6 | top_k | 3 | paired | +0.03353 | +0.00334 |
| 7 | backward_elimination | 8 | paired | +0.00641 | +0.02571 |
| 7 | best_party | 8 | paired | +0.00641 | +0.02571 |
| 7 | cost_aware | 8 | paired | +0.00641 | +0.02571 |
| 7 | diversity_selection | 8 | paired | +0.00641 | +0.02571 |
| 7 | dynamic_selection | 8 | paired | +0.00544 | +0.07948 |
| 7 | equal_weights | 8 | paired | -0.02001 | +0.01552 |
| 7 | exhaustive_selection | 8 | paired | +0.00641 | +0.02571 |
| 7 | forward_selection | 8 | paired | +0.00641 | +0.02571 |
| 7 | learned_weights | 8 | paired | -0.03007 | -0.02805 |
| 7 | stacking | 8 | paired | +0.23462 | +0.52951 |
| 7 | threshold | 8 | paired | +0.00641 | +0.02571 |
| 7 | top_k | 8 | paired | +0.00641 | +0.02571 |
| 9 | – | 4 | paired | +0.05809 | +0.20808 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03586 | +0.07668 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.23229 | +0.53536 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03268 | +0.07905 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03586 | +0.07668 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02090 | +0.06113 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03586 | +0.07668 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03313 | -0.00260 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03268 | +0.07905 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04560 | +0.13465 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01407 | +0.07409 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03586 | +0.07668 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03586 | +0.07668 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03268 | +0.07905 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3244 | 1.7363 | – | 11206656 | – |
| 2 | – | – | 0.2078 | 0.9363 | – | 18538496 | – |
| 3 | – | – | 2.4885 | 1.6154 | – | – | – |
| 4 | – | – | 2.4789 | 1.2237 | – | – | – |
| 5 | – | – | 7.6652 | – | backward_elimination 1.8580, best_party 1.0471, cost_aware 1.3629, diversity_selection 2.8523, dynamic_selection 2.2896, equal_weights 2.8659, exhaustive_selection 1.7085, forward_selection 1.4340, learned_weights 2.6566, stacking 3.0370, threshold 1.1679, top_k 1.7498 | 25559040 | – |
| 6 | – | – | 2.6918 | – | backward_elimination 1.1149, best_party 0.8356, cost_aware 1.3296, diversity_selection 0.8722, dynamic_selection 2.6569, equal_weights 2.8468, exhaustive_selection 0.6251, forward_selection 0.9082, learned_weights 2.6944, stacking 2.6294, threshold 0.8698, top_k 0.8083 | 24653824 | – |
| 7 | – | – | 6.3628 | – | backward_elimination 0.9543, best_party 1.1921, cost_aware 0.9192, diversity_selection 1.1120, dynamic_selection 3.6353, equal_weights 2.9808, exhaustive_selection 1.0111, forward_selection 1.0738, learned_weights 3.2785, stacking 2.4608, threshold 1.1790, top_k 0.7915 | 21061632 | – |
| 8 | – | – | 5.5082 | 3.1585 | – | – | – |
| 9 | – | – | 0.3821 | 1.5140 | – | 18882560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
