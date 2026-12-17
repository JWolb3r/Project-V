# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19854 | 0.20087 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14066 | 0.14082 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17900 | 0.17975 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 1 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14122 | 0.14138 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14122 | 0.14138 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14122 | 0.14138 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.13786 | 0.13814 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17814 | 0.17880 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.13786 | 0.13814 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14122 | 0.14138 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14122 | 0.14138 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.13588 | 0.13620 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.13786 | 0.13814 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14122 | 0.14138 |
| 3 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14122 | 0.14138 |
| 4 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 5 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 6 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 7 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19788 | 0.20020 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.14727 | 0.14731 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16864 | 0.16892 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16887 | 0.16916 |
| 9 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17915 | 0.17991 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.04186 | +0.04236 |
| 1 | best_party | 4 | paired | +0.04186 | +0.04236 |
| 1 | cost_aware | 4 | paired | +0.04186 | +0.04236 |
| 1 | diversity_selection | 4 | paired | +0.04186 | +0.04236 |
| 1 | dynamic_selection | 4 | paired | +0.06125 | +0.06331 |
| 1 | equal_weights | 4 | paired | +0.00337 | +0.00327 |
| 1 | exhaustive_selection | 4 | paired | +0.04186 | +0.04236 |
| 1 | forward_selection | 4 | paired | +0.04186 | +0.04236 |
| 1 | learned_weights | 4 | paired | +0.04171 | +0.04219 |
| 1 | stacking | 4 | paired | +0.34168 | +0.78172 |
| 1 | threshold | 4 | paired | +0.04186 | +0.04236 |
| 1 | top_k | 4 | paired | +0.04186 | +0.04236 |
| 2 | backward_elimination | 6 | paired | +0.00629 | +0.00606 |
| 2 | best_party | 6 | paired | +0.00629 | +0.00606 |
| 2 | cost_aware | 6 | paired | +0.00629 | +0.00606 |
| 2 | diversity_selection | 6 | paired | +0.00294 | +0.00283 |
| 2 | dynamic_selection | 6 | paired | +0.04322 | +0.04349 |
| 2 | equal_weights | 6 | paired | +0.00294 | +0.00283 |
| 2 | exhaustive_selection | 6 | paired | +0.00629 | +0.00606 |
| 2 | forward_selection | 6 | paired | +0.00629 | +0.00606 |
| 2 | learned_weights | 6 | paired | +0.00096 | +0.00089 |
| 2 | stacking | 6 | paired | +0.34405 | +0.78396 |
| 2 | threshold | 6 | paired | +0.00294 | +0.00283 |
| 2 | top_k | 6 | paired | +0.00629 | +0.00606 |
| 3 | – | 6 | paired | +0.00629 | +0.00606 |
| 5 | – | 7 | paired | +0.02581 | +0.02598 |
| 8 | backward_elimination | 7 | paired | +0.02581 | +0.02598 |
| 8 | best_party | 7 | paired | +0.02581 | +0.02598 |
| 8 | cost_aware | 7 | paired | +0.02581 | +0.02598 |
| 8 | diversity_selection | 7 | paired | +0.02581 | +0.02598 |
| 8 | dynamic_selection | 7 | paired | +0.05482 | +0.05702 |
| 8 | equal_weights | 7 | paired | +0.00420 | +0.00413 |
| 8 | exhaustive_selection | 7 | paired | +0.02581 | +0.02598 |
| 8 | forward_selection | 7 | paired | +0.02581 | +0.02598 |
| 8 | learned_weights | 7 | paired | +0.02557 | +0.02574 |
| 8 | stacking | 7 | paired | +0.33590 | +0.77609 |
| 8 | threshold | 7 | paired | +0.02581 | +0.02598 |
| 8 | top_k | 7 | paired | +0.02581 | +0.02598 |
| 9 | – | 4 | paired | +0.04186 | +0.04236 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02480 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02480 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02480 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02353 | +0.02372 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02480 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02480 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02480 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02353 | +0.02372 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.05309 | +0.05461 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02465 | +0.02480 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02274 | +0.02294 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00350 | +0.00341 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5877 | – | backward_elimination 1.2766, best_party 0.7478, cost_aware 0.8097, diversity_selection 0.8673, dynamic_selection 1.7809, equal_weights 2.1714, exhaustive_selection 1.0596, forward_selection 1.0715, learned_weights 2.2905, stacking 2.1228, threshold 1.2517, top_k 0.8380 | 35553280 | – |
| 2 | – | – | 3.1738 | – | backward_elimination 0.8625, best_party 0.8714, cost_aware 0.9795, diversity_selection 1.7421, dynamic_selection 1.7769, equal_weights 2.1388, exhaustive_selection 1.0573, forward_selection 1.0056, learned_weights 1.9728, stacking 2.0496, threshold 1.5269, top_k 1.0020 | 21766144 | – |
| 3 | – | – | 0.1031 | 0.9651 | – | 7180288 | – |
| 4 | – | – | 5.6333 | 1.2771 | – | – | – |
| 5 | – | – | 0.0956 | 0.7364 | – | 6856704 | – |
| 6 | – | – | 8.1423 | 1.7971 | – | – | – |
| 7 | – | – | 4.7455 | 1.0287 | – | – | – |
| 8 | – | – | 1.5905 | – | backward_elimination 0.8426, best_party 0.9296, cost_aware 0.9733, diversity_selection 1.0347, dynamic_selection 1.6955, equal_weights 2.0283, exhaustive_selection 1.0881, forward_selection 1.1707, learned_weights 1.8518, stacking 1.7838, threshold 1.0306, top_k 1.0147 | 32776192 | – |
| 9 | – | – | 0.0976 | 0.7232 | – | 8077312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
