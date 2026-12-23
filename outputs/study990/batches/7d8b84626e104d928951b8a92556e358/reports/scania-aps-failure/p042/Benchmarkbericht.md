# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.76564 | 0.96581 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78326 | 0.96969 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.76983 | 0.96688 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.76983 | 0.96688 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78326 | 0.96969 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79746 | 0.97431 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77605 | 0.96788 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78326 | 0.96969 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78326 | 0.96969 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77584 | 0.96800 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77605 | 0.96788 |
| 3 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78326 | 0.96969 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77518 | 0.96775 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77198 | 0.96650 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77198 | 0.96650 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77518 | 0.96775 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79152 | 0.97300 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77858 | 0.96875 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77518 | 0.96775 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77518 | 0.96775 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77832 | 0.96869 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77858 | 0.96875 |
| 4 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77858 | 0.96875 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78096 | 0.97000 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77518 | 0.96900 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77518 | 0.96900 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78096 | 0.97000 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79288 | 0.97431 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77938 | 0.96937 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78096 | 0.97000 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78096 | 0.97000 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77492 | 0.96894 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77938 | 0.96937 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78096 | 0.97000 |
| 7 | scania-aps-failure | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77496 | 0.96788 |
| 8 | scania-aps-failure | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.76983 | 0.96688 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00172 | +0.00031 |
| 3 | backward_elimination | 9 | paired | +0.02167 | +0.00581 |
| 3 | best_party | 9 | paired | +0.00823 | +0.00300 |
| 3 | cost_aware | 9 | paired | +0.00823 | +0.00300 |
| 3 | diversity_selection | 9 | paired | +0.02167 | +0.00581 |
| 3 | dynamic_selection | 9 | paired | +0.03586 | +0.01044 |
| 3 | equal_weights | 9 | paired | +0.01446 | +0.00400 |
| 3 | exhaustive_selection | 9 | paired | +0.02167 | +0.00581 |
| 3 | forward_selection | 9 | paired | +0.02167 | +0.00581 |
| 3 | learned_weights | 9 | paired | +0.01424 | +0.00412 |
| 3 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 3 | threshold | 9 | paired | +0.01446 | +0.00400 |
| 3 | top_k | 9 | paired | +0.02167 | +0.00581 |
| 4 | backward_elimination | 2 | paired | +0.01266 | +0.00362 |
| 4 | best_party | 2 | paired | +0.00946 | +0.00238 |
| 4 | cost_aware | 2 | paired | +0.00946 | +0.00238 |
| 4 | diversity_selection | 2 | paired | +0.01266 | +0.00362 |
| 4 | dynamic_selection | 2 | paired | +0.02900 | +0.00887 |
| 4 | equal_weights | 2 | paired | +0.01606 | +0.00462 |
| 4 | exhaustive_selection | 2 | paired | +0.01266 | +0.00362 |
| 4 | forward_selection | 2 | paired | +0.01266 | +0.00362 |
| 4 | learned_weights | 2 | paired | +0.01579 | +0.00456 |
| 4 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 4 | threshold | 2 | paired | +0.01606 | +0.00462 |
| 4 | top_k | 2 | paired | +0.01606 | +0.00462 |
| 6 | backward_elimination | 5 | paired | +0.01359 | +0.00450 |
| 6 | best_party | 5 | paired | +0.00781 | +0.00350 |
| 6 | cost_aware | 5 | paired | +0.00781 | +0.00350 |
| 6 | diversity_selection | 5 | paired | +0.01359 | +0.00450 |
| 6 | dynamic_selection | 5 | paired | +0.02551 | +0.00881 |
| 6 | equal_weights | 5 | paired | +0.01202 | +0.00387 |
| 6 | exhaustive_selection | 5 | paired | +0.01359 | +0.00450 |
| 6 | forward_selection | 5 | paired | +0.01359 | +0.00450 |
| 6 | learned_weights | 5 | paired | +0.00755 | +0.00344 |
| 6 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 6 | threshold | 5 | paired | +0.01202 | +0.00387 |
| 6 | top_k | 5 | paired | +0.01359 | +0.00450 |
| 7 | – | 2 | paired | +0.01244 | +0.00375 |
| 8 | – | 9 | paired | +0.00823 | +0.00300 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01418 | +0.00417 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00850 | +0.00296 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01710 | +0.00498 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00850 | +0.00296 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01418 | +0.00417 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01597 | +0.00465 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00632 | +0.00235 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01253 | +0.00404 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03012 | +0.00937 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0686 | 0.1701 | – | 2527232 | – |
| 2 | – | – | 1.5326 | 0.3886 | – | – | – |
| 3 | – | – | 0.7037 | – | backward_elimination 0.1779, best_party 0.0813, cost_aware 0.1035, diversity_selection 0.2080, dynamic_selection 0.3511, equal_weights 0.3767, exhaustive_selection 0.2180, forward_selection 0.1768, learned_weights 0.3943, stacking 0.3187, threshold 0.3986, top_k 0.2826 | 23744512 | – |
| 4 | – | – | 0.6832 | – | backward_elimination 0.3265, best_party 0.1564, cost_aware 0.2497, diversity_selection 0.2864, dynamic_selection 0.4463, equal_weights 0.3858, exhaustive_selection 0.1958, forward_selection 0.2182, learned_weights 0.3107, stacking 0.4297, threshold 0.4902, top_k 0.3323 | 25018368 | – |
| 5 | – | – | 1.7048 | 0.2967 | – | – | – |
| 6 | – | – | 0.7626 | – | backward_elimination 0.2215, best_party 0.1112, cost_aware 0.1002, diversity_selection 0.2547, dynamic_selection 0.4367, equal_weights 0.3321, exhaustive_selection 0.2119, forward_selection 0.1906, learned_weights 0.3557, stacking 0.3063, threshold 0.3213, top_k 0.2534 | 24670208 | – |
| 7 | – | – | 0.0305 | 0.1212 | – | 4173824 | – |
| 8 | – | – | 0.0321 | 0.1772 | – | 4173824 | – |
| 9 | – | – | 1.2489 | 0.3407 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
