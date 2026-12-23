# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78166 | 0.97188 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77590 | 0.96944 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77590 | 0.96944 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77590 | 0.96944 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78176 | 0.97694 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77915 | 0.97106 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78166 | 0.97188 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77590 | 0.96944 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78641 | 0.97256 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77915 | 0.97106 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78166 | 0.97188 |
| 2 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78626 | 0.97088 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77590 | 0.96944 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79022 | 0.97313 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78288 | 0.97325 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78288 | 0.97325 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79022 | 0.97313 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79080 | 0.97844 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77841 | 0.97125 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79022 | 0.97313 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79022 | 0.97313 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78481 | 0.97331 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51206 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77841 | 0.97125 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79022 | 0.97313 |
| 7 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77849 | 0.96969 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78807 | 0.97275 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78472 | 0.97313 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78472 | 0.97313 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79000 | 0.97356 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78641 | 0.97819 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78252 | 0.97113 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78807 | 0.97275 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78807 | 0.97275 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78760 | 0.97306 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52953 | 0.97700 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78129 | 0.97231 |
| 9 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78807 | 0.97275 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.02006 | +0.00800 |
| 1 | best_party | 8 | paired | +0.01430 | +0.00556 |
| 1 | cost_aware | 8 | paired | +0.01430 | +0.00556 |
| 1 | diversity_selection | 8 | paired | +0.01430 | +0.00556 |
| 1 | dynamic_selection | 8 | paired | +0.02016 | +0.01306 |
| 1 | equal_weights | 8 | paired | +0.01755 | +0.00719 |
| 1 | exhaustive_selection | 8 | paired | +0.02006 | +0.00800 |
| 1 | forward_selection | 8 | paired | +0.01430 | +0.00556 |
| 1 | learned_weights | 8 | paired | +0.02482 | +0.00869 |
| 1 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 1 | threshold | 8 | paired | +0.01755 | +0.00719 |
| 1 | top_k | 8 | paired | +0.02006 | +0.00800 |
| 2 | – | 5 | paired | +0.01889 | +0.00538 |
| 4 | – | 8 | paired | +0.01430 | +0.00556 |
| 6 | backward_elimination | 5 | paired | +0.02285 | +0.00762 |
| 6 | best_party | 5 | paired | +0.01551 | +0.00775 |
| 6 | cost_aware | 5 | paired | +0.01551 | +0.00775 |
| 6 | diversity_selection | 5 | paired | +0.02285 | +0.00762 |
| 6 | dynamic_selection | 5 | paired | +0.02344 | +0.01294 |
| 6 | equal_weights | 5 | paired | +0.01104 | +0.00575 |
| 6 | exhaustive_selection | 5 | paired | +0.02285 | +0.00762 |
| 6 | forward_selection | 5 | paired | +0.02285 | +0.00762 |
| 6 | learned_weights | 5 | paired | +0.01745 | +0.00781 |
| 6 | stacking | 5 | paired | -0.25530 | +0.01106 |
| 6 | threshold | 5 | paired | +0.01104 | +0.00575 |
| 6 | top_k | 5 | paired | +0.02285 | +0.00762 |
| 7 | – | 3 | paired | +0.01596 | +0.00556 |
| 9 | backward_elimination | 3 | paired | +0.02554 | +0.00862 |
| 9 | best_party | 3 | paired | +0.02220 | +0.00900 |
| 9 | cost_aware | 3 | paired | +0.02220 | +0.00900 |
| 9 | diversity_selection | 3 | paired | +0.02747 | +0.00944 |
| 9 | dynamic_selection | 3 | paired | +0.02389 | +0.01406 |
| 9 | equal_weights | 3 | paired | +0.02000 | +0.00700 |
| 9 | exhaustive_selection | 3 | paired | +0.02554 | +0.00862 |
| 9 | forward_selection | 3 | paired | +0.02554 | +0.00862 |
| 9 | learned_weights | 3 | paired | +0.02508 | +0.00894 |
| 9 | stacking | 3 | paired | -0.23299 | +0.01287 |
| 9 | threshold | 3 | paired | +0.01876 | +0.00819 |
| 9 | top_k | 3 | paired | +0.02554 | +0.00862 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02154 | +0.00754 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.25194 | +0.01221 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01734 | +0.00744 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02282 | +0.00808 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02090 | +0.00727 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01639 | +0.00550 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01620 | +0.00665 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02282 | +0.00808 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02245 | +0.00848 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02250 | +0.01335 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01579 | +0.00704 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01734 | +0.00744 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02282 | +0.00808 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3128 | – | backward_elimination 0.1691, best_party 0.0513, cost_aware 0.0525, diversity_selection 0.0607, dynamic_selection 0.2595, equal_weights 0.3054, exhaustive_selection 0.2991, forward_selection 0.0656, learned_weights 0.2734, stacking 0.2899, threshold 0.2816, top_k 0.1713 | 25067520 | – |
| 2 | – | – | 0.0556 | 0.1799 | – | 4927488 | – |
| 3 | – | – | 1.6197 | 0.3560 | – | – | – |
| 4 | – | – | 0.0463 | 0.1367 | – | 5533696 | – |
| 5 | – | – | 1.6979 | 0.5391 | – | – | – |
| 6 | – | – | 1.2802 | – | backward_elimination 0.1533, best_party 0.0730, cost_aware 0.0904, diversity_selection 0.1185, dynamic_selection 0.3899, equal_weights 0.3004, exhaustive_selection 0.1247, forward_selection 0.1191, learned_weights 0.3002, stacking 0.2967, threshold 0.2943, top_k 0.1120 | 23506944 | – |
| 7 | – | – | 0.0390 | 0.1879 | – | 4489216 | – |
| 8 | – | – | 2.0701 | 0.4840 | – | – | – |
| 9 | – | – | 1.5441 | – | backward_elimination 0.1085, best_party 0.0581, cost_aware 0.0715, diversity_selection 0.1724, dynamic_selection 0.4002, equal_weights 0.3437, exhaustive_selection 0.1255, forward_selection 0.1233, learned_weights 0.3344, stacking 0.2928, threshold 0.2262, top_k 0.1459 | 24358912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
