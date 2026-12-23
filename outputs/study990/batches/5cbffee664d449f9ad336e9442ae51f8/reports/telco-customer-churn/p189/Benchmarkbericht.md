# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |
| 2 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 3 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69364 | 0.77431 |
| 4 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69364 | 0.77431 |
| 4 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69364 | 0.77431 |
| 4 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69364 | 0.77431 |
| 4 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67989 | 0.78282 |
| 4 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65484 | 0.77928 |
| 4 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67989 | 0.78282 |
| 4 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69364 | 0.77431 |
| 4 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69364 | 0.77431 |
| 4 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70486 | 0.78495 |
| 4 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67989 | 0.78282 |
| 4 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67989 | 0.78282 |
| 4 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69364 | 0.77431 |
| 5 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 5 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 5 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 5 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 5 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67116 | 0.78637 |
| 5 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70150 | 0.79134 |
| 5 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 5 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 5 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71381 | 0.79063 |
| 5 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70221 | 0.79347 |
| 5 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70150 | 0.79134 |
| 5 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 6 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70605 | 0.78495 |
| 9 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |
| 9 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |
| 9 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |
| 9 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |
| 9 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65436 | 0.78282 |
| 9 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68189 | 0.78495 |
| 9 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |
| 9 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |
| 9 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69261 | 0.77786 |
| 9 | telco-customer-churn | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68003 | 0.78708 |
| 9 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68189 | 0.78495 |
| 9 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69537 | 0.77360 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00658 | -0.00213 |
| 3 | – | 2 | paired | -0.00215 | +0.00994 |
| 4 | backward_elimination | 2 | paired | -0.00215 | +0.00994 |
| 4 | best_party | 2 | paired | -0.00215 | +0.00994 |
| 4 | cost_aware | 2 | paired | -0.00215 | +0.00994 |
| 4 | diversity_selection | 2 | paired | -0.01590 | +0.01845 |
| 4 | dynamic_selection | 2 | paired | -0.04095 | +0.01490 |
| 4 | equal_weights | 2 | paired | -0.01590 | +0.01845 |
| 4 | exhaustive_selection | 2 | paired | -0.00215 | +0.00994 |
| 4 | forward_selection | 2 | paired | -0.00215 | +0.00994 |
| 4 | learned_weights | 2 | paired | +0.00907 | +0.02058 |
| 4 | stacking | 2 | paired | -0.01590 | +0.01845 |
| 4 | threshold | 2 | paired | -0.01590 | +0.01845 |
| 4 | top_k | 2 | paired | -0.00215 | +0.00994 |
| 5 | backward_elimination | 7 | paired | -0.00239 | +0.00639 |
| 5 | best_party | 7 | paired | -0.00239 | +0.00639 |
| 5 | cost_aware | 7 | paired | -0.00239 | +0.00639 |
| 5 | diversity_selection | 7 | paired | -0.00239 | +0.00639 |
| 5 | dynamic_selection | 7 | paired | -0.03728 | +0.00781 |
| 5 | equal_weights | 7 | paired | -0.00695 | +0.01278 |
| 5 | exhaustive_selection | 7 | paired | -0.00239 | +0.00639 |
| 5 | forward_selection | 7 | paired | -0.00239 | +0.00639 |
| 5 | learned_weights | 7 | paired | +0.00537 | +0.01207 |
| 5 | stacking | 7 | paired | -0.00623 | +0.01490 |
| 5 | threshold | 7 | paired | -0.00695 | +0.01278 |
| 5 | top_k | 7 | paired | -0.00239 | +0.00639 |
| 8 | – | 7 | paired | -0.00239 | +0.00639 |
| 9 | backward_elimination | 6 | paired | -0.00658 | -0.00213 |
| 9 | best_party | 6 | paired | -0.00658 | -0.00213 |
| 9 | cost_aware | 6 | paired | -0.00658 | -0.00213 |
| 9 | diversity_selection | 6 | paired | -0.00658 | -0.00213 |
| 9 | dynamic_selection | 6 | paired | -0.04760 | +0.00710 |
| 9 | equal_weights | 6 | paired | -0.02006 | +0.00923 |
| 9 | exhaustive_selection | 6 | paired | -0.00658 | -0.00213 |
| 9 | forward_selection | 6 | paired | -0.00658 | -0.00213 |
| 9 | learned_weights | 6 | paired | -0.00934 | +0.00213 |
| 9 | stacking | 6 | paired | -0.02193 | +0.01136 |
| 9 | threshold | 6 | paired | -0.02006 | +0.00923 |
| 9 | top_k | 6 | paired | -0.00658 | -0.00213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04194 | +0.00994 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00371 | +0.00473 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00829 | +0.00757 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00371 | +0.00473 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00371 | +0.00473 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01430 | +0.01348 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00371 | +0.00473 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00170 | +0.01159 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01430 | +0.01348 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00371 | +0.00473 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01469 | +0.01490 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00371 | +0.00473 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00371 | +0.00473 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0368 | 0.0775 | – | 20480 | – |
| 2 | – | – | 0.1136 | 0.0963 | – | – | – |
| 3 | – | – | 0.0257 | 0.0846 | – | 184320 | – |
| 4 | – | – | 0.1411 | – | backward_elimination 0.2545, best_party 0.0495, cost_aware 0.0523, diversity_selection 0.1106, dynamic_selection 0.1216, equal_weights 0.0969, exhaustive_selection 0.0518, forward_selection 0.0532, learned_weights 0.1216, stacking 0.1614, threshold 0.1585, top_k 0.1021 | 6799360 | – |
| 5 | – | – | 0.0928 | – | backward_elimination 0.0753, best_party 0.0698, cost_aware 0.0733, diversity_selection 0.0771, dynamic_selection 0.1407, equal_weights 0.1394, exhaustive_selection 0.0729, forward_selection 0.0738, learned_weights 0.1443, stacking 0.1393, threshold 0.1382, top_k 0.0702 | 4833280 | – |
| 6 | – | – | 0.1062 | 0.0830 | – | – | – |
| 7 | – | – | 0.0933 | 0.1126 | – | – | – |
| 8 | – | – | 0.0215 | 0.0673 | – | 20480 | – |
| 9 | – | – | 0.1178 | – | backward_elimination 0.0766, best_party 0.0688, cost_aware 0.0683, diversity_selection 0.0509, dynamic_selection 0.1000, equal_weights 0.0946, exhaustive_selection 0.0476, forward_selection 0.0469, learned_weights 0.0958, stacking 0.0942, threshold 0.0953, top_k 0.0491 | 6475776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
