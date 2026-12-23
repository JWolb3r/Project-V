# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 3 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 3 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 3 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 3 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78945 | 0.98587 |
| 3 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81001 | 0.98675 |
| 3 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 3 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 3 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84606 | 0.98838 |
| 3 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85219 | 0.98862 |
| 3 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81001 | 0.98675 |
| 3 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85161 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 5 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 5 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 5 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 5 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 5 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.79405 | 0.98556 |
| 5 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81585 | 0.98662 |
| 5 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 5 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 5 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83496 | 0.98744 |
| 5 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84543 | 0.98794 |
| 5 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81585 | 0.98662 |
| 5 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 6 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 7 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81834 | 0.98650 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83763 | 0.98756 |
| 9 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81211 | 0.98662 |
| 9 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81211 | 0.98662 |
| 9 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83899 | 0.98794 |
| 9 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85115 | 0.98856 |
| 9 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81211 | 0.98662 |
| 9 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83887 | 0.98781 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.01592 | +0.00081 |
| 3 | backward_elimination | 4 | paired | +0.01592 | +0.00081 |
| 3 | best_party | 4 | paired | +0.01592 | +0.00081 |
| 3 | cost_aware | 4 | paired | +0.01592 | +0.00081 |
| 3 | diversity_selection | 4 | paired | +0.01592 | +0.00081 |
| 3 | dynamic_selection | 4 | paired | -0.04625 | -0.00188 |
| 3 | equal_weights | 4 | paired | -0.02569 | -0.00100 |
| 3 | exhaustive_selection | 4 | paired | +0.01592 | +0.00081 |
| 3 | forward_selection | 4 | paired | +0.01592 | +0.00081 |
| 3 | learned_weights | 4 | paired | +0.01037 | +0.00062 |
| 3 | stacking | 4 | paired | +0.01650 | +0.00087 |
| 3 | threshold | 4 | paired | -0.02569 | -0.00100 |
| 3 | top_k | 4 | paired | +0.01592 | +0.00081 |
| 5 | backward_elimination | 2 | paired | +0.00550 | +0.00056 |
| 5 | best_party | 2 | paired | +0.00550 | +0.00056 |
| 5 | cost_aware | 2 | paired | +0.00550 | +0.00056 |
| 5 | diversity_selection | 2 | paired | +0.00550 | +0.00056 |
| 5 | dynamic_selection | 2 | paired | -0.03808 | -0.00144 |
| 5 | equal_weights | 2 | paired | -0.01628 | -0.00038 |
| 5 | exhaustive_selection | 2 | paired | +0.00550 | +0.00056 |
| 5 | forward_selection | 2 | paired | +0.00550 | +0.00056 |
| 5 | learned_weights | 2 | paired | +0.00283 | +0.00044 |
| 5 | stacking | 2 | paired | +0.01330 | +0.00094 |
| 5 | threshold | 2 | paired | -0.01628 | -0.00038 |
| 5 | top_k | 2 | paired | +0.00550 | +0.00056 |
| 7 | – | 6 | paired | -0.01448 | -0.00087 |
| 8 | – | 2 | paired | +0.00550 | +0.00056 |
| 9 | backward_elimination | 6 | paired | +0.00605 | +0.00044 |
| 9 | best_party | 6 | paired | +0.00605 | +0.00044 |
| 9 | cost_aware | 6 | paired | +0.00605 | +0.00044 |
| 9 | diversity_selection | 6 | paired | +0.00605 | +0.00044 |
| 9 | dynamic_selection | 6 | paired | -0.02071 | -0.00075 |
| 9 | equal_weights | 6 | paired | -0.02071 | -0.00075 |
| 9 | exhaustive_selection | 6 | paired | +0.00605 | +0.00044 |
| 9 | forward_selection | 6 | paired | +0.00605 | +0.00044 |
| 9 | learned_weights | 6 | paired | +0.00617 | +0.00056 |
| 9 | stacking | 6 | paired | +0.01833 | +0.00119 |
| 9 | threshold | 6 | paired | -0.02071 | -0.00075 |
| 9 | top_k | 6 | paired | +0.00605 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01604 | +0.00100 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02089 | -0.00071 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00646 | +0.00054 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02089 | -0.00071 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03501 | -0.00135 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00231 | +0.00017 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4708 | 6.5229 | – | 5341184 | – |
| 2 | – | – | 0.9399 | 12.4684 | – | – | – |
| 3 | – | – | 2.3314 | – | backward_elimination 8.5027, best_party 6.6478, cost_aware 6.6948, diversity_selection 6.1088, dynamic_selection 13.8269, equal_weights 14.7124, exhaustive_selection 7.3585, forward_selection 7.1702, learned_weights 16.6635, stacking 14.0383, threshold 13.6161, top_k 6.5707 | 23572480 | – |
| 4 | – | – | 1.0796 | 10.4662 | – | – | – |
| 5 | – | – | 2.6548 | – | backward_elimination 7.2116, best_party 7.1282, cost_aware 9.3883, diversity_selection 9.0560, dynamic_selection 14.6289, equal_weights 15.7303, exhaustive_selection 8.9864, forward_selection 7.9046, learned_weights 14.8959, stacking 16.7571, threshold 14.3506, top_k 7.3530 | 24260608 | – |
| 6 | – | – | 1.3325 | 13.5269 | – | – | – |
| 7 | – | – | 0.4515 | 6.0973 | – | 4124672 | – |
| 8 | – | – | 0.3638 | 6.2790 | – | 5156864 | – |
| 9 | – | – | 2.5134 | – | backward_elimination 6.8980, best_party 7.1239, cost_aware 6.6926, diversity_selection 7.9097, dynamic_selection 14.9349, equal_weights 16.5813, exhaustive_selection 8.9952, forward_selection 7.6287, learned_weights 12.1882, stacking 15.3126, threshold 12.3053, top_k 6.2353 | 23293952 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
