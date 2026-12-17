# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24067 | 0.24960 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14352 | 0.14362 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22657 | 0.23275 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.22723 | 0.23353 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 6 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19247 | 0.19422 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.14709 | 0.14713 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16089 | 0.16097 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.16147 | 0.16155 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.18692 | 0.18815 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.13899 | 0.13923 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15890 | 0.15894 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.15906 | 0.15910 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.08994 | +0.09598 |
| 3 | backward_elimination | 1 | paired | +0.08994 | +0.09598 |
| 3 | best_party | 1 | paired | +0.08994 | +0.09598 |
| 3 | cost_aware | 1 | paired | +0.08994 | +0.09598 |
| 3 | diversity_selection | 1 | paired | +0.08994 | +0.09598 |
| 3 | dynamic_selection | 1 | paired | +0.10338 | +0.11204 |
| 3 | equal_weights | 1 | paired | +0.00623 | +0.00606 |
| 3 | exhaustive_selection | 1 | paired | +0.08994 | +0.09598 |
| 3 | forward_selection | 1 | paired | +0.08994 | +0.09598 |
| 3 | learned_weights | 1 | paired | +0.08927 | +0.09520 |
| 3 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 3 | threshold | 1 | paired | +0.08994 | +0.09598 |
| 3 | top_k | 1 | paired | +0.08994 | +0.09598 |
| 5 | – | 4 | paired | +0.02414 | +0.02379 |
| 6 | – | 9 | paired | +0.01840 | +0.01837 |
| 7 | backward_elimination | 9 | paired | +0.01840 | +0.01837 |
| 7 | best_party | 9 | paired | +0.01840 | +0.01837 |
| 7 | cost_aware | 9 | paired | +0.01840 | +0.01837 |
| 7 | diversity_selection | 9 | paired | +0.01840 | +0.01837 |
| 7 | dynamic_selection | 9 | paired | +0.04940 | +0.05104 |
| 7 | equal_weights | 9 | paired | +0.00402 | +0.00395 |
| 7 | exhaustive_selection | 9 | paired | +0.01840 | +0.01837 |
| 7 | forward_selection | 9 | paired | +0.01840 | +0.01837 |
| 7 | learned_weights | 9 | paired | +0.01782 | +0.01779 |
| 7 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 7 | threshold | 9 | paired | +0.01840 | +0.01837 |
| 7 | top_k | 9 | paired | +0.01840 | +0.01837 |
| 8 | backward_elimination | 4 | paired | +0.02414 | +0.02379 |
| 8 | best_party | 4 | paired | +0.02414 | +0.02379 |
| 8 | cost_aware | 4 | paired | +0.02414 | +0.02379 |
| 8 | diversity_selection | 4 | paired | +0.02414 | +0.02379 |
| 8 | dynamic_selection | 4 | paired | +0.05200 | +0.05284 |
| 8 | equal_weights | 4 | paired | +0.00407 | +0.00392 |
| 8 | exhaustive_selection | 4 | paired | +0.02414 | +0.02379 |
| 8 | forward_selection | 4 | paired | +0.02414 | +0.02379 |
| 8 | learned_weights | 4 | paired | +0.02398 | +0.02362 |
| 8 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 8 | threshold | 4 | paired | +0.02414 | +0.02379 |
| 8 | top_k | 4 | paired | +0.02414 | +0.02379 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00477 | +0.00464 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04369 | +0.04554 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.06826 | +0.07197 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04416 | +0.04605 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.9457 | 2.4640 | – | – | – |
| 2 | – | – | 0.2202 | 2.0715 | – | 9703424 | – |
| 3 | – | – | 2.7338 | – | backward_elimination 1.8872, best_party 1.8203, cost_aware 1.3282, diversity_selection 1.8127, dynamic_selection 3.3105, equal_weights 3.3119, exhaustive_selection 1.6409, forward_selection 1.7926, learned_weights 3.6029, stacking 3.5069, threshold 1.4683, top_k 1.6410 | 17256448 | – |
| 4 | – | – | 9.3078 | 2.8794 | – | – | – |
| 5 | – | – | 0.1338 | 2.2830 | – | 7331840 | – |
| 6 | – | – | 0.3208 | 2.9959 | – | 6881280 | – |
| 7 | – | – | 4.7821 | – | backward_elimination 1.8629, best_party 1.6531, cost_aware 1.5386, diversity_selection 1.7062, dynamic_selection 3.1959, equal_weights 2.8412, exhaustive_selection 1.2430, forward_selection 1.4853, learned_weights 2.8557, stacking 3.6058, threshold 2.0178, top_k 1.6147 | 36061184 | – |
| 8 | – | – | 3.0408 | – | backward_elimination 1.4143, best_party 1.4895, cost_aware 1.5174, diversity_selection 1.5425, dynamic_selection 2.6620, equal_weights 2.7644, exhaustive_selection 1.6416, forward_selection 1.5431, learned_weights 2.9468, stacking 3.2100, threshold 1.5081, top_k 1.7441 | 26161152 | – |
| 9 | – | – | 16.0900 | 3.2256 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
