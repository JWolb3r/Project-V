# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.78945 | 0.98587 |
| 4 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81001 | 0.98675 |
| 4 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 4 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84606 | 0.98838 |
| 4 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85219 | 0.98862 |
| 4 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81001 | 0.98675 |
| 4 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 5 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81211 | 0.98662 |
| 5 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81211 | 0.98662 |
| 5 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 5 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83899 | 0.98794 |
| 5 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85115 | 0.98856 |
| 5 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81211 | 0.98662 |
| 5 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83887 | 0.98781 |
| 6 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85161 | 0.98856 |
| 7 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |
| 7 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |
| 7 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |
| 7 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |
| 7 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79405 | 0.98556 |
| 7 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81585 | 0.98662 |
| 7 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |
| 7 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |
| 7 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83496 | 0.98744 |
| 7 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84543 | 0.98794 |
| 7 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81585 | 0.98662 |
| 7 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |
| 8 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81834 | 0.98650 |
| 9 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83763 | 0.98756 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | backward_elimination | 2 | paired | +0.01592 | +0.00081 |
| 4 | best_party | 2 | paired | +0.01592 | +0.00081 |
| 4 | cost_aware | 2 | paired | +0.01592 | +0.00081 |
| 4 | diversity_selection | 2 | paired | +0.01592 | +0.00081 |
| 4 | dynamic_selection | 2 | paired | -0.04625 | -0.00188 |
| 4 | equal_weights | 2 | paired | -0.02569 | -0.00100 |
| 4 | exhaustive_selection | 2 | paired | +0.01592 | +0.00081 |
| 4 | forward_selection | 2 | paired | +0.01592 | +0.00081 |
| 4 | learned_weights | 2 | paired | +0.01037 | +0.00062 |
| 4 | stacking | 2 | paired | +0.01650 | +0.00087 |
| 4 | threshold | 2 | paired | -0.02569 | -0.00100 |
| 4 | top_k | 2 | paired | +0.01592 | +0.00081 |
| 5 | backward_elimination | 3 | paired | +0.00605 | +0.00044 |
| 5 | best_party | 3 | paired | +0.00605 | +0.00044 |
| 5 | cost_aware | 3 | paired | +0.00605 | +0.00044 |
| 5 | diversity_selection | 3 | paired | +0.00605 | +0.00044 |
| 5 | dynamic_selection | 3 | paired | -0.02071 | -0.00075 |
| 5 | equal_weights | 3 | paired | -0.02071 | -0.00075 |
| 5 | exhaustive_selection | 3 | paired | +0.00605 | +0.00044 |
| 5 | forward_selection | 3 | paired | +0.00605 | +0.00044 |
| 5 | learned_weights | 3 | paired | +0.00617 | +0.00056 |
| 5 | stacking | 3 | paired | +0.01833 | +0.00119 |
| 5 | threshold | 3 | paired | -0.02071 | -0.00075 |
| 5 | top_k | 3 | paired | +0.00605 | +0.00044 |
| 6 | – | 2 | paired | +0.01592 | +0.00081 |
| 7 | backward_elimination | 1 | paired | +0.00550 | +0.00056 |
| 7 | best_party | 1 | paired | +0.00550 | +0.00056 |
| 7 | cost_aware | 1 | paired | +0.00550 | +0.00056 |
| 7 | diversity_selection | 1 | paired | +0.00550 | +0.00056 |
| 7 | dynamic_selection | 1 | paired | -0.03808 | -0.00144 |
| 7 | equal_weights | 1 | paired | -0.01628 | -0.00038 |
| 7 | exhaustive_selection | 1 | paired | +0.00550 | +0.00056 |
| 7 | forward_selection | 1 | paired | +0.00550 | +0.00056 |
| 7 | learned_weights | 1 | paired | +0.00283 | +0.00044 |
| 7 | stacking | 1 | paired | +0.01330 | +0.00094 |
| 7 | threshold | 1 | paired | -0.01628 | -0.00038 |
| 7 | top_k | 1 | paired | +0.00550 | +0.00056 |
| 8 | – | 3 | paired | -0.01448 | -0.00087 |
| 9 | – | 1 | paired | +0.00550 | +0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00646 | +0.00054 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03501 | -0.00135 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02089 | -0.00071 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00231 | +0.00017 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02089 | -0.00071 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01604 | +0.00100 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00916 | +0.00060 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5685 | 13.6897 | – | – | – |
| 2 | – | – | 1.5609 | 13.5085 | – | – | – |
| 3 | – | – | 1.8108 | 12.5399 | – | – | – |
| 4 | – | – | 3.0815 | – | backward_elimination 9.3234, best_party 7.0597, cost_aware 7.4220, diversity_selection 8.8192, dynamic_selection 15.0559, equal_weights 16.7633, exhaustive_selection 6.9905, forward_selection 8.9927, learned_weights 14.1670, stacking 14.0800, threshold 11.6873, top_k 6.4359 | 23097344 | – |
| 5 | – | – | 2.7639 | – | backward_elimination 8.0420, best_party 8.8611, cost_aware 8.7181, diversity_selection 7.6117, dynamic_selection 17.4767, equal_weights 15.5906, exhaustive_selection 7.7700, forward_selection 8.3381, learned_weights 13.5037, stacking 18.2989, threshold 17.6335, top_k 7.8055 | 23732224 | – |
| 6 | – | – | 0.5834 | 8.2785 | – | 3710976 | – |
| 7 | – | – | 3.1517 | – | backward_elimination 6.9045, best_party 7.3230, cost_aware 7.6952, diversity_selection 6.8532, dynamic_selection 16.3653, equal_weights 14.4829, exhaustive_selection 9.1783, forward_selection 6.7578, learned_weights 14.5146, stacking 17.8585, threshold 15.6210, top_k 7.2111 | 23351296 | – |
| 8 | – | – | 0.4910 | 7.4189 | – | 4845568 | – |
| 9 | – | – | 0.4116 | 6.4531 | – | 4005888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
