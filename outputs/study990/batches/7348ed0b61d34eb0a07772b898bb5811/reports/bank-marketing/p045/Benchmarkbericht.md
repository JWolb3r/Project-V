# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65508 | 0.86962 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62216 | 0.85580 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65508 | 0.86962 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65508 | 0.86962 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53591 | 0.88322 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.63902 | 0.87548 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65508 | 0.86962 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65508 | 0.86962 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62120 | 0.87294 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53546 | 0.88356 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.63902 | 0.87548 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65508 | 0.86962 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64066 | 0.86255 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61087 | 0.83026 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64066 | 0.86255 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64066 | 0.86255 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53005 | 0.88499 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59822 | 0.87836 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64066 | 0.86255 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64066 | 0.86255 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59640 | 0.87758 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57936 | 0.88632 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59822 | 0.87836 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64066 | 0.86255 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57583 | 0.85292 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56608 | 0.80449 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58380 | 0.86288 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66644 | 0.88566 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62534 | 0.86962 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66644 | 0.88566 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66644 | 0.88566 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51950 | 0.88621 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59229 | 0.87935 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66644 | 0.88566 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66644 | 0.88566 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64084 | 0.88389 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57554 | 0.88665 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59229 | 0.87935 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64440 | 0.86188 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00185 | +0.02532 |
| 2 | best_party | 1 | paired | -0.03476 | +0.01150 |
| 2 | cost_aware | 1 | paired | -0.00185 | +0.02532 |
| 2 | diversity_selection | 1 | paired | -0.00185 | +0.02532 |
| 2 | dynamic_selection | 1 | paired | -0.12102 | +0.03893 |
| 2 | equal_weights | 1 | paired | -0.01790 | +0.03118 |
| 2 | exhaustive_selection | 1 | paired | -0.00185 | +0.02532 |
| 2 | forward_selection | 1 | paired | -0.00185 | +0.02532 |
| 2 | learned_weights | 1 | paired | -0.03573 | +0.02864 |
| 2 | stacking | 1 | paired | -0.12147 | +0.03926 |
| 2 | threshold | 1 | paired | -0.01790 | +0.03118 |
| 2 | top_k | 1 | paired | -0.00185 | +0.02532 |
| 3 | backward_elimination | 4 | paired | -0.00769 | +0.02466 |
| 3 | best_party | 4 | paired | -0.03748 | -0.00763 |
| 3 | cost_aware | 4 | paired | -0.00769 | +0.02466 |
| 3 | diversity_selection | 4 | paired | -0.00769 | +0.02466 |
| 3 | dynamic_selection | 4 | paired | -0.11830 | +0.04711 |
| 3 | equal_weights | 4 | paired | -0.05013 | +0.04047 |
| 3 | exhaustive_selection | 4 | paired | -0.00769 | +0.02466 |
| 3 | forward_selection | 4 | paired | -0.00769 | +0.02466 |
| 3 | learned_weights | 4 | paired | -0.05195 | +0.03970 |
| 3 | stacking | 4 | paired | -0.06899 | +0.04844 |
| 3 | threshold | 4 | paired | -0.05013 | +0.04047 |
| 3 | top_k | 4 | paired | -0.00769 | +0.02466 |
| 5 | – | 4 | paired | -0.07252 | +0.01504 |
| 7 | – | 6 | paired | -0.09670 | -0.04379 |
| 8 | – | 1 | paired | -0.07313 | +0.01858 |
| 9 | backward_elimination | 6 | paired | +0.00366 | +0.03738 |
| 9 | best_party | 6 | paired | -0.03744 | +0.02134 |
| 9 | cost_aware | 6 | paired | +0.00366 | +0.03738 |
| 9 | diversity_selection | 6 | paired | +0.00366 | +0.03738 |
| 9 | dynamic_selection | 6 | paired | -0.14328 | +0.03793 |
| 9 | equal_weights | 6 | paired | -0.07049 | +0.03107 |
| 9 | exhaustive_selection | 6 | paired | +0.00366 | +0.03738 |
| 9 | forward_selection | 6 | paired | +0.00366 | +0.03738 |
| 9 | learned_weights | 6 | paired | -0.02194 | +0.03561 |
| 9 | stacking | 6 | paired | -0.08724 | +0.03837 |
| 9 | threshold | 6 | paired | -0.07049 | +0.03107 |
| 9 | top_k | 6 | paired | -0.01838 | +0.01360 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12753 | +0.04132 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00196 | +0.02912 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03654 | +0.03465 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04617 | +0.03424 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04617 | +0.03424 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09257 | +0.04202 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08079 | -0.00339 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00931 | +0.02120 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00196 | +0.02912 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00196 | +0.02912 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03656 | +0.00840 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00196 | +0.02912 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00196 | +0.02912 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2401 | 0.0908 | – | – | – |
| 2 | – | – | 0.2611 | – | backward_elimination 0.1023, best_party 0.0421, cost_aware 0.0714, diversity_selection 0.1016, dynamic_selection 0.1455, equal_weights 0.1545, exhaustive_selection 0.0857, forward_selection 0.1169, learned_weights 0.1305, stacking 0.1489, threshold 0.1435, top_k 0.0919 | 6701056 | – |
| 3 | – | – | 0.2767 | – | backward_elimination 0.3078, best_party 0.0718, cost_aware 0.1086, diversity_selection 0.1934, dynamic_selection 0.1886, equal_weights 0.1970, exhaustive_selection 0.1308, forward_selection 0.1526, learned_weights 0.2031, stacking 0.1956, threshold 0.2282, top_k 0.1020 | 6074368 | – |
| 4 | – | – | 0.2611 | 0.1284 | – | – | – |
| 5 | – | – | 0.0248 | 0.0725 | – | 679936 | – |
| 6 | – | – | 0.1932 | 0.0728 | – | – | – |
| 7 | – | – | 0.0369 | 0.0554 | – | 20480 | – |
| 8 | – | – | 0.0313 | 0.0685 | – | 892928 | – |
| 9 | – | – | 0.2522 | – | backward_elimination 0.1128, best_party 0.0643, cost_aware 0.1279, diversity_selection 0.1967, dynamic_selection 0.2119, equal_weights 0.1362, exhaustive_selection 0.1344, forward_selection 0.1214, learned_weights 0.1714, stacking 0.1630, threshold 0.1927, top_k 0.1013 | 6479872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
