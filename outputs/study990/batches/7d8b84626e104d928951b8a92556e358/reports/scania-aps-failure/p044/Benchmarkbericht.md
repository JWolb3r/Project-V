# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70533 | 0.96088 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76422 | 0.97500 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77605 | 0.96894 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77605 | 0.96894 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76422 | 0.97500 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72417 | 0.97781 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77803 | 0.97081 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76422 | 0.97500 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76422 | 0.97500 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70518 | 0.97062 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72593 | 0.97825 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77803 | 0.97081 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76422 | 0.97500 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.74139 | 0.96213 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73263 | 0.95862 |
| 7 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78240 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77258 | 0.96856 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77258 | 0.96856 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78240 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.74425 | 0.97894 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78240 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78240 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78240 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.72963 | 0.97037 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.74314 | 0.97900 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78240 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78240 | 0.97144 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79203 | 0.97494 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79203 | 0.97494 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79203 | 0.97494 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79203 | 0.97494 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.75731 | 0.97856 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78679 | 0.97231 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79203 | 0.97494 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79203 | 0.97494 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79180 | 0.97481 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79359 | 0.97406 |
| 9 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79203 | 0.97494 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.06204 | -0.00462 |
| 2 | backward_elimination | 3 | paired | +0.00169 | +0.01087 |
| 2 | best_party | 3 | paired | +0.01352 | +0.00481 |
| 2 | cost_aware | 3 | paired | +0.01352 | +0.00481 |
| 2 | diversity_selection | 3 | paired | +0.00169 | +0.01087 |
| 2 | dynamic_selection | 3 | paired | -0.03835 | +0.01369 |
| 2 | equal_weights | 3 | paired | +0.01550 | +0.00669 |
| 2 | exhaustive_selection | 3 | paired | +0.00169 | +0.01087 |
| 2 | forward_selection | 3 | paired | +0.00169 | +0.01087 |
| 2 | learned_weights | 3 | paired | -0.05735 | +0.00650 |
| 2 | stacking | 3 | paired | -0.03659 | +0.01412 |
| 2 | threshold | 3 | paired | +0.01550 | +0.00669 |
| 2 | top_k | 3 | paired | +0.00169 | +0.01087 |
| 4 | – | 7 | paired | -0.02021 | -0.00175 |
| 6 | – | 3 | paired | -0.02989 | -0.00550 |
| 8 | backward_elimination | 7 | paired | +0.02080 | +0.00756 |
| 8 | best_party | 7 | paired | +0.01098 | +0.00469 |
| 8 | cost_aware | 7 | paired | +0.01098 | +0.00469 |
| 8 | diversity_selection | 7 | paired | +0.02080 | +0.00756 |
| 8 | dynamic_selection | 7 | paired | -0.01735 | +0.01506 |
| 8 | equal_weights | 7 | paired | +0.02080 | +0.00756 |
| 8 | exhaustive_selection | 7 | paired | +0.02080 | +0.00756 |
| 8 | forward_selection | 7 | paired | +0.02080 | +0.00756 |
| 8 | learned_weights | 7 | paired | -0.03197 | +0.00650 |
| 8 | stacking | 7 | paired | -0.01846 | +0.01512 |
| 8 | threshold | 7 | paired | +0.02080 | +0.00756 |
| 8 | top_k | 7 | paired | +0.02080 | +0.00756 |
| 9 | backward_elimination | 5 | paired | +0.02466 | +0.00944 |
| 9 | best_party | 5 | paired | +0.02466 | +0.00944 |
| 9 | cost_aware | 5 | paired | +0.02466 | +0.00944 |
| 9 | diversity_selection | 5 | paired | +0.02466 | +0.00944 |
| 9 | dynamic_selection | 5 | paired | -0.01006 | +0.01306 |
| 9 | equal_weights | 5 | paired | +0.01942 | +0.00681 |
| 9 | exhaustive_selection | 5 | paired | +0.02466 | +0.00944 |
| 9 | forward_selection | 5 | paired | +0.02466 | +0.00944 |
| 9 | learned_weights | 5 | paired | +0.02443 | +0.00931 |
| 9 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 9 | threshold | 5 | paired | +0.02622 | +0.00856 |
| 9 | top_k | 5 | paired | +0.02466 | +0.00944 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03738 | -0.00396 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01858 | +0.00702 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01639 | +0.00631 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02163 | +0.00744 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10945 | +0.01344 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02192 | +0.01394 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02084 | +0.00760 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01639 | +0.00631 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0615 | 0.3438 | – | 4616192 | – |
| 2 | – | – | 0.7690 | – | backward_elimination 0.2872, best_party 0.1382, cost_aware 0.1268, diversity_selection 0.3077, dynamic_selection 0.4085, equal_weights 0.6086, exhaustive_selection 0.2614, forward_selection 0.2086, learned_weights 0.2864, stacking 0.3112, threshold 0.3288, top_k 0.2117 | 24236032 | – |
| 3 | – | – | 1.4560 | 0.3647 | – | – | – |
| 4 | – | – | 0.0500 | 0.1376 | – | 5951488 | – |
| 5 | – | – | 1.9815 | 0.5215 | – | – | – |
| 6 | – | – | 0.0430 | 0.1968 | – | 4444160 | – |
| 7 | – | – | 1.4628 | 0.5848 | – | – | – |
| 8 | – | – | 0.7846 | – | backward_elimination 0.2811, best_party 0.0868, cost_aware 0.0865, diversity_selection 0.4274, dynamic_selection 0.3493, equal_weights 0.3332, exhaustive_selection 0.3153, forward_selection 0.4600, learned_weights 0.3416, stacking 0.3165, threshold 0.4296, top_k 0.2898 | 23076864 | – |
| 9 | – | – | 0.8507 | – | backward_elimination 0.1092, best_party 0.0816, cost_aware 0.1056, diversity_selection 0.1165, dynamic_selection 0.4564, equal_weights 0.4397, exhaustive_selection 0.1320, forward_selection 0.1227, learned_weights 0.4236, stacking 0.4326, threshold 0.1966, top_k 0.1704 | 23019520 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
