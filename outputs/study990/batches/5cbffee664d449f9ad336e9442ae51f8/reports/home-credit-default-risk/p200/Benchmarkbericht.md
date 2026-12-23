# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 3 | home-credit-default-risk | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 4 | home-credit-default-risk | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 5 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 5 | home-credit-default-risk | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 5 | home-credit-default-risk | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 5 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 5 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47894 | 0.91917 |
| 5 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 5 | home-credit-default-risk | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 5 | home-credit-default-risk | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47913 | 0.91913 |
| 5 | home-credit-default-risk | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47894 | 0.91917 |
| 5 | home-credit-default-risk | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51074 | 0.91235 |
| 6 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 6 | home-credit-default-risk | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 6 | home-credit-default-risk | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 6 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 6 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47976 | 0.91924 |
| 6 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 6 | home-credit-default-risk | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 6 | home-credit-default-risk | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47994 | 0.91917 |
| 6 | home-credit-default-risk | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47976 | 0.91924 |
| 6 | home-credit-default-risk | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51046 | 0.91241 |
| 7 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 8 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 8 | home-credit-default-risk | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 8 | home-credit-default-risk | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 8 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 8 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91926 |
| 8 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 8 | home-credit-default-risk | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 8 | home-credit-default-risk | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47893 | 0.91911 |
| 8 | home-credit-default-risk | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91926 |
| 8 | home-credit-default-risk | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50745 | 0.91363 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | +0.01103 | -0.00104 |
| 3 | – | 7 | paired | +0.00984 | -0.00099 |
| 4 | – | 1 | paired | +0.00918 | +0.00042 |
| 5 | backward_elimination | 7 | paired | +0.00984 | -0.00099 |
| 5 | best_party | 7 | paired | +0.00984 | -0.00099 |
| 5 | cost_aware | 7 | paired | +0.00984 | -0.00099 |
| 5 | diversity_selection | 7 | paired | +0.00984 | -0.00099 |
| 5 | dynamic_selection | 7 | paired | -0.02193 | +0.00592 |
| 5 | equal_weights | 7 | paired | -0.02196 | +0.00584 |
| 5 | exhaustive_selection | 7 | paired | +0.00984 | -0.00099 |
| 5 | forward_selection | 7 | paired | +0.00984 | -0.00099 |
| 5 | learned_weights | 7 | paired | -0.02177 | +0.00579 |
| 5 | stacking | 7 | paired | -0.02193 | +0.00593 |
| 5 | threshold | 7 | paired | -0.02196 | +0.00584 |
| 5 | top_k | 7 | paired | +0.00984 | -0.00099 |
| 6 | backward_elimination | 9 | paired | +0.01103 | -0.00104 |
| 6 | best_party | 9 | paired | +0.01103 | -0.00104 |
| 6 | cost_aware | 9 | paired | +0.01103 | -0.00104 |
| 6 | diversity_selection | 9 | paired | +0.01103 | -0.00104 |
| 6 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 6 | equal_weights | 9 | paired | -0.01966 | +0.00579 |
| 6 | exhaustive_selection | 9 | paired | +0.01103 | -0.00104 |
| 6 | forward_selection | 9 | paired | +0.01103 | -0.00104 |
| 6 | learned_weights | 9 | paired | -0.01948 | +0.00572 |
| 6 | stacking | 9 | paired | -0.02025 | +0.00584 |
| 6 | threshold | 9 | paired | -0.01966 | +0.00579 |
| 6 | top_k | 9 | paired | +0.01103 | -0.00104 |
| 8 | backward_elimination | 1 | paired | +0.00918 | +0.00042 |
| 8 | best_party | 1 | paired | +0.00918 | +0.00042 |
| 8 | cost_aware | 1 | paired | +0.00918 | +0.00042 |
| 8 | diversity_selection | 1 | paired | +0.00918 | +0.00042 |
| 8 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 8 | equal_weights | 1 | paired | -0.01931 | +0.00605 |
| 8 | exhaustive_selection | 1 | paired | +0.00918 | +0.00042 |
| 8 | forward_selection | 1 | paired | +0.00918 | +0.00042 |
| 8 | learned_weights | 1 | paired | -0.01935 | +0.00590 |
| 8 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 8 | threshold | 1 | paired | -0.01931 | +0.00605 |
| 8 | top_k | 1 | paired | +0.00918 | +0.00042 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02020 | +0.00580 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02031 | +0.00589 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01002 | -0.00054 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02056 | +0.00593 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02031 | +0.00589 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02049 | +0.00595 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.0253 | 247.8966 | – | – | – |
| 2 | – | – | 1.0262 | 154.8831 | – | 8568832 | – |
| 3 | – | – | 0.8996 | 168.3735 | – | 7372800 | – |
| 4 | – | – | 0.9178 | 153.7634 | – | 7372800 | – |
| 5 | – | – | 4.2247 | – | backward_elimination 147.4933, best_party 171.2425, cost_aware 167.6383, diversity_selection 164.0925, dynamic_selection 310.4141, equal_weights 315.8391, exhaustive_selection 159.5850, forward_selection 158.4428, learned_weights 309.4351, stacking 304.9195, threshold 320.5216, top_k 152.5639 | 35033088 | – |
| 6 | – | – | 4.4590 | – | backward_elimination 157.1529, best_party 148.4888, cost_aware 159.6370, diversity_selection 149.9740, dynamic_selection 330.8097, equal_weights 324.6395, exhaustive_selection 159.7067, forward_selection 156.4039, learned_weights 316.2470, stacking 303.7237, threshold 318.2042, top_k 149.9041 | 21573632 | – |
| 7 | – | – | 5.4430 | 254.3187 | – | – | – |
| 8 | – | – | 4.3205 | – | backward_elimination 159.7318, best_party 160.9051, cost_aware 156.4692, diversity_selection 146.1902, dynamic_selection 303.2883, equal_weights 317.3974, exhaustive_selection 153.3685, forward_selection 160.8043, learned_weights 322.3834, stacking 310.5598, threshold 312.1080, top_k 162.5001 | 34557952 | – |
| 9 | – | – | 4.2474 | 261.1245 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
