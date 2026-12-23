# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70831 | 0.71001 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85640 | 0.86490 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86502 | 0.87443 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86502 | 0.87443 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85640 | 0.86490 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87730 | 0.88805 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86159 | 0.87110 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85640 | 0.86490 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85640 | 0.86490 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86515 | 0.87458 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87334 | 0.88301 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87874 | 0.88971 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.86159 | 0.87110 |
| 3 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 4 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 5 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.40498 | 0.68062 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89427 | 0.90281 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87999 | 0.88890 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87999 | 0.88890 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89427 | 0.90281 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89066 | 0.89914 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89427 | 0.90281 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89427 | 0.90281 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89427 | 0.90281 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88271 | 0.89149 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89331 | 0.90183 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88975 | 0.89819 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89427 | 0.90281 |
| 7 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88170 | 0.89180 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87944 | 0.88936 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.88838 | 0.89905 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87934 | 0.88925 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87444 | 0.88403 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.16863 | -0.17549 |
| 2 | backward_elimination | 7 | paired | -0.02054 | -0.02059 |
| 2 | best_party | 7 | paired | -0.01192 | -0.01106 |
| 2 | cost_aware | 7 | paired | -0.01192 | -0.01106 |
| 2 | diversity_selection | 7 | paired | -0.02054 | -0.02059 |
| 2 | dynamic_selection | 7 | paired | +0.00036 | +0.00256 |
| 2 | equal_weights | 7 | paired | -0.01535 | -0.01439 |
| 2 | exhaustive_selection | 7 | paired | -0.02054 | -0.02059 |
| 2 | forward_selection | 7 | paired | -0.02054 | -0.02059 |
| 2 | learned_weights | 7 | paired | -0.01179 | -0.01091 |
| 2 | stacking | 7 | paired | -0.00360 | -0.00249 |
| 2 | threshold | 7 | paired | +0.00180 | +0.00421 |
| 2 | top_k | 7 | paired | -0.01535 | -0.01439 |
| 4 | – | 9 | paired | +0.00141 | +0.00258 |
| 5 | – | 3 | paired | -0.47443 | -0.20738 |
| 6 | backward_elimination | 3 | paired | +0.01486 | +0.01481 |
| 6 | best_party | 3 | paired | +0.00057 | +0.00090 |
| 6 | cost_aware | 3 | paired | +0.00057 | +0.00090 |
| 6 | diversity_selection | 3 | paired | +0.01486 | +0.01481 |
| 6 | dynamic_selection | 3 | paired | +0.01125 | +0.01114 |
| 6 | equal_weights | 3 | paired | +0.01486 | +0.01481 |
| 6 | exhaustive_selection | 3 | paired | +0.01486 | +0.01481 |
| 6 | forward_selection | 3 | paired | +0.01486 | +0.01481 |
| 6 | learned_weights | 3 | paired | +0.00329 | +0.00348 |
| 6 | stacking | 3 | paired | +0.01389 | +0.01382 |
| 6 | threshold | 3 | paired | +0.01034 | +0.01019 |
| 6 | top_k | 3 | paired | +0.01486 | +0.01481 |
| 8 | backward_elimination | 9 | paired | +0.00141 | +0.00258 |
| 8 | best_party | 9 | paired | +0.00141 | +0.00258 |
| 8 | cost_aware | 9 | paired | +0.00141 | +0.00258 |
| 8 | diversity_selection | 9 | paired | +0.00867 | +0.01035 |
| 8 | dynamic_selection | 9 | paired | +0.00641 | +0.00792 |
| 8 | equal_weights | 9 | paired | +0.01534 | +0.01760 |
| 8 | exhaustive_selection | 9 | paired | +0.00141 | +0.00258 |
| 8 | forward_selection | 9 | paired | +0.00141 | +0.00258 |
| 8 | learned_weights | 9 | paired | +0.00141 | +0.00258 |
| 8 | stacking | 9 | paired | +0.00630 | +0.00780 |
| 8 | threshold | 9 | paired | +0.00141 | +0.00258 |
| 8 | top_k | 9 | paired | +0.00141 | +0.00258 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00553 | +0.00638 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00143 | -0.00107 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00031 | +0.00100 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00143 | -0.00107 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00495 | +0.00600 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00332 | -0.00253 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00143 | -0.00107 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00099 | +0.00152 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00452 | +0.00566 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00236 | -0.00162 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00332 | -0.00253 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.21389 | -0.12676 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00601 | +0.00720 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0359 | 1.0085 | – | 3858432 | – |
| 2 | – | – | 380.6213 | – | backward_elimination 2.6748, best_party 1.0762, cost_aware 1.4500, diversity_selection 1.8478, dynamic_selection 1.9150, equal_weights 2.7977, exhaustive_selection 1.9626, forward_selection 2.2631, learned_weights 2.8657, stacking 3.4481, threshold 2.3777, top_k 2.6662 | 24182784 | – |
| 3 | – | – | 172.3923 | 2.2343 | – | – | – |
| 4 | – | – | 0.0451 | 1.3940 | – | 2859008 | – |
| 5 | – | – | 0.0364 | 0.9574 | – | 3461120 | – |
| 6 | – | – | 247.1885 | – | backward_elimination 4.2559, best_party 1.2207, cost_aware 1.3393, diversity_selection 2.7040, dynamic_selection 2.5020, equal_weights 3.3848, exhaustive_selection 2.9559, forward_selection 2.7798, learned_weights 2.6854, stacking 3.5779, threshold 2.3058, top_k 3.0335 | 22560768 | – |
| 7 | – | – | 166.6534 | 2.8811 | – | – | – |
| 8 | – | – | 168.1756 | – | backward_elimination 1.8584, best_party 1.1362, cost_aware 1.4820, diversity_selection 2.8233, dynamic_selection 2.4596, equal_weights 3.2645, exhaustive_selection 1.6476, forward_selection 1.7351, learned_weights 2.2660, stacking 2.8806, threshold 1.4284, top_k 2.0067 | 25980928 | – |
| 9 | – | – | 160.5926 | 1.9991 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
