# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43517 | 0.63429 |
| 3 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53021 | 0.69562 |
| 3 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48680 | 0.65999 |
| 3 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52494 | 0.67809 |
| 3 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53021 | 0.69562 |
| 3 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56057 | 0.71954 |
| 3 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47585 | 0.67970 |
| 3 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53021 | 0.69562 |
| 3 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53021 | 0.69562 |
| 3 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48851 | 0.66265 |
| 3 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70960 | 0.77271 |
| 3 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48680 | 0.65999 |
| 3 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52494 | 0.67809 |
| 4 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 5 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48680 | 0.65999 |
| 6 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52814 | 0.70128 |
| 6 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43517 | 0.63429 |
| 6 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52814 | 0.70128 |
| 6 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52814 | 0.70128 |
| 6 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55158 | 0.71130 |
| 6 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48159 | 0.67954 |
| 6 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52814 | 0.70128 |
| 6 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52814 | 0.70128 |
| 6 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46882 | 0.65861 |
| 6 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70836 | 0.77093 |
| 6 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43517 | 0.63429 |
| 6 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52814 | 0.70128 |
| 7 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53900 | 0.68932 |
| 7 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.44604 | 0.64173 |
| 7 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53900 | 0.68932 |
| 7 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53900 | 0.68932 |
| 7 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55055 | 0.71122 |
| 7 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48049 | 0.68164 |
| 7 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53900 | 0.68932 |
| 7 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53900 | 0.68932 |
| 7 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48041 | 0.66330 |
| 7 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70854 | 0.77198 |
| 7 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53900 | 0.68932 |
| 7 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53900 | 0.68932 |
| 8 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.44604 | 0.64173 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.14462 | -0.09640 |
| 3 | backward_elimination | 1 | paired | -0.04387 | -0.03483 |
| 3 | best_party | 1 | paired | -0.08728 | -0.07046 |
| 3 | cost_aware | 1 | paired | -0.04913 | -0.05236 |
| 3 | diversity_selection | 1 | paired | -0.04387 | -0.03483 |
| 3 | dynamic_selection | 1 | paired | -0.01351 | -0.01091 |
| 3 | equal_weights | 1 | paired | -0.09823 | -0.05074 |
| 3 | exhaustive_selection | 1 | paired | -0.04387 | -0.03483 |
| 3 | forward_selection | 1 | paired | -0.04387 | -0.03483 |
| 3 | learned_weights | 1 | paired | -0.08557 | -0.06779 |
| 3 | stacking | 1 | paired | +0.13552 | +0.04226 |
| 3 | threshold | 1 | paired | -0.08728 | -0.07046 |
| 3 | top_k | 1 | paired | -0.04913 | -0.05236 |
| 5 | – | 1 | paired | -0.08728 | -0.07046 |
| 6 | backward_elimination | 9 | paired | -0.05165 | -0.02941 |
| 6 | best_party | 9 | paired | -0.14462 | -0.09640 |
| 6 | cost_aware | 9 | paired | -0.05165 | -0.02941 |
| 6 | diversity_selection | 9 | paired | -0.05165 | -0.02941 |
| 6 | dynamic_selection | 9 | paired | -0.02820 | -0.01939 |
| 6 | equal_weights | 9 | paired | -0.09820 | -0.05115 |
| 6 | exhaustive_selection | 9 | paired | -0.05165 | -0.02941 |
| 6 | forward_selection | 9 | paired | -0.05165 | -0.02941 |
| 6 | learned_weights | 9 | paired | -0.11096 | -0.07207 |
| 6 | stacking | 9 | paired | +0.12858 | +0.04024 |
| 6 | threshold | 9 | paired | -0.14462 | -0.09640 |
| 6 | top_k | 9 | paired | -0.05165 | -0.02941 |
| 7 | backward_elimination | 4 | paired | -0.04375 | -0.04436 |
| 7 | best_party | 4 | paired | -0.13671 | -0.09195 |
| 7 | cost_aware | 4 | paired | -0.04375 | -0.04436 |
| 7 | diversity_selection | 4 | paired | -0.04375 | -0.04436 |
| 7 | dynamic_selection | 4 | paired | -0.03220 | -0.02246 |
| 7 | equal_weights | 4 | paired | -0.10226 | -0.05204 |
| 7 | exhaustive_selection | 4 | paired | -0.04375 | -0.04436 |
| 7 | forward_selection | 4 | paired | -0.04375 | -0.04436 |
| 7 | learned_weights | 4 | paired | -0.10234 | -0.07038 |
| 7 | stacking | 4 | paired | +0.12579 | +0.03830 |
| 7 | threshold | 4 | paired | -0.04375 | -0.04436 |
| 7 | top_k | 4 | paired | -0.04375 | -0.04436 |
| 8 | – | 4 | paired | -0.13671 | -0.09195 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02464 | -0.01759 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09188 | -0.07041 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04818 | -0.04204 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09962 | -0.07008 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12287 | -0.08627 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12287 | -0.08627 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04818 | -0.04204 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.12996 | +0.04027 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09956 | -0.05131 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04642 | -0.03620 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3394 | 0.0875 | – | – | – |
| 2 | – | – | 0.0362 | 0.0798 | – | – | – |
| 3 | – | – | 6.3773 | – | backward_elimination 0.2152, best_party 0.0802, cost_aware 0.1419, diversity_selection 0.2113, dynamic_selection 0.3559, equal_weights 0.3172, exhaustive_selection 0.1942, forward_selection 0.1924, learned_weights 0.3124, stacking 0.3184, threshold 0.0755, top_k 0.1306 | – | – |
| 4 | – | – | 2.4387 | 0.0888 | – | – | – |
| 5 | – | – | 0.0406 | 0.0878 | – | – | – |
| 6 | – | – | 6.1339 | – | backward_elimination 0.2030, best_party 0.0722, cost_aware 0.2049, diversity_selection 0.1990, dynamic_selection 0.3413, equal_weights 0.3546, exhaustive_selection 0.2028, forward_selection 0.2006, learned_weights 0.3275, stacking 0.3108, threshold 0.0707, top_k 0.1870 | – | – |
| 7 | – | – | 6.2861 | – | backward_elimination 0.1399, best_party 0.0695, cost_aware 0.1385, diversity_selection 0.1425, dynamic_selection 0.3094, equal_weights 0.3197, exhaustive_selection 0.1527, forward_selection 0.1523, learned_weights 0.3421, stacking 0.3620, threshold 0.1446, top_k 0.1439 | – | – |
| 8 | – | – | 0.0633 | 0.0898 | – | – | – |
| 9 | – | – | 2.2698 | 0.0915 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
