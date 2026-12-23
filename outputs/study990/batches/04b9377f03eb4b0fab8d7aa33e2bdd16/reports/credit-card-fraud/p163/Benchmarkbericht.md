# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68453 | 0.99898 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89247 | 0.99949 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88623 | 0.99947 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87385 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89013 | 0.99953 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 3 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 5 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84570 | 0.99914 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84570 | 0.99914 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58507 | 0.99881 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 7 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88115 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84570 | 0.99914 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.01180 | -0.00002 |
| 1 | best_party | 8 | paired | -0.02588 | -0.00012 |
| 1 | cost_aware | 8 | paired | -0.01180 | -0.00002 |
| 1 | diversity_selection | 8 | paired | -0.01180 | -0.00002 |
| 1 | dynamic_selection | 8 | paired | -0.40736 | -0.00086 |
| 1 | equal_weights | 8 | paired | -0.22250 | -0.00056 |
| 1 | exhaustive_selection | 8 | paired | -0.01180 | -0.00002 |
| 1 | forward_selection | 8 | paired | -0.01180 | -0.00002 |
| 1 | learned_weights | 8 | paired | -0.01456 | -0.00005 |
| 1 | stacking | 8 | paired | -0.02080 | -0.00007 |
| 1 | threshold | 8 | paired | -0.02588 | -0.00012 |
| 1 | top_k | 8 | paired | -0.03318 | -0.00009 |
| 3 | backward_elimination | 2 | paired | -0.00280 | +0.00004 |
| 3 | best_party | 2 | paired | -0.00280 | +0.00004 |
| 3 | cost_aware | 2 | paired | -0.00280 | +0.00004 |
| 3 | diversity_selection | 2 | paired | -0.00280 | +0.00004 |
| 3 | dynamic_selection | 2 | paired | -0.11946 | -0.00023 |
| 3 | equal_weights | 2 | paired | -0.00908 | +0.00009 |
| 3 | exhaustive_selection | 2 | paired | -0.00280 | +0.00004 |
| 3 | forward_selection | 2 | paired | -0.00280 | +0.00004 |
| 3 | learned_weights | 2 | paired | +0.00617 | +0.00014 |
| 3 | stacking | 2 | paired | -0.00908 | +0.00009 |
| 3 | threshold | 2 | paired | +0.01109 | +0.00016 |
| 3 | top_k | 2 | paired | -0.00280 | +0.00004 |
| 4 | – | 8 | paired | -0.02588 | -0.00012 |
| 6 | backward_elimination | 5 | paired | -0.04887 | -0.00018 |
| 6 | best_party | 5 | paired | -0.05896 | -0.00044 |
| 6 | cost_aware | 5 | paired | -0.05896 | -0.00044 |
| 6 | diversity_selection | 5 | paired | -0.04887 | -0.00018 |
| 6 | dynamic_selection | 5 | paired | -0.31959 | -0.00077 |
| 6 | equal_weights | 5 | paired | -0.04887 | -0.00018 |
| 6 | exhaustive_selection | 5 | paired | -0.04887 | -0.00018 |
| 6 | forward_selection | 5 | paired | -0.04887 | -0.00018 |
| 6 | learned_weights | 5 | paired | -0.04887 | -0.00018 |
| 6 | stacking | 5 | paired | -0.04887 | -0.00018 |
| 6 | threshold | 5 | paired | -0.04887 | -0.00018 |
| 6 | top_k | 5 | paired | -0.04887 | -0.00018 |
| 7 | – | 2 | paired | -0.00280 | +0.00004 |
| 9 | – | 5 | paired | -0.05896 | -0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02921 | -0.00018 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02122 | -0.00005 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.28213 | -0.00062 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02116 | -0.00005 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09349 | -0.00022 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02921 | -0.00018 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | -0.00008 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01909 | -0.00003 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02452 | -0.00014 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02625 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 442.5375 | – | backward_elimination 0.2078, best_party 0.1118, cost_aware 0.2004, diversity_selection 0.2073, dynamic_selection 0.2776, equal_weights 0.3122, exhaustive_selection 0.1745, forward_selection 0.2002, learned_weights 0.3249, stacking 0.3158, threshold 0.0810, top_k 0.1691 | 9830400 | – |
| 2 | – | – | 11.7834 | 0.1888 | – | – | – |
| 3 | – | – | 296.3177 | – | backward_elimination 0.0883, best_party 0.0802, cost_aware 0.1005, diversity_selection 0.0989, dynamic_selection 0.2899, equal_weights 0.2882, exhaustive_selection 0.1620, forward_selection 0.1146, learned_weights 0.2459, stacking 0.2678, threshold 0.1668, top_k 0.0962 | 9383936 | – |
| 4 | – | – | 0.0346 | 0.1828 | – | 7983104 | – |
| 5 | – | – | 16.3068 | 0.2654 | – | – | – |
| 6 | – | – | 474.5580 | – | backward_elimination 0.3027, best_party 0.1182, cost_aware 0.0843, diversity_selection 0.2398, dynamic_selection 0.2521, equal_weights 0.3127, exhaustive_selection 0.2341, forward_selection 0.2930, learned_weights 0.2700, stacking 0.2947, threshold 0.2022, top_k 0.3702 | 10141696 | – |
| 7 | – | – | 0.0365 | 0.2308 | – | 6676480 | – |
| 8 | – | – | 39.9514 | 0.2734 | – | – | – |
| 9 | – | – | 0.0403 | 0.2320 | – | 6696960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
