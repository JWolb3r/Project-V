# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.13293 | 0.13331 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21298 | 0.21692 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11132 | 0.11315 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17116 | 0.17146 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17301 | 0.17337 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26387 | 0.27807 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.13134 | 0.13185 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.22822 | 0.23433 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 6 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11823 | 0.11946 |
| 7 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23098 | 0.23758 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23399 | 0.24170 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11233 | 0.11403 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19604 | 0.19810 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19801 | 0.20025 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.01014 | -0.00987 |
| 3 | backward_elimination | 4 | paired | +0.03809 | +0.03806 |
| 3 | best_party | 4 | paired | +0.03809 | +0.03806 |
| 3 | cost_aware | 4 | paired | +0.03809 | +0.03806 |
| 3 | diversity_selection | 4 | paired | +0.03809 | +0.03806 |
| 3 | dynamic_selection | 4 | paired | +0.07805 | +0.08161 |
| 3 | equal_weights | 4 | paired | -0.02361 | -0.02216 |
| 3 | exhaustive_selection | 4 | paired | +0.03809 | +0.03806 |
| 3 | forward_selection | 4 | paired | +0.03809 | +0.03806 |
| 3 | learned_weights | 4 | paired | +0.03624 | +0.03614 |
| 3 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 3 | threshold | 4 | paired | +0.03809 | +0.03806 |
| 3 | top_k | 4 | paired | +0.03809 | +0.03806 |
| 5 | backward_elimination | 1 | paired | +0.09368 | +0.10003 |
| 5 | best_party | 1 | paired | +0.09368 | +0.10003 |
| 5 | cost_aware | 1 | paired | +0.09368 | +0.10003 |
| 5 | diversity_selection | 1 | paired | +0.09368 | +0.10003 |
| 5 | dynamic_selection | 1 | paired | +0.12658 | +0.14051 |
| 5 | equal_weights | 1 | paired | -0.00596 | -0.00571 |
| 5 | exhaustive_selection | 1 | paired | +0.09368 | +0.10003 |
| 5 | forward_selection | 1 | paired | +0.09368 | +0.10003 |
| 5 | learned_weights | 1 | paired | +0.09092 | +0.09678 |
| 5 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 1 | paired | +0.09368 | +0.10003 |
| 5 | top_k | 1 | paired | +0.09368 | +0.10003 |
| 6 | – | 4 | paired | -0.01670 | -0.01585 |
| 7 | – | 1 | paired | +0.09368 | +0.10003 |
| 8 | backward_elimination | 9 | paired | +0.05494 | +0.05707 |
| 8 | best_party | 9 | paired | +0.05494 | +0.05707 |
| 8 | cost_aware | 9 | paired | +0.05494 | +0.05707 |
| 8 | diversity_selection | 9 | paired | +0.05494 | +0.05707 |
| 8 | dynamic_selection | 9 | paired | +0.09092 | +0.09852 |
| 8 | equal_weights | 9 | paired | -0.03074 | -0.02915 |
| 8 | exhaustive_selection | 9 | paired | +0.05494 | +0.05707 |
| 8 | forward_selection | 9 | paired | +0.05494 | +0.05707 |
| 8 | learned_weights | 9 | paired | +0.05298 | +0.05492 |
| 8 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 8 | threshold | 9 | paired | +0.05494 | +0.05707 |
| 8 | top_k | 9 | paired | +0.05494 | +0.05707 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.09852 | +0.10688 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06005 | +0.06261 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02010 | -0.01901 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02228 | +0.02477 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.06224 | +0.06505 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.7346 | 3.3663 | – | – | – |
| 2 | – | – | 0.3503 | 1.8369 | – | 8720384 | – |
| 3 | – | – | 5.2661 | – | backward_elimination 0.8931, best_party 0.8060, cost_aware 0.7606, diversity_selection 0.8596, dynamic_selection 2.6277, equal_weights 2.7034, exhaustive_selection 1.0752, forward_selection 0.8964, learned_weights 2.7001, stacking 2.9249, threshold 1.1317, top_k 0.9728 | 25391104 | – |
| 4 | – | – | 15.7453 | 3.2787 | – | – | – |
| 5 | – | – | 5.2262 | – | backward_elimination 0.5608, best_party 0.7923, cost_aware 0.7599, diversity_selection 0.7841, dynamic_selection 3.2297, equal_weights 2.8372, exhaustive_selection 0.8110, forward_selection 0.9837, learned_weights 2.6522, stacking 3.6239, threshold 0.9025, top_k 0.7714 | 22056960 | – |
| 6 | – | – | 0.2126 | 2.3721 | – | 9400320 | – |
| 7 | – | – | 0.1563 | 0.9350 | – | 7839744 | – |
| 8 | – | – | 3.7332 | – | backward_elimination 1.0684, best_party 0.7965, cost_aware 0.7071, diversity_selection 0.8969, dynamic_selection 2.6535, equal_weights 2.5503, exhaustive_selection 0.9321, forward_selection 0.8261, learned_weights 2.3971, stacking 2.7444, threshold 0.7803, top_k 0.8047 | 34574336 | – |
| 9 | – | – | 9.1328 | 1.9813 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
