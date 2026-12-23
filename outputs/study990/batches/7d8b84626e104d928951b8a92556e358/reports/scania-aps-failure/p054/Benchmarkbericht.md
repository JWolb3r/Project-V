# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78905 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76549 | 0.96944 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78905 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76072 | 0.96681 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70933 | 0.98050 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.76973 | 0.96788 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78905 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78905 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79099 | 0.97700 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70600 | 0.98031 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78535 | 0.97200 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78535 | 0.97200 |
| 2 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62193 | 0.97131 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 5 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77183 | 0.96875 |
| 6 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77510 | 0.97388 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78800 | 0.97200 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78800 | 0.97200 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78726 | 0.97581 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64165 | 0.97756 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77510 | 0.97388 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78726 | 0.97581 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78726 | 0.97581 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77825 | 0.97675 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77915 | 0.97150 |
| 7 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77510 | 0.97388 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78979 | 0.97425 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78326 | 0.96969 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78326 | 0.96969 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78162 | 0.97437 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57176 | 0.97688 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79423 | 0.97600 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78979 | 0.97425 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78162 | 0.97437 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62472 | 0.97175 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62819 | 0.97713 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77728 | 0.97100 |
| 8 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79423 | 0.97600 |
| 9 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73651 | 0.97550 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.02745 | +0.01269 |
| 1 | best_party | 6 | paired | +0.00390 | +0.00556 |
| 1 | cost_aware | 6 | paired | +0.02745 | +0.01269 |
| 1 | diversity_selection | 6 | paired | -0.00087 | +0.00294 |
| 1 | dynamic_selection | 6 | paired | -0.05227 | +0.01663 |
| 1 | equal_weights | 6 | paired | +0.00814 | +0.00400 |
| 1 | exhaustive_selection | 6 | paired | +0.02745 | +0.01269 |
| 1 | forward_selection | 6 | paired | +0.02745 | +0.01269 |
| 1 | learned_weights | 6 | paired | +0.02940 | +0.01312 |
| 1 | stacking | 6 | paired | -0.05559 | +0.01644 |
| 1 | threshold | 6 | paired | +0.02375 | +0.00812 |
| 1 | top_k | 6 | paired | +0.02375 | +0.00812 |
| 2 | – | 3 | paired | -0.14060 | +0.00719 |
| 5 | – | 4 | paired | +0.00446 | +0.00325 |
| 7 | backward_elimination | 4 | paired | +0.00774 | +0.00838 |
| 7 | best_party | 4 | paired | +0.02063 | +0.00650 |
| 7 | cost_aware | 4 | paired | +0.02063 | +0.00650 |
| 7 | diversity_selection | 4 | paired | +0.01989 | +0.01031 |
| 7 | dynamic_selection | 4 | paired | -0.12572 | +0.01206 |
| 7 | equal_weights | 4 | paired | +0.00774 | +0.00838 |
| 7 | exhaustive_selection | 4 | paired | +0.01989 | +0.01031 |
| 7 | forward_selection | 4 | paired | +0.01989 | +0.01031 |
| 7 | learned_weights | 4 | paired | +0.01088 | +0.01125 |
| 7 | stacking | 4 | paired | -0.27330 | +0.01106 |
| 7 | threshold | 4 | paired | +0.01178 | +0.00600 |
| 7 | top_k | 4 | paired | +0.00774 | +0.00838 |
| 8 | backward_elimination | 3 | paired | +0.02727 | +0.01012 |
| 8 | best_party | 3 | paired | +0.02074 | +0.00556 |
| 8 | cost_aware | 3 | paired | +0.02074 | +0.00556 |
| 8 | diversity_selection | 3 | paired | +0.01909 | +0.01025 |
| 8 | dynamic_selection | 3 | paired | -0.19076 | +0.01275 |
| 8 | equal_weights | 3 | paired | +0.03171 | +0.01187 |
| 8 | exhaustive_selection | 3 | paired | +0.02727 | +0.01012 |
| 8 | forward_selection | 3 | paired | +0.01909 | +0.01025 |
| 8 | learned_weights | 3 | paired | -0.13780 | +0.00762 |
| 8 | stacking | 3 | paired | -0.13433 | +0.01300 |
| 8 | threshold | 3 | paired | +0.01476 | +0.00687 |
| 8 | top_k | 3 | paired | +0.03171 | +0.01187 |
| 9 | – | 6 | paired | -0.02509 | +0.01162 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03251 | +0.01067 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15441 | +0.01350 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01509 | +0.00587 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05374 | +0.00735 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02107 | +0.00946 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01271 | +0.00783 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02294 | +0.00825 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02215 | +0.01108 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02082 | +0.01040 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01586 | +0.00808 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02487 | +0.01104 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01676 | +0.00700 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12292 | +0.01381 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0848 | – | backward_elimination 0.1929, best_party 0.0798, cost_aware 0.2474, diversity_selection 0.1347, dynamic_selection 0.3136, equal_weights 0.4509, exhaustive_selection 0.1639, forward_selection 0.3146, learned_weights 0.3035, stacking 0.3219, threshold 0.2377, top_k 0.2430 | 22609920 | – |
| 2 | – | – | 0.0308 | 0.1333 | – | 4046848 | – |
| 3 | – | – | 1.7833 | 0.3236 | – | – | – |
| 4 | – | – | 1.6072 | 0.2897 | – | – | – |
| 5 | – | – | 0.0325 | 0.0869 | – | 5541888 | – |
| 6 | – | – | 1.9823 | 0.5280 | – | – | – |
| 7 | – | – | 0.9618 | – | backward_elimination 0.3990, best_party 0.0631, cost_aware 0.0903, diversity_selection 0.1486, dynamic_selection 0.4589, equal_weights 0.3995, exhaustive_selection 0.1857, forward_selection 0.1314, learned_weights 0.4405, stacking 0.3547, threshold 0.1721, top_k 0.3870 | 24219648 | – |
| 8 | – | – | 1.0516 | – | backward_elimination 0.3211, best_party 0.0951, cost_aware 0.0708, diversity_selection 0.1756, dynamic_selection 0.5816, equal_weights 0.4008, exhaustive_selection 0.2825, forward_selection 0.1352, learned_weights 0.3861, stacking 0.3256, threshold 0.2879, top_k 0.4413 | 25735168 | – |
| 9 | – | – | 0.0280 | 0.0922 | – | 5525504 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
