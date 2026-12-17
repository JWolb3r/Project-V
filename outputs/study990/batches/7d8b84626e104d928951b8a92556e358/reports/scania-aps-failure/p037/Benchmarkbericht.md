# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77687 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76907 | 0.96650 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76907 | 0.96650 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77687 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78981 | 0.97175 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77687 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77687 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77687 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76858 | 0.96637 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77687 | 0.96825 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77687 | 0.96825 |
| 2 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78210 | 0.96950 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77482 | 0.96775 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77482 | 0.96775 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78210 | 0.96950 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78778 | 0.97162 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78210 | 0.96950 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78210 | 0.96950 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78210 | 0.96950 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77533 | 0.96788 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78210 | 0.96950 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78210 | 0.96950 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76594 | 0.96494 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.78778 | 0.97162 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77558 | 0.96794 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77541 | 0.96825 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77558 | 0.96794 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77530 | 0.96831 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76278 | 0.96488 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.01434 | +0.00413 |
| 1 | best_party | 3 | paired | +0.00655 | +0.00238 |
| 1 | cost_aware | 3 | paired | +0.00655 | +0.00238 |
| 1 | diversity_selection | 3 | paired | +0.01434 | +0.00413 |
| 1 | dynamic_selection | 3 | paired | +0.02729 | +0.00762 |
| 1 | equal_weights | 3 | paired | +0.01434 | +0.00413 |
| 1 | exhaustive_selection | 3 | paired | +0.01434 | +0.00413 |
| 1 | forward_selection | 3 | paired | +0.01434 | +0.00413 |
| 1 | learned_weights | 3 | paired | +0.00606 | +0.00225 |
| 1 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 1 | threshold | 3 | paired | +0.01434 | +0.00413 |
| 1 | top_k | 3 | paired | +0.01434 | +0.00413 |
| 2 | – | 8 | paired | +0.01370 | +0.00444 |
| 4 | backward_elimination | 5 | paired | +0.01474 | +0.00400 |
| 4 | best_party | 5 | paired | +0.00745 | +0.00225 |
| 4 | cost_aware | 5 | paired | +0.00745 | +0.00225 |
| 4 | diversity_selection | 5 | paired | +0.01474 | +0.00400 |
| 4 | dynamic_selection | 5 | paired | +0.02041 | +0.00612 |
| 4 | equal_weights | 5 | paired | +0.01474 | +0.00400 |
| 4 | exhaustive_selection | 5 | paired | +0.01474 | +0.00400 |
| 4 | forward_selection | 5 | paired | +0.01474 | +0.00400 |
| 4 | learned_weights | 5 | paired | +0.00796 | +0.00238 |
| 4 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 4 | threshold | 5 | paired | +0.01474 | +0.00400 |
| 4 | top_k | 5 | paired | +0.01474 | +0.00400 |
| 6 | – | 3 | paired | +0.00341 | +0.00081 |
| 7 | backward_elimination | 8 | paired | +0.01370 | +0.00444 |
| 7 | best_party | 8 | paired | +0.01370 | +0.00444 |
| 7 | cost_aware | 8 | paired | +0.01370 | +0.00444 |
| 7 | diversity_selection | 8 | paired | +0.01370 | +0.00444 |
| 7 | dynamic_selection | 8 | paired | +0.02618 | +0.00775 |
| 7 | equal_weights | 8 | paired | +0.01399 | +0.00406 |
| 7 | exhaustive_selection | 8 | paired | +0.01370 | +0.00444 |
| 7 | forward_selection | 8 | paired | +0.01370 | +0.00444 |
| 7 | learned_weights | 8 | paired | +0.01381 | +0.00438 |
| 7 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 7 | threshold | 8 | paired | +0.01399 | +0.00406 |
| 7 | top_k | 8 | paired | +0.01370 | +0.00444 |
| 9 | – | 5 | paired | -0.00458 | -0.00062 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01436 | +0.00406 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02463 | +0.00717 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01436 | +0.00406 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00923 | +0.00302 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00923 | +0.00302 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01426 | +0.00419 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00418 | +0.00154 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00928 | +0.00300 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6341 | – | backward_elimination 0.3669, best_party 0.1690, cost_aware 0.1880, diversity_selection 0.3423, dynamic_selection 0.4125, equal_weights 0.2600, exhaustive_selection 0.3293, forward_selection 0.3077, learned_weights 0.4734, stacking 0.2764, threshold 0.2818, top_k 0.3035 | 25149440 | – |
| 2 | – | – | 0.0519 | 0.2844 | – | 5890048 | – |
| 3 | – | – | 1.5307 | 0.4737 | – | – | – |
| 4 | – | – | 0.9398 | – | backward_elimination 0.4790, best_party 0.1607, cost_aware 0.1667, diversity_selection 0.3751, dynamic_selection 0.3924, equal_weights 0.3170, exhaustive_selection 0.3605, forward_selection 0.3471, learned_weights 0.3120, stacking 0.3011, threshold 0.3051, top_k 0.2709 | 24727552 | – |
| 5 | – | – | 1.7231 | 0.4227 | – | – | – |
| 6 | – | – | 0.0516 | 0.1783 | – | 4390912 | – |
| 7 | – | – | 0.7974 | – | backward_elimination 0.1670, best_party 0.1714, cost_aware 0.1587, diversity_selection 0.1326, dynamic_selection 0.3848, equal_weights 0.3042, exhaustive_selection 0.1760, forward_selection 0.1242, learned_weights 0.3054, stacking 0.4434, threshold 0.3548, top_k 0.1754 | 23216128 | – |
| 8 | – | – | 1.8990 | 0.4701 | – | – | – |
| 9 | – | – | 0.0866 | 0.3844 | – | 4759552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
