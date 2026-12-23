# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 4 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 4 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 4 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 4 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 4 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 4 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 4 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91924 |
| 4 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 5 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 5 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 5 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 5 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 5 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 5 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 5 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50951 | 0.91192 |
| 6 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51186 | 0.91259 |
| 7 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 7 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 7 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 7 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 7 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 7 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 7 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47917 | 0.91929 |
| 7 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51907 | 0.91295 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | +0.01965 | -0.00050 |
| 3 | – | 8 | paired | +0.00861 | -0.00141 |
| 4 | backward_elimination | 1 | paired | +0.01359 | -0.00062 |
| 4 | best_party | 1 | paired | +0.01359 | -0.00062 |
| 4 | cost_aware | 1 | paired | +0.01359 | -0.00062 |
| 4 | diversity_selection | 1 | paired | +0.01359 | -0.00062 |
| 4 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 4 | equal_weights | 1 | paired | -0.01930 | +0.00606 |
| 4 | exhaustive_selection | 1 | paired | +0.01359 | -0.00062 |
| 4 | forward_selection | 1 | paired | +0.01359 | -0.00062 |
| 4 | learned_weights | 1 | paired | -0.01930 | +0.00606 |
| 4 | stacking | 1 | paired | -0.01931 | +0.00603 |
| 4 | threshold | 1 | paired | -0.01930 | +0.00606 |
| 4 | top_k | 1 | paired | +0.01359 | -0.00062 |
| 5 | backward_elimination | 8 | paired | +0.00861 | -0.00141 |
| 5 | best_party | 8 | paired | +0.00861 | -0.00141 |
| 5 | cost_aware | 8 | paired | +0.00861 | -0.00141 |
| 5 | diversity_selection | 8 | paired | +0.00861 | -0.00141 |
| 5 | dynamic_selection | 8 | paired | -0.02193 | +0.00593 |
| 5 | equal_weights | 8 | paired | -0.02193 | +0.00593 |
| 5 | exhaustive_selection | 8 | paired | +0.00861 | -0.00141 |
| 5 | forward_selection | 8 | paired | +0.00861 | -0.00141 |
| 5 | learned_weights | 8 | paired | -0.02193 | +0.00592 |
| 5 | stacking | 8 | paired | -0.02193 | +0.00592 |
| 5 | threshold | 8 | paired | -0.02193 | +0.00593 |
| 5 | top_k | 8 | paired | +0.00861 | -0.00141 |
| 6 | – | 1 | paired | +0.01359 | -0.00062 |
| 7 | backward_elimination | 9 | paired | +0.01965 | -0.00050 |
| 7 | best_party | 9 | paired | +0.01965 | -0.00050 |
| 7 | cost_aware | 9 | paired | +0.01965 | -0.00050 |
| 7 | diversity_selection | 9 | paired | +0.01965 | -0.00050 |
| 7 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 7 | equal_weights | 9 | paired | -0.02045 | +0.00582 |
| 7 | exhaustive_selection | 9 | paired | +0.01965 | -0.00050 |
| 7 | forward_selection | 9 | paired | +0.01965 | -0.00050 |
| 7 | learned_weights | 9 | paired | -0.02025 | +0.00584 |
| 7 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 7 | threshold | 9 | paired | -0.02045 | +0.00582 |
| 7 | top_k | 9 | paired | +0.01965 | -0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02049 | +0.00594 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02057 | +0.00592 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02056 | +0.00594 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | -0.00085 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.7377 | 295.5111 | – | – | – |
| 2 | – | – | 0.4559 | 147.0550 | – | 8056832 | – |
| 3 | – | – | 0.6277 | 173.5550 | – | 7438336 | – |
| 4 | – | – | 7.9603 | – | backward_elimination 188.5472, best_party 180.9502, cost_aware 182.9411, diversity_selection 166.1272, dynamic_selection 534.2318, equal_weights 486.1082, exhaustive_selection 188.5283, forward_selection 199.8955, learned_weights 523.4424, stacking 446.2479, threshold 456.9150, top_k 188.9110 | 34357248 | – |
| 5 | – | – | 7.9109 | – | backward_elimination 168.9004, best_party 146.3901, cost_aware 103.8060, diversity_selection 108.8955, dynamic_selection 436.5066, equal_weights 458.7844, exhaustive_selection 164.0887, forward_selection 177.8763, learned_weights 507.2009, stacking 498.9438, threshold 506.8280, top_k 168.7566 | 34996224 | – |
| 6 | – | – | 0.4823 | 176.7310 | – | 7032832 | – |
| 7 | – | – | 6.0949 | – | backward_elimination 115.2677, best_party 142.9749, cost_aware 139.6804, diversity_selection 136.3679, dynamic_selection 507.6431, equal_weights 516.1128, exhaustive_selection 129.1892, forward_selection 139.4851, learned_weights 439.3318, stacking 446.0621, threshold 457.9741, top_k 134.7695 | 26992640 | – |
| 8 | – | – | 9.0075 | 331.8058 | – | – | – |
| 9 | – | – | 6.4266 | 327.3226 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
