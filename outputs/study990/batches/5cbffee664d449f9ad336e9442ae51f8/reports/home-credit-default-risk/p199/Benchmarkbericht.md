# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 2 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 2 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 2 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 2 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47935 | 0.91921 |
| 2 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 2 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 2 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48015 | 0.91919 |
| 2 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47935 | 0.91921 |
| 2 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 3 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 3 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 3 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 3 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 3 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47894 | 0.91917 |
| 3 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 3 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 3 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47912 | 0.91909 |
| 3 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47894 | 0.91917 |
| 3 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 4 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 4 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 4 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 4 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 4 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47896 | 0.91924 |
| 4 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47895 | 0.91919 |
| 4 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 4 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 4 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47893 | 0.91914 |
| 4 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47895 | 0.91919 |
| 4 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 5 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50410 | 0.91332 |
| 6 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50857 | 0.91251 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50547 | 0.91309 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.01030 | -0.00070 |
| 2 | best_party | 1 | paired | +0.01030 | -0.00070 |
| 2 | cost_aware | 1 | paired | +0.01030 | -0.00070 |
| 2 | diversity_selection | 1 | paired | +0.01030 | -0.00070 |
| 2 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 2 | equal_weights | 1 | paired | -0.01892 | +0.00600 |
| 2 | exhaustive_selection | 1 | paired | +0.01030 | -0.00070 |
| 2 | forward_selection | 1 | paired | +0.01030 | -0.00070 |
| 2 | learned_weights | 1 | paired | -0.01812 | +0.00598 |
| 2 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 2 | threshold | 1 | paired | -0.01892 | +0.00600 |
| 2 | top_k | 1 | paired | +0.01030 | -0.00070 |
| 3 | backward_elimination | 9 | paired | +0.00467 | -0.00013 |
| 3 | best_party | 9 | paired | +0.00467 | -0.00013 |
| 3 | cost_aware | 9 | paired | +0.00467 | -0.00013 |
| 3 | diversity_selection | 9 | paired | +0.00467 | -0.00013 |
| 3 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 3 | equal_weights | 9 | paired | -0.02048 | +0.00572 |
| 3 | exhaustive_selection | 9 | paired | +0.00467 | -0.00013 |
| 3 | forward_selection | 9 | paired | +0.00467 | -0.00013 |
| 3 | learned_weights | 9 | paired | -0.02030 | +0.00564 |
| 3 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 3 | threshold | 9 | paired | -0.02048 | +0.00572 |
| 3 | top_k | 9 | paired | +0.00467 | -0.00013 |
| 4 | backward_elimination | 7 | paired | +0.00457 | -0.00024 |
| 4 | best_party | 7 | paired | +0.00457 | -0.00024 |
| 4 | cost_aware | 7 | paired | +0.00457 | -0.00024 |
| 4 | diversity_selection | 7 | paired | +0.00457 | -0.00024 |
| 4 | dynamic_selection | 7 | paired | -0.02194 | +0.00590 |
| 4 | equal_weights | 7 | paired | -0.02195 | +0.00585 |
| 4 | exhaustive_selection | 7 | paired | +0.00457 | -0.00024 |
| 4 | forward_selection | 7 | paired | +0.00457 | -0.00024 |
| 4 | learned_weights | 7 | paired | -0.02197 | +0.00580 |
| 4 | stacking | 7 | paired | -0.02193 | +0.00593 |
| 4 | threshold | 7 | paired | -0.02195 | +0.00585 |
| 4 | top_k | 7 | paired | +0.00457 | -0.00024 |
| 5 | – | 9 | paired | +0.00467 | -0.00013 |
| 6 | – | 1 | paired | +0.01030 | -0.00070 |
| 8 | – | 7 | paired | +0.00457 | -0.00024 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02045 | +0.00586 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02045 | +0.00586 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02013 | +0.00581 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00651 | -0.00036 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.2990 | 242.7414 | – | – | – |
| 2 | – | – | 4.9379 | – | backward_elimination 100.8056, best_party 106.3932, cost_aware 94.4340, diversity_selection 102.6881, dynamic_selection 314.9911, equal_weights 309.9239, exhaustive_selection 108.7808, forward_selection 103.6785, learned_weights 317.0137, stacking 330.0793, threshold 309.7636, top_k 102.0391 | 35749888 | – |
| 3 | – | – | 5.3231 | – | backward_elimination 103.7639, best_party 102.0109, cost_aware 109.4425, diversity_selection 107.4569, dynamic_selection 328.9343, equal_weights 310.6102, exhaustive_selection 112.2347, forward_selection 116.2327, learned_weights 326.6293, stacking 323.0032, threshold 321.6518, top_k 113.5949 | 28884992 | – |
| 4 | – | – | 5.1227 | – | backward_elimination 107.8421, best_party 106.5036, cost_aware 108.4827, diversity_selection 106.8560, dynamic_selection 321.4697, equal_weights 320.4715, exhaustive_selection 100.1909, forward_selection 101.5583, learned_weights 298.3808, stacking 304.8826, threshold 313.3582, top_k 108.7163 | 36888576 | – |
| 5 | – | – | 0.8160 | 112.7012 | – | 9056256 | – |
| 6 | – | – | 0.7407 | 108.6495 | – | 7372800 | – |
| 7 | – | – | 5.6685 | 262.9281 | – | – | – |
| 8 | – | – | 0.7933 | 113.1952 | – | 8552448 | – |
| 9 | – | – | 4.6143 | 259.6727 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
