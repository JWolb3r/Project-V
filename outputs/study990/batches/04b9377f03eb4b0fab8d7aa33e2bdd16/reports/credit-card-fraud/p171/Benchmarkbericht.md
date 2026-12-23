# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85552 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85552 | 0.99925 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77864 | 0.99919 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84943 | 0.99935 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89989 | 0.99954 |
| 2 | credit-card-fraud | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85552 | 0.99925 |
| 3 | credit-card-fraud | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70221 | 0.99840 |
| 4 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 5 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73447 | 0.99909 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83019 | 0.99933 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90447 | 0.99956 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86871 | 0.99944 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86493 | 0.99940 |
| 7 | credit-card-fraud | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 8 | credit-card-fraud | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85468 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61736 | 0.99886 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85468 | 0.99937 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |
| 9 | credit-card-fraud | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86412 | 0.99933 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.04276 | -0.00011 |
| 1 | best_party | 6 | paired | -0.05151 | -0.00030 |
| 1 | cost_aware | 6 | paired | -0.05151 | -0.00030 |
| 1 | diversity_selection | 6 | paired | -0.00714 | +0.00000 |
| 1 | dynamic_selection | 6 | paired | -0.12838 | -0.00035 |
| 1 | equal_weights | 6 | paired | -0.05936 | -0.00016 |
| 1 | exhaustive_selection | 6 | paired | -0.00714 | +0.00000 |
| 1 | forward_selection | 6 | paired | -0.00714 | +0.00000 |
| 1 | learned_weights | 6 | paired | -0.05760 | -0.00019 |
| 1 | stacking | 6 | paired | -0.02191 | -0.00004 |
| 1 | threshold | 6 | paired | -0.00714 | +0.00000 |
| 1 | top_k | 6 | paired | -0.00714 | +0.00000 |
| 2 | – | 6 | paired | -0.05151 | -0.00030 |
| 3 | – | 5 | paired | -0.20244 | -0.00118 |
| 7 | backward_elimination | 5 | paired | -0.00019 | -0.00002 |
| 7 | best_party | 5 | paired | -0.01547 | -0.00009 |
| 7 | cost_aware | 5 | paired | -0.01547 | -0.00009 |
| 7 | diversity_selection | 5 | paired | -0.01547 | -0.00009 |
| 7 | dynamic_selection | 5 | paired | -0.17019 | -0.00049 |
| 7 | equal_weights | 5 | paired | -0.07447 | -0.00025 |
| 7 | exhaustive_selection | 5 | paired | -0.00019 | -0.00002 |
| 7 | forward_selection | 5 | paired | -0.01547 | -0.00009 |
| 7 | learned_weights | 5 | paired | -0.01547 | -0.00009 |
| 7 | stacking | 5 | paired | -0.03594 | -0.00014 |
| 7 | threshold | 5 | paired | -0.03973 | -0.00018 |
| 7 | top_k | 5 | paired | -0.01547 | -0.00009 |
| 8 | – | 4 | paired | -0.01983 | -0.00005 |
| 9 | backward_elimination | 4 | paired | -0.02927 | -0.00002 |
| 9 | best_party | 4 | paired | -0.01983 | -0.00005 |
| 9 | cost_aware | 4 | paired | -0.01983 | -0.00005 |
| 9 | diversity_selection | 4 | paired | -0.01983 | -0.00005 |
| 9 | dynamic_selection | 4 | paired | -0.26659 | -0.00053 |
| 9 | equal_weights | 4 | paired | -0.09169 | -0.00016 |
| 9 | exhaustive_selection | 4 | paired | -0.02927 | -0.00002 |
| 9 | forward_selection | 4 | paired | -0.01983 | -0.00005 |
| 9 | learned_weights | 4 | paired | -0.01983 | -0.00005 |
| 9 | stacking | 4 | paired | -0.04498 | -0.00004 |
| 9 | threshold | 4 | paired | -0.01983 | -0.00005 |
| 9 | top_k | 4 | paired | -0.01983 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02223 | -0.00008 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09126 | -0.00051 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02407 | -0.00005 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07517 | -0.00019 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03428 | -0.00007 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02894 | -0.00015 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01220 | -0.00001 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03097 | -0.00011 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02894 | -0.00015 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18839 | -0.00046 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01415 | -0.00005 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01415 | -0.00005 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01415 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 865.6342 | – | backward_elimination 0.2595, best_party 0.0989, cost_aware 0.0938, diversity_selection 0.1568, dynamic_selection 0.4249, equal_weights 0.4229, exhaustive_selection 0.1494, forward_selection 0.1787, learned_weights 0.4342, stacking 0.4211, threshold 0.1927, top_k 0.1676 | 9773056 | – |
| 2 | – | – | 0.0475 | 0.2561 | – | 6508544 | – |
| 3 | – | – | 0.0433 | 0.2546 | – | 8093696 | – |
| 4 | – | – | 9.3852 | 0.2018 | – | – | – |
| 5 | – | – | 16.0891 | 0.2419 | – | – | – |
| 6 | – | – | 40.6991 | 0.2455 | – | – | – |
| 7 | – | – | 522.6697 | – | backward_elimination 0.2409, best_party 0.0817, cost_aware 0.0724, diversity_selection 0.0967, dynamic_selection 0.4523, equal_weights 0.4325, exhaustive_selection 0.2587, forward_selection 0.0899, learned_weights 0.4269, stacking 0.4525, threshold 0.1694, top_k 0.0842 | 9572352 | – |
| 8 | – | – | 0.0234 | 0.1955 | – | 6520832 | – |
| 9 | – | – | 626.5323 | – | backward_elimination 0.2660, best_party 0.0735, cost_aware 0.0947, diversity_selection 0.0915, dynamic_selection 0.4301, equal_weights 0.4231, exhaustive_selection 0.3035, forward_selection 0.0922, learned_weights 0.5101, stacking 0.4672, threshold 0.0911, top_k 0.0728 | 9289728 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
