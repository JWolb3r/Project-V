# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | random_forest | 123 | central | identity / 1 | 0.88625 | 0.99100 |
| 2 | scania-aps-failure | random_forest | 42 | central | identity / 1 | 0.88970 | 0.99131 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87654 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87654 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87654 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87654 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81089 | 0.98706 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83143 | 0.98800 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87654 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87654 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87149 | 0.99019 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90933 | 0.99250 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85932 | 0.98956 |
| 3 | scania-aps-failure | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87654 | 0.99019 |
| 4 | scania-aps-failure | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82168 | 0.98681 |
| 5 | scania-aps-failure | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83084 | 0.98794 |
| 6 | scania-aps-failure | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64285 | 0.98006 |
| 7 | scania-aps-failure | random_forest | 456 | central | identity / 1 | 0.88941 | 0.99125 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88126 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88126 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88126 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88126 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77745 | 0.98550 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80587 | 0.98681 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88126 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88126 | 0.99056 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88361 | 0.99087 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90646 | 0.99238 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84673 | 0.98881 |
| 8 | scania-aps-failure | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88126 | 0.99056 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87208 | 0.99013 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88458 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88458 | 0.99094 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87208 | 0.99013 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78128 | 0.98575 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81022 | 0.98706 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87208 | 0.99013 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87208 | 0.99013 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87931 | 0.99062 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90215 | 0.99200 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85994 | 0.98962 |
| 9 | scania-aps-failure | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87208 | 0.99013 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | -0.00971 | -0.00081 |
| 3 | best_party | 1 | paired | -0.00971 | -0.00081 |
| 3 | cost_aware | 1 | paired | -0.00971 | -0.00081 |
| 3 | diversity_selection | 1 | paired | -0.00971 | -0.00081 |
| 3 | dynamic_selection | 1 | paired | -0.07536 | -0.00394 |
| 3 | equal_weights | 1 | paired | -0.05482 | -0.00300 |
| 3 | exhaustive_selection | 1 | paired | -0.00971 | -0.00081 |
| 3 | forward_selection | 1 | paired | -0.00971 | -0.00081 |
| 3 | learned_weights | 1 | paired | -0.01475 | -0.00081 |
| 3 | stacking | 1 | paired | +0.02308 | +0.00150 |
| 3 | threshold | 1 | paired | -0.02692 | -0.00144 |
| 3 | top_k | 1 | paired | -0.00971 | -0.00081 |
| 4 | – | 7 | paired | -0.06773 | -0.00444 |
| 5 | – | 1 | paired | -0.05541 | -0.00306 |
| 6 | – | 2 | paired | -0.24685 | -0.01125 |
| 8 | backward_elimination | 2 | paired | -0.00844 | -0.00075 |
| 8 | best_party | 2 | paired | -0.00844 | -0.00075 |
| 8 | cost_aware | 2 | paired | -0.00844 | -0.00075 |
| 8 | diversity_selection | 2 | paired | -0.00844 | -0.00075 |
| 8 | dynamic_selection | 2 | paired | -0.11225 | -0.00581 |
| 8 | equal_weights | 2 | paired | -0.08383 | -0.00450 |
| 8 | exhaustive_selection | 2 | paired | -0.00844 | -0.00075 |
| 8 | forward_selection | 2 | paired | -0.00844 | -0.00075 |
| 8 | learned_weights | 2 | paired | -0.00609 | -0.00044 |
| 8 | stacking | 2 | paired | +0.01677 | +0.00106 |
| 8 | threshold | 2 | paired | -0.04297 | -0.00250 |
| 8 | top_k | 2 | paired | -0.00844 | -0.00075 |
| 9 | backward_elimination | 7 | paired | -0.01732 | -0.00112 |
| 9 | best_party | 7 | paired | -0.00482 | -0.00031 |
| 9 | cost_aware | 7 | paired | -0.00482 | -0.00031 |
| 9 | diversity_selection | 7 | paired | -0.01732 | -0.00112 |
| 9 | dynamic_selection | 7 | paired | -0.10813 | -0.00550 |
| 9 | equal_weights | 7 | paired | -0.07919 | -0.00419 |
| 9 | exhaustive_selection | 7 | paired | -0.01732 | -0.00112 |
| 9 | forward_selection | 7 | paired | -0.01732 | -0.00112 |
| 9 | learned_weights | 7 | paired | -0.01010 | -0.00062 |
| 9 | stacking | 7 | paired | +0.01274 | +0.00075 |
| 9 | threshold | 7 | paired | -0.02947 | -0.00162 |
| 9 | top_k | 7 | paired | -0.01732 | -0.00112 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00766 | -0.00062 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07261 | -0.00390 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12333 | -0.00625 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01182 | -0.00090 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01031 | -0.00063 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03312 | -0.00185 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00766 | -0.00062 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09858 | -0.00508 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01753 | +0.00110 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.2841 | 0.0831 | – | – | – |
| 2 | – | – | 20.7060 | 0.0801 | – | – | – |
| 3 | – | – | 38.6722 | – | backward_elimination 0.0501, best_party 0.0487, cost_aware 0.0482, diversity_selection 0.0481, dynamic_selection 0.2396, equal_weights 0.2302, exhaustive_selection 0.0504, forward_selection 0.0481, learned_weights 0.2227, stacking 0.2249, threshold 0.1722, top_k 0.0465 | – | – |
| 4 | – | – | 0.0203 | 0.0684 | – | – | – |
| 5 | – | – | 0.0173 | 0.0542 | – | – | – |
| 6 | – | – | 0.0182 | 0.0780 | – | – | – |
| 7 | – | – | 20.4891 | 0.0785 | – | – | – |
| 8 | – | – | 44.4495 | – | backward_elimination 0.0475, best_party 0.0489, cost_aware 0.0472, diversity_selection 0.0456, dynamic_selection 0.2318, equal_weights 0.2288, exhaustive_selection 0.0469, forward_selection 0.0460, learned_weights 0.2364, stacking 0.2582, threshold 0.1842, top_k 0.0468 | – | – |
| 9 | – | – | 38.5079 | – | backward_elimination 0.0976, best_party 0.0444, cost_aware 0.0438, diversity_selection 0.0974, dynamic_selection 0.2393, equal_weights 0.2366, exhaustive_selection 0.1017, forward_selection 0.0990, learned_weights 0.2417, stacking 0.2423, threshold 0.1425, top_k 0.0994 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
