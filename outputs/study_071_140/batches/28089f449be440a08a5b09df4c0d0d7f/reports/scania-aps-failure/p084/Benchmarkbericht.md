# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83084 | 0.98794 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88126 | 0.99056 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88126 | 0.99056 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88126 | 0.99056 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88126 | 0.99056 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.77745 | 0.98550 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.80587 | 0.98681 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88126 | 0.99056 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88126 | 0.99056 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88361 | 0.99087 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90646 | 0.99238 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84673 | 0.98881 |
| 4 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88126 | 0.99056 |
| 5 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64285 | 0.98006 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87208 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88458 | 0.99094 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88458 | 0.99094 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87208 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.78128 | 0.98575 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81022 | 0.98706 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87208 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87208 | 0.99013 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87931 | 0.99062 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90215 | 0.99200 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85994 | 0.98962 |
| 6 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87208 | 0.99013 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87654 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87654 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87654 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87654 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.81089 | 0.98706 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.83143 | 0.98800 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87654 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87654 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87149 | 0.99019 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90933 | 0.99250 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85932 | 0.98956 |
| 7 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87654 | 0.99019 |
| 8 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82168 | 0.98681 |
| 9 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.05541 | -0.00306 |
| 4 | backward_elimination | 2 | paired | -0.00844 | -0.00075 |
| 4 | best_party | 2 | paired | -0.00844 | -0.00075 |
| 4 | cost_aware | 2 | paired | -0.00844 | -0.00075 |
| 4 | diversity_selection | 2 | paired | -0.00844 | -0.00075 |
| 4 | dynamic_selection | 2 | paired | -0.11225 | -0.00581 |
| 4 | equal_weights | 2 | paired | -0.08383 | -0.00450 |
| 4 | exhaustive_selection | 2 | paired | -0.00844 | -0.00075 |
| 4 | forward_selection | 2 | paired | -0.00844 | -0.00075 |
| 4 | learned_weights | 2 | paired | -0.00609 | -0.00044 |
| 4 | stacking | 2 | paired | +0.01677 | +0.00106 |
| 4 | threshold | 2 | paired | -0.04297 | -0.00250 |
| 4 | top_k | 2 | paired | -0.00844 | -0.00075 |
| 5 | – | 2 | paired | -0.24685 | -0.01125 |
| 6 | backward_elimination | 9 | paired | -0.01732 | -0.00112 |
| 6 | best_party | 9 | paired | -0.00482 | -0.00031 |
| 6 | cost_aware | 9 | paired | -0.00482 | -0.00031 |
| 6 | diversity_selection | 9 | paired | -0.01732 | -0.00112 |
| 6 | dynamic_selection | 9 | paired | -0.10813 | -0.00550 |
| 6 | equal_weights | 9 | paired | -0.07919 | -0.00419 |
| 6 | exhaustive_selection | 9 | paired | -0.01732 | -0.00112 |
| 6 | forward_selection | 9 | paired | -0.01732 | -0.00112 |
| 6 | learned_weights | 9 | paired | -0.01010 | -0.00062 |
| 6 | stacking | 9 | paired | +0.01274 | +0.00075 |
| 6 | threshold | 9 | paired | -0.02947 | -0.00162 |
| 6 | top_k | 9 | paired | -0.01732 | -0.00112 |
| 7 | backward_elimination | 1 | paired | -0.00971 | -0.00081 |
| 7 | best_party | 1 | paired | -0.00971 | -0.00081 |
| 7 | cost_aware | 1 | paired | -0.00971 | -0.00081 |
| 7 | diversity_selection | 1 | paired | -0.00971 | -0.00081 |
| 7 | dynamic_selection | 1 | paired | -0.07536 | -0.00394 |
| 7 | equal_weights | 1 | paired | -0.05482 | -0.00300 |
| 7 | exhaustive_selection | 1 | paired | -0.00971 | -0.00081 |
| 7 | forward_selection | 1 | paired | -0.00971 | -0.00081 |
| 7 | learned_weights | 1 | paired | -0.01475 | -0.00081 |
| 7 | stacking | 1 | paired | +0.02308 | +0.00150 |
| 7 | threshold | 1 | paired | -0.02692 | -0.00144 |
| 7 | top_k | 1 | paired | -0.00971 | -0.00081 |
| 8 | – | 9 | paired | -0.06773 | -0.00444 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01753 | +0.00110 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09858 | -0.00508 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00766 | -0.00062 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01031 | -0.00063 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03312 | -0.00185 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07261 | -0.00390 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00766 | -0.00062 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12333 | -0.00625 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.3024 | 0.0830 | – | – | – |
| 2 | – | – | 20.7064 | 0.0808 | – | – | – |
| 3 | – | – | 0.0185 | 0.0528 | – | – | – |
| 4 | – | – | 44.4536 | – | backward_elimination 0.0506, best_party 0.0487, cost_aware 0.0491, diversity_selection 0.0486, dynamic_selection 0.2448, equal_weights 0.2373, exhaustive_selection 0.0489, forward_selection 0.0461, learned_weights 0.2340, stacking 0.2314, threshold 0.1767, top_k 0.0480 | – | – |
| 5 | – | – | 0.0186 | 0.0769 | – | – | – |
| 6 | – | – | 38.4949 | – | backward_elimination 0.0990, best_party 0.0453, cost_aware 0.0452, diversity_selection 0.0971, dynamic_selection 0.2395, equal_weights 0.2367, exhaustive_selection 0.0975, forward_selection 0.0958, learned_weights 0.2404, stacking 0.2420, threshold 0.1403, top_k 0.0960 | – | – |
| 7 | – | – | 38.6490 | – | backward_elimination 0.0465, best_party 0.0461, cost_aware 0.0453, diversity_selection 0.0445, dynamic_selection 0.2249, equal_weights 0.2267, exhaustive_selection 0.0455, forward_selection 0.0448, learned_weights 0.2223, stacking 0.2215, threshold 0.1708, top_k 0.0451 | – | – |
| 8 | – | – | 0.0209 | 0.0687 | – | – | – |
| 9 | – | – | 20.5034 | 0.0784 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
