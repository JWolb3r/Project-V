# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48425 | 0.91730 |
| 3 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 4 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48425 | 0.91730 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48356 | 0.91812 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48356 | 0.91812 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48356 | 0.91812 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48356 | 0.91812 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48356 | 0.91812 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48745 | 0.91870 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48356 | 0.91812 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48529 | 0.91864 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48355 | 0.91867 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49599 | 0.91682 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49599 | 0.91682 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49599 | 0.91682 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49599 | 0.91682 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49599 | 0.91682 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49638 | 0.91917 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49599 | 0.91682 |
| 9 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47917 | 0.91926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02380 | -0.00013 |
| 3 | – | 4 | paired | -0.02412 | +0.00272 |
| 5 | backward_elimination | 1 | paired | -0.02380 | -0.00013 |
| 5 | best_party | 1 | paired | -0.02449 | +0.00068 |
| 5 | cost_aware | 1 | paired | -0.02449 | +0.00068 |
| 5 | diversity_selection | 1 | paired | -0.02449 | +0.00068 |
| 5 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 5 | equal_weights | 1 | paired | -0.02908 | +0.00184 |
| 5 | exhaustive_selection | 1 | paired | -0.02449 | +0.00068 |
| 5 | forward_selection | 1 | paired | -0.02449 | +0.00068 |
| 5 | learned_weights | 1 | paired | -0.02908 | +0.00184 |
| 5 | stacking | 1 | paired | -0.02061 | +0.00127 |
| 5 | threshold | 1 | paired | -0.02908 | +0.00184 |
| 5 | top_k | 1 | paired | -0.02449 | +0.00068 |
| 6 | backward_elimination | 4 | paired | -0.02412 | +0.00272 |
| 6 | best_party | 4 | paired | -0.02412 | +0.00272 |
| 6 | cost_aware | 4 | paired | -0.02412 | +0.00272 |
| 6 | diversity_selection | 4 | paired | -0.02412 | +0.00272 |
| 6 | dynamic_selection | 4 | paired | -0.02870 | +0.00332 |
| 6 | equal_weights | 4 | paired | -0.02870 | +0.00332 |
| 6 | exhaustive_selection | 4 | paired | -0.02412 | +0.00272 |
| 6 | forward_selection | 4 | paired | -0.02412 | +0.00272 |
| 6 | learned_weights | 4 | paired | -0.02870 | +0.00332 |
| 6 | stacking | 4 | paired | -0.02238 | +0.00268 |
| 6 | threshold | 4 | paired | -0.02870 | +0.00332 |
| 6 | top_k | 4 | paired | -0.02412 | +0.00272 |
| 8 | backward_elimination | 7 | paired | -0.02708 | +0.00107 |
| 8 | best_party | 7 | paired | -0.01006 | -0.00138 |
| 8 | cost_aware | 7 | paired | -0.01006 | -0.00138 |
| 8 | diversity_selection | 7 | paired | -0.01006 | -0.00138 |
| 8 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 8 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 8 | exhaustive_selection | 7 | paired | -0.01006 | -0.00138 |
| 8 | forward_selection | 7 | paired | -0.01006 | -0.00138 |
| 8 | learned_weights | 7 | paired | -0.02708 | +0.00107 |
| 8 | stacking | 7 | paired | -0.00967 | +0.00098 |
| 8 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 8 | top_k | 7 | paired | -0.01006 | -0.00138 |
| 9 | – | 7 | paired | -0.02689 | +0.00106 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01956 | +0.00067 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01956 | +0.00067 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01956 | +0.00067 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01956 | +0.00067 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01956 | +0.00067 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01755 | +0.00164 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02494 | +0.00121 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01956 | +0.00067 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02500 | +0.00122 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 488.6382 | 1.5437 | – | – | – |
| 2 | – | – | 0.2093 | 0.8759 | – | 9953280 | – |
| 3 | – | – | 0.1107 | 0.6991 | – | 5742592 | – |
| 4 | – | – | 525.7067 | 1.3221 | – | – | – |
| 5 | – | – | 1202.4709 | – | backward_elimination 0.8944, best_party 0.5962, cost_aware 0.3762, diversity_selection 0.6922, dynamic_selection 3.3976, equal_weights 1.9794, exhaustive_selection 0.4429, forward_selection 0.6584, learned_weights 2.8980, stacking 2.3740, threshold 2.2261, top_k 0.6151 | 23744512 | – |
| 6 | – | – | 1150.7766 | – | backward_elimination 0.6884, best_party 0.8172, cost_aware 0.4146, diversity_selection 0.3587, dynamic_selection 3.4256, equal_weights 2.2436, exhaustive_selection 0.8293, forward_selection 0.5344, learned_weights 3.2333, stacking 3.2834, threshold 2.5921, top_k 0.9420 | 35966976 | – |
| 7 | – | – | 573.0002 | 2.1680 | – | – | – |
| 8 | – | – | 1178.9429 | – | backward_elimination 0.6242, best_party 0.5036, cost_aware 0.3918, diversity_selection 0.9101, dynamic_selection 2.4385, equal_weights 2.4640, exhaustive_selection 0.8097, forward_selection 0.5156, learned_weights 3.3822, stacking 3.2214, threshold 3.3917, top_k 0.9242 | 35528704 | – |
| 9 | – | – | 0.1160 | 0.9028 | – | 7450624 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
