# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33348 | 0.57401 |
| 1 | otto-group | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45410 | 0.67073 |
| 1 | otto-group | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.43339 | 0.66322 |
| 1 | otto-group | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45235 | 0.67017 |
| 1 | otto-group | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.43250 | 0.64827 |
| 1 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57362 | 0.70750 |
| 1 | otto-group | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39157 | 0.62524 |
| 1 | otto-group | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45235 | 0.67017 |
| 2 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 3 | otto-group | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48214 | 0.67356 |
| 3 | otto-group | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37802 | 0.56577 |
| 3 | otto-group | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48214 | 0.67356 |
| 3 | otto-group | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48214 | 0.67356 |
| 3 | otto-group | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50050 | 0.69966 |
| 3 | otto-group | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46695 | 0.68560 |
| 3 | otto-group | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48214 | 0.67356 |
| 3 | otto-group | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48214 | 0.67356 |
| 3 | otto-group | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45913 | 0.68609 |
| 3 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60807 | 0.73756 |
| 3 | otto-group | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37802 | 0.56577 |
| 3 | otto-group | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47820 | 0.68851 |
| 4 | otto-group | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20503 | 0.50234 |
| 5 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 6 | otto-group | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29931 | 0.57563 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23676 | 0.48707 |
| 9 | otto-group | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |
| 9 | otto-group | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |
| 9 | otto-group | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |
| 9 | otto-group | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |
| 9 | otto-group | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27250 | 0.58848 |
| 9 | otto-group | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24539 | 0.58145 |
| 9 | otto-group | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |
| 9 | otto-group | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |
| 9 | otto-group | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28067 | 0.58791 |
| 9 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52997 | 0.69037 |
| 9 | otto-group | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |
| 9 | otto-group | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29898 | 0.54452 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.40642 | +0.40966 |
| 1 | best_party | 7 | paired | +0.28755 | +0.31351 |
| 1 | cost_aware | 7 | paired | +0.40642 | +0.40966 |
| 1 | diversity_selection | 7 | paired | +0.40642 | +0.40966 |
| 1 | dynamic_selection | 7 | paired | +0.40817 | +0.41023 |
| 1 | equal_weights | 7 | paired | +0.38747 | +0.40271 |
| 1 | exhaustive_selection | 7 | paired | +0.40642 | +0.40966 |
| 1 | forward_selection | 7 | paired | +0.40642 | +0.40966 |
| 1 | learned_weights | 7 | paired | +0.38657 | +0.38777 |
| 1 | stacking | 7 | paired | +0.52769 | +0.44699 |
| 1 | threshold | 7 | paired | +0.34564 | +0.36474 |
| 1 | top_k | 7 | paired | +0.40642 | +0.40966 |
| 3 | backward_elimination | 5 | paired | -0.03650 | -0.03491 |
| 3 | best_party | 5 | paired | -0.14061 | -0.14270 |
| 3 | cost_aware | 5 | paired | -0.03650 | -0.03491 |
| 3 | diversity_selection | 5 | paired | -0.03650 | -0.03491 |
| 3 | dynamic_selection | 5 | paired | -0.01813 | -0.00881 |
| 3 | equal_weights | 5 | paired | -0.05169 | -0.02287 |
| 3 | exhaustive_selection | 5 | paired | -0.03650 | -0.03491 |
| 3 | forward_selection | 5 | paired | -0.03650 | -0.03491 |
| 3 | learned_weights | 5 | paired | -0.05951 | -0.02238 |
| 3 | stacking | 5 | paired | +0.08943 | +0.02909 |
| 3 | threshold | 5 | paired | -0.14061 | -0.14270 |
| 3 | top_k | 5 | paired | -0.04043 | -0.01996 |
| 4 | – | 2 | paired | -0.26051 | -0.18043 |
| 6 | – | 5 | paired | -0.21932 | -0.13284 |
| 8 | – | 7 | paired | +0.19083 | +0.22657 |
| 9 | backward_elimination | 2 | paired | -0.16656 | -0.13825 |
| 9 | best_party | 2 | paired | -0.16656 | -0.13825 |
| 9 | cost_aware | 2 | paired | -0.16656 | -0.13825 |
| 9 | diversity_selection | 2 | paired | -0.16656 | -0.13825 |
| 9 | dynamic_selection | 2 | paired | -0.19304 | -0.09430 |
| 9 | equal_weights | 2 | paired | -0.22016 | -0.10133 |
| 9 | exhaustive_selection | 2 | paired | -0.16656 | -0.13825 |
| 9 | forward_selection | 2 | paired | -0.16656 | -0.13825 |
| 9 | learned_weights | 2 | paired | -0.18487 | -0.09486 |
| 9 | stacking | 2 | paired | +0.06443 | +0.00760 |
| 9 | threshold | 2 | paired | -0.16656 | -0.13825 |
| 9 | top_k | 2 | paired | -0.16656 | -0.13825 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03854 | +0.09284 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06567 | +0.10238 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04740 | +0.09017 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06779 | +0.07884 |
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01282 | +0.02793 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06648 | +0.08382 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.22718 | +0.16123 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09633 | -0.02890 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00654 | +0.01085 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 366.3149 | – | backward_elimination 0.1536, best_party 0.0528, cost_aware 0.2683, diversity_selection 0.1817, dynamic_selection 0.1878, equal_weights 0.1937, exhaustive_selection 0.2354, forward_selection 0.2019, learned_weights 0.4261, stacking 0.3921, threshold 0.1203, top_k 0.1865 | 11055104 | – |
| 2 | – | – | 91.4620 | 0.2685 | – | – | – |
| 3 | – | – | 279.2672 | – | backward_elimination 0.1769, best_party 0.0661, cost_aware 0.1800, diversity_selection 0.1864, dynamic_selection 0.3411, equal_weights 0.2506, exhaustive_selection 0.1887, forward_selection 0.1983, learned_weights 0.2370, stacking 0.1654, threshold 0.0573, top_k 0.3115 | 10801152 | – |
| 4 | – | – | 0.0429 | 0.1579 | – | 1404928 | – |
| 5 | – | – | 79.5881 | 0.1397 | – | – | – |
| 6 | – | – | 0.0495 | 0.1101 | – | 1454080 | – |
| 7 | – | – | 2.2592 | 0.2119 | – | – | – |
| 8 | – | – | 0.0408 | 0.1745 | – | 1851392 | – |
| 9 | – | – | 346.9116 | – | backward_elimination 0.0386, best_party 0.0405, cost_aware 0.0648, diversity_selection 0.0607, dynamic_selection 0.4140, equal_weights 0.1593, exhaustive_selection 0.0391, forward_selection 0.0986, learned_weights 0.4977, stacking 0.4908, threshold 0.0954, top_k 0.0926 | 12058624 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
