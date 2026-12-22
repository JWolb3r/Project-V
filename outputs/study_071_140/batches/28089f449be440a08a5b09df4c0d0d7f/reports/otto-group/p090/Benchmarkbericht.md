# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48680 | 0.65999 |
| 2 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 3 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.44604 | 0.64173 |
| 4 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 5 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52814 | 0.70128 |
| 5 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43517 | 0.63429 |
| 5 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52814 | 0.70128 |
| 5 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52814 | 0.70128 |
| 5 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55158 | 0.71130 |
| 5 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48159 | 0.67954 |
| 5 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52814 | 0.70128 |
| 5 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52814 | 0.70128 |
| 5 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46882 | 0.65861 |
| 5 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70836 | 0.77093 |
| 5 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43517 | 0.63429 |
| 5 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52814 | 0.70128 |
| 6 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 7 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43517 | 0.63429 |
| 8 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53900 | 0.68932 |
| 8 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.44604 | 0.64173 |
| 8 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53900 | 0.68932 |
| 8 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53900 | 0.68932 |
| 8 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55055 | 0.71122 |
| 8 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48049 | 0.68164 |
| 8 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53900 | 0.68932 |
| 8 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53900 | 0.68932 |
| 8 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48041 | 0.66330 |
| 8 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70854 | 0.77198 |
| 8 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53900 | 0.68932 |
| 8 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53900 | 0.68932 |
| 9 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53021 | 0.69562 |
| 9 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48680 | 0.65999 |
| 9 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52494 | 0.67809 |
| 9 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53021 | 0.69562 |
| 9 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56057 | 0.71954 |
| 9 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47585 | 0.67970 |
| 9 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53021 | 0.69562 |
| 9 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53021 | 0.69562 |
| 9 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48851 | 0.66265 |
| 9 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70960 | 0.77271 |
| 9 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48680 | 0.65999 |
| 9 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52494 | 0.67809 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.08728 | -0.07046 |
| 3 | – | 4 | paired | -0.13671 | -0.09195 |
| 5 | backward_elimination | 6 | paired | -0.05165 | -0.02941 |
| 5 | best_party | 6 | paired | -0.14462 | -0.09640 |
| 5 | cost_aware | 6 | paired | -0.05165 | -0.02941 |
| 5 | diversity_selection | 6 | paired | -0.05165 | -0.02941 |
| 5 | dynamic_selection | 6 | paired | -0.02820 | -0.01939 |
| 5 | equal_weights | 6 | paired | -0.09820 | -0.05115 |
| 5 | exhaustive_selection | 6 | paired | -0.05165 | -0.02941 |
| 5 | forward_selection | 6 | paired | -0.05165 | -0.02941 |
| 5 | learned_weights | 6 | paired | -0.11096 | -0.07207 |
| 5 | stacking | 6 | paired | +0.12858 | +0.04024 |
| 5 | threshold | 6 | paired | -0.14462 | -0.09640 |
| 5 | top_k | 6 | paired | -0.05165 | -0.02941 |
| 7 | – | 6 | paired | -0.14462 | -0.09640 |
| 8 | backward_elimination | 4 | paired | -0.04375 | -0.04436 |
| 8 | best_party | 4 | paired | -0.13671 | -0.09195 |
| 8 | cost_aware | 4 | paired | -0.04375 | -0.04436 |
| 8 | diversity_selection | 4 | paired | -0.04375 | -0.04436 |
| 8 | dynamic_selection | 4 | paired | -0.03220 | -0.02246 |
| 8 | equal_weights | 4 | paired | -0.10226 | -0.05204 |
| 8 | exhaustive_selection | 4 | paired | -0.04375 | -0.04436 |
| 8 | forward_selection | 4 | paired | -0.04375 | -0.04436 |
| 8 | learned_weights | 4 | paired | -0.10234 | -0.07038 |
| 8 | stacking | 4 | paired | +0.12579 | +0.03830 |
| 8 | threshold | 4 | paired | -0.04375 | -0.04436 |
| 8 | top_k | 4 | paired | -0.04375 | -0.04436 |
| 9 | backward_elimination | 2 | paired | -0.04387 | -0.03483 |
| 9 | best_party | 2 | paired | -0.08728 | -0.07046 |
| 9 | cost_aware | 2 | paired | -0.04913 | -0.05236 |
| 9 | diversity_selection | 2 | paired | -0.04387 | -0.03483 |
| 9 | dynamic_selection | 2 | paired | -0.01351 | -0.01091 |
| 9 | equal_weights | 2 | paired | -0.09823 | -0.05074 |
| 9 | exhaustive_selection | 2 | paired | -0.04387 | -0.03483 |
| 9 | forward_selection | 2 | paired | -0.04387 | -0.03483 |
| 9 | learned_weights | 2 | paired | -0.08557 | -0.06779 |
| 9 | stacking | 2 | paired | +0.13552 | +0.04226 |
| 9 | threshold | 2 | paired | -0.08728 | -0.07046 |
| 9 | top_k | 2 | paired | -0.04913 | -0.05236 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12287 | -0.08627 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09188 | -0.07041 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09956 | -0.05131 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.12996 | +0.04027 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04818 | -0.04204 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12287 | -0.08627 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04818 | -0.04204 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09962 | -0.07008 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02464 | -0.01759 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0382 | 0.0829 | – | – | – |
| 2 | – | – | 2.2076 | 0.0855 | – | – | – |
| 3 | – | – | 0.0698 | 0.0953 | – | – | – |
| 4 | – | – | 2.2583 | 0.0980 | – | – | – |
| 5 | – | – | 6.0968 | – | backward_elimination 0.2142, best_party 0.0719, cost_aware 0.2011, diversity_selection 0.1996, dynamic_selection 0.3289, equal_weights 0.3281, exhaustive_selection 0.2037, forward_selection 0.1962, learned_weights 0.3223, stacking 0.3278, threshold 0.0734, top_k 0.2078 | – | – |
| 6 | – | – | 2.2248 | 0.0860 | – | – | – |
| 7 | – | – | 0.0366 | 0.0852 | – | – | – |
| 8 | – | – | 6.2454 | – | backward_elimination 0.1627, best_party 0.0804, cost_aware 0.1534, diversity_selection 0.1494, dynamic_selection 0.3201, equal_weights 0.3276, exhaustive_selection 0.1404, forward_selection 0.1369, learned_weights 0.3037, stacking 0.3023, threshold 0.1429, top_k 0.1388 | – | – |
| 9 | – | – | 6.9154 | – | backward_elimination 0.1902, best_party 0.0736, cost_aware 0.1369, diversity_selection 0.1956, dynamic_selection 0.3292, equal_weights 0.3596, exhaustive_selection 0.1891, forward_selection 0.1874, learned_weights 0.2976, stacking 0.2964, threshold 0.0734, top_k 0.1301 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
