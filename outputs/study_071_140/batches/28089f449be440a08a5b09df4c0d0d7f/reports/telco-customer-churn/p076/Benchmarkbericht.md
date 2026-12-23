# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71193 | 0.78282 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71193 | 0.78282 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71193 | 0.78282 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71776 | 0.79773 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67943 | 0.79418 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71397 | 0.80412 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71193 | 0.78282 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71193 | 0.78282 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72370 | 0.80199 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71883 | 0.80128 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71776 | 0.79773 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71193 | 0.78282 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69574 | 0.77786 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69574 | 0.77786 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69574 | 0.77786 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70976 | 0.79134 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67354 | 0.79347 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71323 | 0.80270 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69574 | 0.77786 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69574 | 0.77786 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70905 | 0.79844 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71040 | 0.79915 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70976 | 0.79134 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69574 | 0.77786 |
| 4 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69574 | 0.77786 |
| 5 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68168 | 0.77999 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65600 | 0.75089 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65600 | 0.75089 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68168 | 0.77999 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66838 | 0.78992 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70084 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68168 | 0.77999 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68168 | 0.77999 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70360 | 0.79560 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70084 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68168 | 0.77999 |
| 8 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67612 | 0.75515 |
| 9 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65600 | 0.75089 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.00681 | -0.01774 |
| 2 | best_party | 6 | paired | -0.00681 | -0.01774 |
| 2 | cost_aware | 6 | paired | -0.00681 | -0.01774 |
| 2 | diversity_selection | 6 | paired | -0.00098 | -0.00284 |
| 2 | dynamic_selection | 6 | paired | -0.03931 | -0.00639 |
| 2 | equal_weights | 6 | paired | -0.00476 | +0.00355 |
| 2 | exhaustive_selection | 6 | paired | -0.00681 | -0.01774 |
| 2 | forward_selection | 6 | paired | -0.00681 | -0.01774 |
| 2 | learned_weights | 6 | paired | +0.00497 | +0.00142 |
| 2 | stacking | 6 | paired | +0.00009 | +0.00071 |
| 2 | threshold | 6 | paired | -0.00098 | -0.00284 |
| 2 | top_k | 6 | paired | -0.00681 | -0.01774 |
| 3 | backward_elimination | 1 | paired | -0.01410 | -0.01419 |
| 3 | best_party | 1 | paired | -0.01410 | -0.01419 |
| 3 | cost_aware | 1 | paired | -0.01410 | -0.01419 |
| 3 | diversity_selection | 1 | paired | -0.00007 | -0.00071 |
| 3 | dynamic_selection | 1 | paired | -0.03630 | +0.00142 |
| 3 | equal_weights | 1 | paired | +0.00339 | +0.01065 |
| 3 | exhaustive_selection | 1 | paired | -0.01410 | -0.01419 |
| 3 | forward_selection | 1 | paired | -0.01410 | -0.01419 |
| 3 | learned_weights | 1 | paired | -0.00079 | +0.00639 |
| 3 | stacking | 1 | paired | +0.00056 | +0.00710 |
| 3 | threshold | 1 | paired | -0.00007 | -0.00071 |
| 3 | top_k | 1 | paired | -0.01410 | -0.01419 |
| 4 | – | 1 | paired | -0.01410 | -0.01419 |
| 7 | backward_elimination | 5 | paired | -0.02836 | -0.01419 |
| 7 | best_party | 5 | paired | -0.05404 | -0.04329 |
| 7 | cost_aware | 5 | paired | -0.05404 | -0.04329 |
| 7 | diversity_selection | 5 | paired | -0.02836 | -0.01419 |
| 7 | dynamic_selection | 5 | paired | -0.04166 | -0.00426 |
| 7 | equal_weights | 5 | paired | -0.00920 | -0.00213 |
| 7 | exhaustive_selection | 5 | paired | -0.02836 | -0.01419 |
| 7 | forward_selection | 5 | paired | -0.02836 | -0.01419 |
| 7 | learned_weights | 5 | paired | -0.00644 | +0.00142 |
| 7 | stacking | 5 | paired | -0.01338 | -0.00071 |
| 7 | threshold | 5 | paired | -0.00920 | -0.00213 |
| 7 | top_k | 5 | paired | -0.02836 | -0.01419 |
| 8 | – | 6 | paired | -0.04262 | -0.04542 |
| 9 | – | 5 | paired | -0.05404 | -0.04329 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01642 | -0.01538 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01642 | -0.01538 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03909 | -0.00308 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03692 | -0.03430 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00076 | +0.00308 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00352 | +0.00402 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00342 | -0.00189 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02498 | -0.02508 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01642 | -0.01538 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00980 | -0.00591 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02498 | -0.02508 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01642 | -0.01538 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00425 | +0.00237 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2424 | 0.0217 | – | – | – |
| 2 | – | – | 0.5908 | – | backward_elimination 0.0174, best_party 0.0170, cost_aware 0.0158, diversity_selection 0.0328, dynamic_selection 0.0478, equal_weights 0.0464, exhaustive_selection 0.0159, forward_selection 0.0156, learned_weights 0.0481, stacking 0.0474, threshold 0.0311, top_k 0.0153 | – | – |
| 3 | – | – | 0.6432 | – | backward_elimination 0.0162, best_party 0.0167, cost_aware 0.0161, diversity_selection 0.0317, dynamic_selection 0.0467, equal_weights 0.0476, exhaustive_selection 0.0189, forward_selection 0.0177, learned_weights 0.0470, stacking 0.0428, threshold 0.0346, top_k 0.0170 | – | – |
| 4 | – | – | 0.0217 | 0.0186 | – | – | – |
| 5 | – | – | 0.2387 | 0.0228 | – | – | – |
| 6 | – | – | 0.2461 | 0.0230 | – | – | – |
| 7 | – | – | 0.6872 | – | backward_elimination 0.0327, best_party 0.0167, cost_aware 0.0170, diversity_selection 0.0319, dynamic_selection 0.0472, equal_weights 0.0487, exhaustive_selection 0.0327, forward_selection 0.0317, learned_weights 0.0463, stacking 0.0486, threshold 0.0499, top_k 0.0330 | – | – |
| 8 | – | – | 0.0206 | 0.0192 | – | – | – |
| 9 | – | – | 0.0213 | 0.0188 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
