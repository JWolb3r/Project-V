# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78169 | 0.97094 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78179 | 0.97088 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78179 | 0.97088 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78169 | 0.97094 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79383 | 0.97569 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78370 | 0.97013 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78169 | 0.97094 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78169 | 0.97094 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78359 | 0.97069 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78370 | 0.97013 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78169 | 0.97094 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77688 | 0.97100 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78571 | 0.97100 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78571 | 0.97100 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77688 | 0.97100 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79399 | 0.97706 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78379 | 0.97031 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77688 | 0.97100 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77688 | 0.97100 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78294 | 0.97181 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78379 | 0.97031 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77688 | 0.97100 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.76071 | 0.96344 |
| 5 | scania-aps-failure | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.76097 | 0.96400 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.75563 | 0.96531 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79031 | 0.97250 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78312 | 0.97075 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78312 | 0.97075 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79031 | 0.97250 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79597 | 0.97688 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78723 | 0.97175 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79031 | 0.97250 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79031 | 0.97250 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78800 | 0.97200 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78723 | 0.97175 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79031 | 0.97250 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.02009 | +0.00706 |
| 1 | best_party | 9 | paired | +0.02019 | +0.00700 |
| 1 | cost_aware | 9 | paired | +0.02019 | +0.00700 |
| 1 | diversity_selection | 9 | paired | +0.02009 | +0.00706 |
| 1 | dynamic_selection | 9 | paired | +0.03224 | +0.01181 |
| 1 | equal_weights | 9 | paired | +0.02211 | +0.00625 |
| 1 | exhaustive_selection | 9 | paired | +0.02009 | +0.00706 |
| 1 | forward_selection | 9 | paired | +0.02009 | +0.00706 |
| 1 | learned_weights | 9 | paired | +0.02199 | +0.00681 |
| 1 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 1 | threshold | 9 | paired | +0.02211 | +0.00625 |
| 1 | top_k | 9 | paired | +0.02009 | +0.00706 |
| 2 | backward_elimination | 3 | paired | +0.01436 | +0.00687 |
| 2 | best_party | 3 | paired | +0.02319 | +0.00687 |
| 2 | cost_aware | 3 | paired | +0.02319 | +0.00687 |
| 2 | diversity_selection | 3 | paired | +0.01436 | +0.00687 |
| 2 | dynamic_selection | 3 | paired | +0.03146 | +0.01294 |
| 2 | equal_weights | 3 | paired | +0.02126 | +0.00619 |
| 2 | exhaustive_selection | 3 | paired | +0.01436 | +0.00687 |
| 2 | forward_selection | 3 | paired | +0.01436 | +0.00687 |
| 2 | learned_weights | 3 | paired | +0.02042 | +0.00769 |
| 2 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 2 | threshold | 3 | paired | +0.02126 | +0.00619 |
| 2 | top_k | 3 | paired | +0.01436 | +0.00687 |
| 4 | – | 3 | paired | -0.00182 | -0.00069 |
| 5 | – | 9 | paired | -0.00063 | +0.00012 |
| 7 | – | 6 | paired | -0.01174 | -0.00019 |
| 8 | backward_elimination | 6 | paired | +0.02294 | +0.00700 |
| 8 | best_party | 6 | paired | +0.01575 | +0.00525 |
| 8 | cost_aware | 6 | paired | +0.01575 | +0.00525 |
| 8 | diversity_selection | 6 | paired | +0.02294 | +0.00700 |
| 8 | dynamic_selection | 6 | paired | +0.02861 | +0.01138 |
| 8 | equal_weights | 6 | paired | +0.01987 | +0.00625 |
| 8 | exhaustive_selection | 6 | paired | +0.02294 | +0.00700 |
| 8 | forward_selection | 6 | paired | +0.02294 | +0.00700 |
| 8 | learned_weights | 6 | paired | +0.02063 | +0.00650 |
| 8 | stacking | 6 | paired | -0.27330 | +0.01106 |
| 8 | threshold | 6 | paired | +0.01987 | +0.00625 |
| 8 | top_k | 6 | paired | +0.02294 | +0.00700 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03077 | +0.01204 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02108 | +0.00623 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02101 | +0.00700 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01971 | +0.00637 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00473 | -0.00025 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01913 | +0.00698 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01971 | +0.00637 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02108 | +0.00623 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9730 | – | backward_elimination 0.1810, best_party 0.0651, cost_aware 0.0595, diversity_selection 0.1618, dynamic_selection 0.3705, equal_weights 0.3338, exhaustive_selection 0.2188, forward_selection 0.2139, learned_weights 0.3958, stacking 0.3207, threshold 0.3532, top_k 0.1632 | 24272896 | – |
| 2 | – | – | 0.8838 | – | backward_elimination 0.1087, best_party 0.0639, cost_aware 0.0775, diversity_selection 0.1108, dynamic_selection 0.2981, equal_weights 0.3641, exhaustive_selection 0.1052, forward_selection 0.2167, learned_weights 0.3858, stacking 0.3783, threshold 0.4074, top_k 0.1611 | 25112576 | – |
| 3 | – | – | 1.7266 | 0.3638 | – | – | – |
| 4 | – | – | 0.0325 | 0.1212 | – | 4235264 | – |
| 5 | – | – | 0.0278 | 0.1107 | – | 4820992 | – |
| 6 | – | – | 1.7140 | 0.4655 | – | – | – |
| 7 | – | – | 0.0625 | 0.1088 | – | 4677632 | – |
| 8 | – | – | 0.9443 | – | backward_elimination 0.1953, best_party 0.0738, cost_aware 0.0684, diversity_selection 0.1699, dynamic_selection 0.3338, equal_weights 0.3788, exhaustive_selection 0.1744, forward_selection 0.2525, learned_weights 0.3906, stacking 0.3477, threshold 0.4325, top_k 0.2403 | 24764416 | – |
| 9 | – | – | 1.6389 | 0.4196 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
