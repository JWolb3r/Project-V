# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 3 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19256 | 0.19438 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20522 | 0.20827 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19256 | 0.19438 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19256 | 0.19438 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20522 | 0.20827 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24978 | 0.26111 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11675 | 0.11812 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20522 | 0.20827 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20522 | 0.20827 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.18918 | 0.19071 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20522 | 0.20827 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20522 | 0.20827 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16901 | 0.16929 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.15750 | 0.15752 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.15750 | 0.15752 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16901 | 0.16929 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.21715 | 0.22189 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11612 | 0.11751 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16901 | 0.16929 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16901 | 0.16929 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.15409 | 0.15409 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16901 | 0.16929 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16901 | 0.16929 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14728 | 0.14733 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.13917 | 0.13939 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.13917 | 0.13939 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14728 | 0.14733 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19431 | 0.19619 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.10821 | 0.11034 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14728 | 0.14733 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14728 | 0.14733 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11875 | 0.11999 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14728 | 0.14733 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14728 | 0.14733 |
| 7 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |
| 8 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.13917 | 0.13939 |
| 9 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.12252 | 0.12344 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | +0.05527 | +0.05683 |
| 4 | backward_elimination | 1 | paired | +0.06793 | +0.07071 |
| 4 | best_party | 1 | paired | +0.05527 | +0.05683 |
| 4 | cost_aware | 1 | paired | +0.05527 | +0.05683 |
| 4 | diversity_selection | 1 | paired | +0.06793 | +0.07071 |
| 4 | dynamic_selection | 1 | paired | +0.11248 | +0.12355 |
| 4 | equal_weights | 1 | paired | -0.02055 | -0.01943 |
| 4 | exhaustive_selection | 1 | paired | +0.06793 | +0.07071 |
| 4 | forward_selection | 1 | paired | +0.06793 | +0.07071 |
| 4 | learned_weights | 1 | paired | +0.05189 | +0.05315 |
| 4 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 4 | threshold | 1 | paired | +0.06793 | +0.07071 |
| 4 | top_k | 1 | paired | +0.06793 | +0.07071 |
| 5 | backward_elimination | 7 | paired | +0.02594 | +0.02611 |
| 5 | best_party | 7 | paired | +0.01443 | +0.01434 |
| 5 | cost_aware | 7 | paired | +0.01443 | +0.01434 |
| 5 | diversity_selection | 7 | paired | +0.02594 | +0.02611 |
| 5 | dynamic_selection | 7 | paired | +0.07408 | +0.07871 |
| 5 | equal_weights | 7 | paired | -0.02695 | -0.02567 |
| 5 | exhaustive_selection | 7 | paired | +0.02594 | +0.02611 |
| 5 | forward_selection | 7 | paired | +0.02594 | +0.02611 |
| 5 | learned_weights | 7 | paired | +0.01102 | +0.01091 |
| 5 | stacking | 7 | paired | +0.33590 | +0.77609 |
| 5 | threshold | 7 | paired | +0.02594 | +0.02611 |
| 5 | top_k | 7 | paired | +0.02594 | +0.02611 |
| 6 | backward_elimination | 2 | paired | +0.01236 | +0.01202 |
| 6 | best_party | 2 | paired | +0.00425 | +0.00408 |
| 6 | cost_aware | 2 | paired | +0.00425 | +0.00408 |
| 6 | diversity_selection | 2 | paired | +0.01236 | +0.01202 |
| 6 | dynamic_selection | 2 | paired | +0.05939 | +0.06088 |
| 6 | equal_weights | 2 | paired | -0.02672 | -0.02497 |
| 6 | exhaustive_selection | 2 | paired | +0.01236 | +0.01202 |
| 6 | forward_selection | 2 | paired | +0.01236 | +0.01202 |
| 6 | learned_weights | 2 | paired | -0.01618 | -0.01532 |
| 6 | stacking | 2 | paired | +0.34405 | +0.78396 |
| 6 | threshold | 2 | paired | +0.01236 | +0.01202 |
| 6 | top_k | 2 | paired | +0.01236 | +0.01202 |
| 8 | – | 2 | paired | +0.00425 | +0.00408 |
| 9 | – | 7 | paired | -0.02054 | -0.01974 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01299 | +0.01372 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02465 | +0.02508 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03541 | +0.03628 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03541 | +0.03628 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03541 | +0.03628 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02474 | -0.02336 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01558 | +0.01625 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03541 | +0.03628 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02465 | +0.02508 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03541 | +0.03628 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03541 | +0.03628 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.08198 | +0.08771 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.9914 | 2.5028 | – | – | – |
| 2 | – | – | 11.6567 | 2.7621 | – | – | – |
| 3 | – | – | 0.1860 | 1.1037 | – | 8794112 | – |
| 4 | – | – | 4.0902 | – | backward_elimination 1.4383, best_party 0.4938, cost_aware 0.5803, diversity_selection 1.0772, dynamic_selection 2.3093, equal_weights 1.8115, exhaustive_selection 1.5081, forward_selection 1.2357, learned_weights 1.7429, stacking 1.9802, threshold 1.3007, top_k 1.2728 | 36995072 | – |
| 5 | – | – | 2.5328 | – | backward_elimination 1.2382, best_party 0.7571, cost_aware 0.9464, diversity_selection 1.4343, dynamic_selection 2.3811, equal_weights 1.9085, exhaustive_selection 1.1094, forward_selection 1.4134, learned_weights 1.7196, stacking 2.0180, threshold 1.9440, top_k 1.2660 | 34537472 | – |
| 6 | – | – | 4.0062 | – | backward_elimination 2.0159, best_party 0.4360, cost_aware 0.5351, diversity_selection 1.5612, dynamic_selection 2.9824, equal_weights 1.9566, exhaustive_selection 1.5950, forward_selection 1.1846, learned_weights 1.7816, stacking 1.8344, threshold 1.1795, top_k 2.2718 | 23375872 | – |
| 7 | – | – | 10.8100 | 1.6064 | – | – | – |
| 8 | – | – | 0.1601 | 1.0492 | – | 8568832 | – |
| 9 | – | – | 0.1455 | 1.0012 | – | 6660096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
