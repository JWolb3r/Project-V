# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78257 | 0.97250 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78588 | 0.97062 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78588 | 0.97062 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78257 | 0.97250 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77557 | 0.97525 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77736 | 0.97075 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78257 | 0.97250 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78257 | 0.97250 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77764 | 0.97081 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49407 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77736 | 0.97075 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78257 | 0.97250 |
| 4 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78573 | 0.97200 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77918 | 0.96950 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77918 | 0.96950 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78573 | 0.97200 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78748 | 0.97594 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78032 | 0.97106 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78573 | 0.97200 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78573 | 0.97200 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78071 | 0.97106 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49407 | 0.97656 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78032 | 0.97106 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78573 | 0.97200 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78072 | 0.97525 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.76731 | 0.96737 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.76692 | 0.96737 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77565 | 0.97162 |
| 6 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78082 | 0.96962 |
| 7 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77918 | 0.96950 |
| 8 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78588 | 0.97062 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.01922 | +0.00575 |
| 3 | backward_elimination | 4 | paired | +0.01520 | +0.00700 |
| 3 | best_party | 4 | paired | +0.01852 | +0.00512 |
| 3 | cost_aware | 4 | paired | +0.01852 | +0.00512 |
| 3 | diversity_selection | 4 | paired | +0.01520 | +0.00700 |
| 3 | dynamic_selection | 4 | paired | +0.00820 | +0.00975 |
| 3 | equal_weights | 4 | paired | +0.00999 | +0.00525 |
| 3 | exhaustive_selection | 4 | paired | +0.01520 | +0.00700 |
| 3 | forward_selection | 4 | paired | +0.01520 | +0.00700 |
| 3 | learned_weights | 4 | paired | +0.01027 | +0.00531 |
| 3 | stacking | 4 | paired | -0.27330 | +0.01106 |
| 3 | threshold | 4 | paired | +0.00999 | +0.00525 |
| 3 | top_k | 4 | paired | +0.01520 | +0.00700 |
| 5 | backward_elimination | 2 | paired | +0.02321 | +0.00787 |
| 5 | best_party | 2 | paired | +0.01665 | +0.00538 |
| 5 | cost_aware | 2 | paired | +0.01665 | +0.00538 |
| 5 | diversity_selection | 2 | paired | +0.02321 | +0.00787 |
| 5 | dynamic_selection | 2 | paired | +0.02496 | +0.01181 |
| 5 | equal_weights | 2 | paired | +0.01780 | +0.00694 |
| 5 | exhaustive_selection | 2 | paired | +0.02321 | +0.00787 |
| 5 | forward_selection | 2 | paired | +0.02321 | +0.00787 |
| 5 | learned_weights | 2 | paired | +0.01818 | +0.00694 |
| 5 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 5 | threshold | 2 | paired | +0.01780 | +0.00694 |
| 5 | top_k | 2 | paired | +0.02321 | +0.00787 |
| 6 | backward_elimination | 9 | paired | +0.01922 | +0.00575 |
| 6 | best_party | 9 | paired | +0.01922 | +0.00575 |
| 6 | cost_aware | 9 | paired | +0.01922 | +0.00575 |
| 6 | diversity_selection | 9 | paired | +0.01922 | +0.00575 |
| 6 | dynamic_selection | 9 | paired | +0.01913 | +0.01137 |
| 6 | equal_weights | 9 | paired | +0.00571 | +0.00350 |
| 6 | exhaustive_selection | 9 | paired | +0.01922 | +0.00575 |
| 6 | forward_selection | 9 | paired | +0.01922 | +0.00575 |
| 6 | learned_weights | 9 | paired | +0.00533 | +0.00350 |
| 6 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 6 | threshold | 9 | paired | +0.01405 | +0.00775 |
| 6 | top_k | 9 | paired | +0.01922 | +0.00575 |
| 7 | – | 2 | paired | +0.01665 | +0.00538 |
| 8 | – | 4 | paired | +0.01852 | +0.00512 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01395 | +0.00665 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01117 | +0.00523 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01813 | +0.00542 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01743 | +0.01098 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01126 | +0.00525 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01813 | +0.00542 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01813 | +0.00542 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0529 | 0.1422 | – | 5337088 | – |
| 2 | – | – | 1.9065 | 0.2999 | – | – | – |
| 3 | – | – | 1.0009 | – | backward_elimination 0.2066, best_party 0.1298, cost_aware 0.0870, diversity_selection 0.1867, dynamic_selection 0.2829, equal_weights 0.2971, exhaustive_selection 0.3962, forward_selection 0.2321, learned_weights 0.8333, stacking 0.3652, threshold 0.3107, top_k 0.1744 | 24092672 | – |
| 4 | – | – | 1.7737 | 0.3889 | – | – | – |
| 5 | – | – | 0.8177 | – | backward_elimination 0.1717, best_party 0.0940, cost_aware 0.0992, diversity_selection 0.1724, dynamic_selection 0.3046, equal_weights 0.3187, exhaustive_selection 0.1908, forward_selection 0.1915, learned_weights 0.3541, stacking 0.3379, threshold 0.3703, top_k 0.2380 | 24248320 | – |
| 6 | – | – | 0.8932 | – | backward_elimination 0.1099, best_party 0.1137, cost_aware 0.0863, diversity_selection 0.1145, dynamic_selection 0.3301, equal_weights 0.3709, exhaustive_selection 0.1121, forward_selection 0.1052, learned_weights 0.2747, stacking 0.3652, threshold 0.1735, top_k 0.0970 | 22700032 | – |
| 7 | – | – | 0.0621 | 0.2155 | – | 4730880 | – |
| 8 | – | – | 0.0485 | 0.2346 | – | 4251648 | – |
| 9 | – | – | 2.0982 | 0.6002 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
