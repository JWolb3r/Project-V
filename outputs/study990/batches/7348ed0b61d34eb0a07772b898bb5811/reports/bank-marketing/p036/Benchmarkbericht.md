# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62598 | 0.83822 |
| 3 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61190 | 0.86564 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62598 | 0.83822 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58529 | 0.88068 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65995 | 0.86255 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57948 | 0.88643 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61190 | 0.86564 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56565 | 0.88024 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62134 | 0.86918 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55085 | 0.88168 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61302 | 0.82141 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57185 | 0.88002 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61707 | 0.86819 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56444 | 0.88278 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61302 | 0.82141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.03680 | -0.01006 |
| 3 | – | 1 | paired | -0.04503 | +0.02134 |
| 5 | backward_elimination | 6 | paired | +0.00454 | +0.01526 |
| 5 | best_party | 6 | paired | -0.03680 | -0.01006 |
| 5 | cost_aware | 6 | paired | +0.00454 | +0.01526 |
| 5 | diversity_selection | 6 | paired | +0.00454 | +0.01526 |
| 5 | dynamic_selection | 6 | paired | -0.07749 | +0.03240 |
| 5 | equal_weights | 6 | paired | +0.00454 | +0.01526 |
| 5 | exhaustive_selection | 6 | paired | +0.00454 | +0.01526 |
| 5 | forward_selection | 6 | paired | +0.00454 | +0.01526 |
| 5 | learned_weights | 6 | paired | -0.00283 | +0.01427 |
| 5 | stacking | 6 | paired | -0.08330 | +0.03815 |
| 5 | threshold | 6 | paired | +0.00454 | +0.01526 |
| 5 | top_k | 6 | paired | +0.00454 | +0.01526 |
| 7 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 7 | best_party | 1 | paired | -0.04503 | +0.02134 |
| 7 | cost_aware | 1 | paired | +0.00475 | +0.01515 |
| 7 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 7 | dynamic_selection | 1 | paired | -0.09128 | +0.03594 |
| 7 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 7 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 7 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 7 | learned_weights | 1 | paired | -0.03559 | +0.02488 |
| 7 | stacking | 1 | paired | -0.10608 | +0.03738 |
| 7 | threshold | 1 | paired | +0.00475 | +0.01515 |
| 7 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 8 | backward_elimination | 4 | paired | +0.00602 | +0.01736 |
| 8 | best_party | 4 | paired | -0.03533 | -0.01648 |
| 8 | cost_aware | 4 | paired | +0.00602 | +0.01736 |
| 8 | diversity_selection | 4 | paired | +0.00602 | +0.01736 |
| 8 | dynamic_selection | 4 | paired | -0.07650 | +0.04213 |
| 8 | equal_weights | 4 | paired | +0.00602 | +0.01736 |
| 8 | exhaustive_selection | 4 | paired | +0.00602 | +0.01736 |
| 8 | forward_selection | 4 | paired | +0.00602 | +0.01736 |
| 8 | learned_weights | 4 | paired | -0.03128 | +0.03030 |
| 8 | stacking | 4 | paired | -0.08391 | +0.04490 |
| 8 | threshold | 4 | paired | +0.00602 | +0.01736 |
| 8 | top_k | 4 | paired | +0.00602 | +0.01736 |
| 9 | – | 4 | paired | -0.03533 | -0.01648 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03905 | -0.00173 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03905 | -0.00173 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02323 | +0.02315 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08176 | +0.03682 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09110 | +0.04014 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2527 | 0.0824 | – | – | – |
| 2 | – | – | 0.0247 | 0.0645 | – | 155648 | – |
| 3 | – | – | 0.0289 | 0.0750 | – | 962560 | – |
| 4 | – | – | 0.3294 | 0.0940 | – | – | – |
| 5 | – | – | 0.2093 | – | backward_elimination 0.0996, best_party 0.0482, cost_aware 0.0979, diversity_selection 0.0882, dynamic_selection 0.0700, equal_weights 0.0656, exhaustive_selection 0.0875, forward_selection 0.1143, learned_weights 0.0824, stacking 0.1226, threshold 0.0983, top_k 0.0684 | 6418432 | – |
| 6 | – | – | 0.1944 | 0.0876 | – | – | – |
| 7 | – | – | 0.1766 | – | backward_elimination 0.0830, best_party 0.0334, cost_aware 0.0732, diversity_selection 0.0828, dynamic_selection 0.0683, equal_weights 0.0773, exhaustive_selection 0.0805, forward_selection 0.0890, learned_weights 0.0821, stacking 0.0897, threshold 0.0843, top_k 0.0657 | 5476352 | – |
| 8 | – | – | 0.2207 | – | backward_elimination 0.0901, best_party 0.0417, cost_aware 0.0993, diversity_selection 0.0879, dynamic_selection 0.0731, equal_weights 0.0992, exhaustive_selection 0.1092, forward_selection 0.0831, learned_weights 0.0819, stacking 0.0905, threshold 0.0922, top_k 0.0694 | 6017024 | – |
| 9 | – | – | 0.0293 | 0.0518 | – | 131072 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
