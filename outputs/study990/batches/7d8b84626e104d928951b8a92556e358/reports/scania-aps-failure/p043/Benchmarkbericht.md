# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78240 | 0.97144 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77258 | 0.96856 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77258 | 0.96856 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78240 | 0.97144 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.74425 | 0.97894 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78240 | 0.97144 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78240 | 0.97144 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78240 | 0.97144 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72963 | 0.97037 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.74314 | 0.97900 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78240 | 0.97144 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78240 | 0.97144 |
| 2 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70533 | 0.96088 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76422 | 0.97500 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77605 | 0.96894 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77605 | 0.96894 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76422 | 0.97500 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72417 | 0.97781 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77803 | 0.97081 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76422 | 0.97500 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76422 | 0.97500 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70518 | 0.97062 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72593 | 0.97825 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77803 | 0.97081 |
| 5 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76422 | 0.97500 |
| 6 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.74139 | 0.96213 |
| 7 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79203 | 0.97494 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79203 | 0.97494 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79203 | 0.97494 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79203 | 0.97494 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.75731 | 0.97856 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.78679 | 0.97231 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79203 | 0.97494 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79203 | 0.97494 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79180 | 0.97481 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79359 | 0.97406 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79203 | 0.97494 |
| 9 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.73263 | 0.95862 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.02080 | +0.00756 |
| 1 | best_party | 7 | paired | +0.01098 | +0.00469 |
| 1 | cost_aware | 7 | paired | +0.01098 | +0.00469 |
| 1 | diversity_selection | 7 | paired | +0.02080 | +0.00756 |
| 1 | dynamic_selection | 7 | paired | -0.01735 | +0.01506 |
| 1 | equal_weights | 7 | paired | +0.02080 | +0.00756 |
| 1 | exhaustive_selection | 7 | paired | +0.02080 | +0.00756 |
| 1 | forward_selection | 7 | paired | +0.02080 | +0.00756 |
| 1 | learned_weights | 7 | paired | -0.03197 | +0.00650 |
| 1 | stacking | 7 | paired | -0.01846 | +0.01512 |
| 1 | threshold | 7 | paired | +0.02080 | +0.00756 |
| 1 | top_k | 7 | paired | +0.02080 | +0.00756 |
| 2 | – | 4 | paired | -0.06204 | -0.00462 |
| 5 | backward_elimination | 3 | paired | +0.00169 | +0.01087 |
| 5 | best_party | 3 | paired | +0.01352 | +0.00481 |
| 5 | cost_aware | 3 | paired | +0.01352 | +0.00481 |
| 5 | diversity_selection | 3 | paired | +0.00169 | +0.01087 |
| 5 | dynamic_selection | 3 | paired | -0.03835 | +0.01369 |
| 5 | equal_weights | 3 | paired | +0.01550 | +0.00669 |
| 5 | exhaustive_selection | 3 | paired | +0.00169 | +0.01087 |
| 5 | forward_selection | 3 | paired | +0.00169 | +0.01087 |
| 5 | learned_weights | 3 | paired | -0.05735 | +0.00650 |
| 5 | stacking | 3 | paired | -0.03659 | +0.01412 |
| 5 | threshold | 3 | paired | +0.01550 | +0.00669 |
| 5 | top_k | 3 | paired | +0.00169 | +0.01087 |
| 6 | – | 7 | paired | -0.02021 | -0.00175 |
| 8 | backward_elimination | 4 | paired | +0.02466 | +0.00944 |
| 8 | best_party | 4 | paired | +0.02466 | +0.00944 |
| 8 | cost_aware | 4 | paired | +0.02466 | +0.00944 |
| 8 | diversity_selection | 4 | paired | +0.02466 | +0.00944 |
| 8 | dynamic_selection | 4 | paired | -0.01006 | +0.01306 |
| 8 | equal_weights | 4 | paired | +0.01942 | +0.00681 |
| 8 | exhaustive_selection | 4 | paired | +0.02466 | +0.00944 |
| 8 | forward_selection | 4 | paired | +0.02466 | +0.00944 |
| 8 | learned_weights | 4 | paired | +0.02443 | +0.00931 |
| 8 | stacking | 4 | paired | -0.27330 | +0.01106 |
| 8 | threshold | 4 | paired | +0.02622 | +0.00856 |
| 8 | top_k | 4 | paired | +0.02466 | +0.00944 |
| 9 | – | 3 | paired | -0.02989 | -0.00550 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01639 | +0.00631 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01639 | +0.00631 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02084 | +0.00760 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10945 | +0.01344 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02163 | +0.00744 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02192 | +0.01394 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01858 | +0.00702 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03738 | -0.00396 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01572 | +0.00929 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7898 | – | backward_elimination 0.3738, best_party 0.0931, cost_aware 0.1001, diversity_selection 0.4057, dynamic_selection 0.4543, equal_weights 0.4157, exhaustive_selection 0.3999, forward_selection 0.4921, learned_weights 0.3406, stacking 0.3915, threshold 0.4172, top_k 0.2812 | 22863872 | – |
| 2 | – | – | 0.0502 | 0.2979 | – | 4403200 | – |
| 3 | – | – | 1.4988 | 0.3616 | – | – | – |
| 4 | – | – | 1.7074 | 0.3647 | – | – | – |
| 5 | – | – | 0.8317 | – | backward_elimination 0.3228, best_party 0.0893, cost_aware 0.1066, diversity_selection 0.3599, dynamic_selection 0.2548, equal_weights 0.3234, exhaustive_selection 0.1645, forward_selection 0.2156, learned_weights 0.4242, stacking 0.4621, threshold 0.3092, top_k 0.2480 | 24895488 | – |
| 6 | – | – | 0.0685 | 0.1752 | – | 5070848 | – |
| 7 | – | – | 1.6427 | 0.5116 | – | – | – |
| 8 | – | – | 0.9291 | – | backward_elimination 0.1029, best_party 0.0960, cost_aware 0.0993, diversity_selection 0.0992, dynamic_selection 0.2906, equal_weights 0.5579, exhaustive_selection 0.1442, forward_selection 0.1462, learned_weights 0.4448, stacking 0.4393, threshold 0.4569, top_k 0.1151 | 23855104 | – |
| 9 | – | – | 0.0748 | 0.1524 | – | 3973120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
