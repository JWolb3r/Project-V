# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11396 | 0.11396 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.05668 | 0.06059 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11115 | 0.07999 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27910 | 0.60497 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.11089 | 0.07989 |
| 3 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.13574 | 0.11097 |
| 4 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16367 | 0.14828 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.17130 | 0.19302 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.09986 | 0.11561 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.13574 | 0.11100 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33942 | 0.64991 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 5 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16080 | 0.13214 |
| 6 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19563 | 0.18051 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16367 | 0.14828 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19563 | 0.18051 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19563 | 0.18051 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.18960 | 0.18980 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.08834 | 0.08159 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19563 | 0.18051 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19563 | 0.18051 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.17050 | 0.15513 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29199 | 0.60260 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.16367 | 0.14828 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19563 | 0.18051 |
| 8 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01821 | -0.00976 |
| 2 | backward_elimination | 9 | paired | -0.01821 | -0.00976 |
| 2 | best_party | 9 | paired | -0.01821 | -0.00976 |
| 2 | cost_aware | 9 | paired | -0.01821 | -0.00976 |
| 2 | diversity_selection | 9 | paired | -0.01821 | -0.00976 |
| 2 | dynamic_selection | 9 | paired | -0.01514 | +0.02431 |
| 2 | equal_weights | 9 | paired | -0.07241 | -0.02905 |
| 2 | exhaustive_selection | 9 | paired | -0.01821 | -0.00976 |
| 2 | forward_selection | 9 | paired | -0.01821 | -0.00976 |
| 2 | learned_weights | 9 | paired | -0.01795 | -0.00966 |
| 2 | stacking | 9 | paired | +0.15000 | +0.51532 |
| 2 | threshold | 9 | paired | -0.01821 | -0.00976 |
| 2 | top_k | 9 | paired | -0.01821 | -0.00976 |
| 3 | – | 8 | paired | +0.00743 | +0.02218 |
| 4 | – | 6 | paired | +0.03886 | +0.06145 |
| 5 | backward_elimination | 8 | paired | +0.03249 | +0.04335 |
| 5 | best_party | 8 | paired | +0.03249 | +0.04335 |
| 5 | cost_aware | 8 | paired | +0.03249 | +0.04335 |
| 5 | diversity_selection | 8 | paired | +0.03249 | +0.04335 |
| 5 | dynamic_selection | 8 | paired | +0.04299 | +0.10423 |
| 5 | equal_weights | 8 | paired | -0.02845 | +0.02682 |
| 5 | exhaustive_selection | 8 | paired | +0.03249 | +0.04335 |
| 5 | forward_selection | 8 | paired | +0.03249 | +0.04335 |
| 5 | learned_weights | 8 | paired | +0.00743 | +0.02220 |
| 5 | stacking | 8 | paired | +0.21111 | +0.56111 |
| 5 | threshold | 8 | paired | +0.03249 | +0.04335 |
| 5 | top_k | 8 | paired | +0.03249 | +0.04335 |
| 7 | backward_elimination | 6 | paired | +0.07083 | +0.09368 |
| 7 | best_party | 6 | paired | +0.03886 | +0.06145 |
| 7 | cost_aware | 6 | paired | +0.07083 | +0.09368 |
| 7 | diversity_selection | 6 | paired | +0.07083 | +0.09368 |
| 7 | dynamic_selection | 6 | paired | +0.06479 | +0.10297 |
| 7 | equal_weights | 6 | paired | -0.03646 | -0.00524 |
| 7 | exhaustive_selection | 6 | paired | +0.07083 | +0.09368 |
| 7 | forward_selection | 6 | paired | +0.07083 | +0.09368 |
| 7 | learned_weights | 6 | paired | +0.04570 | +0.06829 |
| 7 | stacking | 6 | paired | +0.16718 | +0.51577 |
| 7 | threshold | 6 | paired | +0.03886 | +0.06145 |
| 7 | top_k | 6 | paired | +0.07083 | +0.09368 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01173 | +0.02695 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01771 | +0.03168 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01771 | +0.03168 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04577 | -0.00249 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03088 | +0.07717 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00936 | +0.02462 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.17610 | +0.53074 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02837 | +0.04242 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.02837 | +0.04242 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4316 | 2.1960 | – | 13279232 | – |
| 2 | – | – | 2.9617 | – | backward_elimination 0.9942, best_party 0.9568, cost_aware 0.8602, diversity_selection 1.0401, dynamic_selection 3.2876, equal_weights 3.1170, exhaustive_selection 0.8807, forward_selection 0.8212, learned_weights 2.8316, stacking 2.7033, threshold 1.2483, top_k 1.0746 | 19771392 | – |
| 3 | – | – | 0.1847 | 1.0037 | – | 14225408 | – |
| 4 | – | – | 0.2260 | 1.0577 | – | 18612224 | – |
| 5 | – | – | 2.9746 | – | backward_elimination 1.4653, best_party 1.0574, cost_aware 1.4568, diversity_selection 0.8996, dynamic_selection 3.1185, equal_weights 2.6453, exhaustive_selection 1.0861, forward_selection 0.9308, learned_weights 2.1971, stacking 2.9892, threshold 0.9792, top_k 1.0147 | 19750912 | – |
| 6 | – | – | 2.8934 | 1.5577 | – | – | – |
| 7 | – | – | 2.9429 | – | backward_elimination 2.7759, best_party 1.0856, cost_aware 1.6180, diversity_selection 1.7441, dynamic_selection 2.1763, equal_weights 2.8075, exhaustive_selection 2.3202, forward_selection 1.5497, learned_weights 3.4255, stacking 3.0955, threshold 0.8027, top_k 1.8181 | 24748032 | – |
| 8 | – | – | 2.6962 | 1.5982 | – | – | – |
| 9 | – | – | 2.9373 | 1.3745 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
