# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11396 | 0.11396 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.05668 | 0.06059 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11115 | 0.07999 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27910 | 0.60497 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19563 | 0.18051 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16367 | 0.14828 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19563 | 0.18051 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19563 | 0.18051 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.18960 | 0.18980 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.08834 | 0.08159 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19563 | 0.18051 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19563 | 0.18051 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17050 | 0.15513 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29199 | 0.60260 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16367 | 0.14828 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19563 | 0.18051 |
| 3 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 4 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17130 | 0.19302 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.09986 | 0.11561 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.13574 | 0.11100 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33942 | 0.64991 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16080 | 0.13214 |
| 6 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.16367 | 0.14828 |
| 7 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.13574 | 0.11097 |
| 8 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11089 | 0.07989 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.01821 | -0.00976 |
| 1 | best_party | 9 | paired | -0.01821 | -0.00976 |
| 1 | cost_aware | 9 | paired | -0.01821 | -0.00976 |
| 1 | diversity_selection | 9 | paired | -0.01821 | -0.00976 |
| 1 | dynamic_selection | 9 | paired | -0.01514 | +0.02431 |
| 1 | equal_weights | 9 | paired | -0.07241 | -0.02905 |
| 1 | exhaustive_selection | 9 | paired | -0.01821 | -0.00976 |
| 1 | forward_selection | 9 | paired | -0.01821 | -0.00976 |
| 1 | learned_weights | 9 | paired | -0.01795 | -0.00966 |
| 1 | stacking | 9 | paired | +0.15000 | +0.51532 |
| 1 | threshold | 9 | paired | -0.01821 | -0.00976 |
| 1 | top_k | 9 | paired | -0.01821 | -0.00976 |
| 2 | backward_elimination | 3 | paired | +0.07083 | +0.09368 |
| 2 | best_party | 3 | paired | +0.03886 | +0.06145 |
| 2 | cost_aware | 3 | paired | +0.07083 | +0.09368 |
| 2 | diversity_selection | 3 | paired | +0.07083 | +0.09368 |
| 2 | dynamic_selection | 3 | paired | +0.06479 | +0.10297 |
| 2 | equal_weights | 3 | paired | -0.03646 | -0.00524 |
| 2 | exhaustive_selection | 3 | paired | +0.07083 | +0.09368 |
| 2 | forward_selection | 3 | paired | +0.07083 | +0.09368 |
| 2 | learned_weights | 3 | paired | +0.04570 | +0.06829 |
| 2 | stacking | 3 | paired | +0.16718 | +0.51577 |
| 2 | threshold | 3 | paired | +0.03886 | +0.06145 |
| 2 | top_k | 3 | paired | +0.07083 | +0.09368 |
| 5 | backward_elimination | 4 | paired | +0.03249 | +0.04335 |
| 5 | best_party | 4 | paired | +0.03249 | +0.04335 |
| 5 | cost_aware | 4 | paired | +0.03249 | +0.04335 |
| 5 | diversity_selection | 4 | paired | +0.03249 | +0.04335 |
| 5 | dynamic_selection | 4 | paired | +0.04299 | +0.10423 |
| 5 | equal_weights | 4 | paired | -0.02845 | +0.02682 |
| 5 | exhaustive_selection | 4 | paired | +0.03249 | +0.04335 |
| 5 | forward_selection | 4 | paired | +0.03249 | +0.04335 |
| 5 | learned_weights | 4 | paired | +0.00743 | +0.02220 |
| 5 | stacking | 4 | paired | +0.21111 | +0.56111 |
| 5 | threshold | 4 | paired | +0.03249 | +0.04335 |
| 5 | top_k | 4 | paired | +0.03249 | +0.04335 |
| 6 | – | 3 | paired | +0.03886 | +0.06145 |
| 7 | – | 4 | paired | +0.00743 | +0.02218 |
| 8 | – | 9 | paired | -0.01821 | -0.00976 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04577 | -0.00249 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01771 | +0.03168 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01173 | +0.02695 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03088 | +0.07717 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00936 | +0.02462 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01771 | +0.03168 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.17610 | +0.53074 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02837 | +0.04242 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.1256 | – | backward_elimination 1.1318, best_party 1.2427, cost_aware 1.0030, diversity_selection 0.9831, dynamic_selection 3.2801, equal_weights 3.7429, exhaustive_selection 1.3412, forward_selection 1.2884, learned_weights 4.2780, stacking 2.8789, threshold 1.7224, top_k 1.1358 | 17534976 | – |
| 2 | – | – | 3.1950 | – | backward_elimination 2.3968, best_party 1.0494, cost_aware 2.2301, diversity_selection 2.0251, dynamic_selection 3.3139, equal_weights 2.8362, exhaustive_selection 1.7881, forward_selection 2.6979, learned_weights 3.7811, stacking 3.5186, threshold 1.1061, top_k 2.1556 | 25042944 | – |
| 3 | – | – | 3.0238 | 1.6655 | – | – | – |
| 4 | – | – | 3.1511 | 1.7699 | – | – | – |
| 5 | – | – | 3.2106 | – | backward_elimination 1.2615, best_party 1.1840, cost_aware 0.8767, diversity_selection 1.0805, dynamic_selection 3.9379, equal_weights 2.7704, exhaustive_selection 0.9481, forward_selection 3.1252, learned_weights 3.3879, stacking 3.3747, threshold 1.3912, top_k 0.9219 | 19910656 | – |
| 6 | – | – | 0.1735 | 1.0059 | – | 18624512 | – |
| 7 | – | – | 0.2295 | 1.1091 | – | 13529088 | – |
| 8 | – | – | 0.2922 | 1.4484 | – | 12763136 | – |
| 9 | – | – | 3.1665 | 1.7174 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
