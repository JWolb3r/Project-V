# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57913 | 0.99027 |
| 2 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55657 | 0.98539 |
| 3 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54037 | 0.98446 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55564 | 0.98539 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55657 | 0.98539 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55657 | 0.98539 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55564 | 0.98539 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57593 | 0.99331 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55463 | 0.98662 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55564 | 0.98539 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55564 | 0.98539 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55287 | 0.98696 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55463 | 0.98662 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55564 | 0.98539 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58140 | 0.98991 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57913 | 0.99027 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57913 | 0.99027 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58140 | 0.98991 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62817 | 0.99577 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56913 | 0.98833 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58140 | 0.98991 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58140 | 0.98991 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58486 | 0.99085 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56913 | 0.98833 |
| 7 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58140 | 0.98991 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55434 | 0.98406 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55434 | 0.98406 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55434 | 0.98406 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55434 | 0.98406 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58387 | 0.99370 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54933 | 0.98494 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55434 | 0.98406 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55434 | 0.98406 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54957 | 0.98501 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54933 | 0.98494 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55434 | 0.98406 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.03865 | +0.01118 |
| 2 | – | 9 | paired | +0.01609 | +0.00630 |
| 3 | – | 6 | paired | -0.00011 | +0.00537 |
| 4 | backward_elimination | 9 | paired | +0.01516 | +0.00630 |
| 4 | best_party | 9 | paired | +0.01609 | +0.00630 |
| 4 | cost_aware | 9 | paired | +0.01609 | +0.00630 |
| 4 | diversity_selection | 9 | paired | +0.01516 | +0.00630 |
| 4 | dynamic_selection | 9 | paired | +0.03545 | +0.01422 |
| 4 | equal_weights | 9 | paired | +0.01416 | +0.00753 |
| 4 | exhaustive_selection | 9 | paired | +0.01516 | +0.00630 |
| 4 | forward_selection | 9 | paired | +0.01516 | +0.00630 |
| 4 | learned_weights | 9 | paired | +0.01239 | +0.00786 |
| 4 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 9 | paired | +0.01416 | +0.00753 |
| 4 | top_k | 9 | paired | +0.01516 | +0.00630 |
| 7 | backward_elimination | 5 | paired | +0.04092 | +0.01081 |
| 7 | best_party | 5 | paired | +0.03865 | +0.01118 |
| 7 | cost_aware | 5 | paired | +0.03865 | +0.01118 |
| 7 | diversity_selection | 5 | paired | +0.04092 | +0.01081 |
| 7 | dynamic_selection | 5 | paired | +0.08769 | +0.01668 |
| 7 | equal_weights | 5 | paired | +0.02865 | +0.00923 |
| 7 | exhaustive_selection | 5 | paired | +0.04092 | +0.01081 |
| 7 | forward_selection | 5 | paired | +0.04092 | +0.01081 |
| 7 | learned_weights | 5 | paired | +0.04439 | +0.01176 |
| 7 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 7 | threshold | 5 | paired | +0.02865 | +0.00923 |
| 7 | top_k | 5 | paired | +0.04092 | +0.01081 |
| 8 | backward_elimination | 6 | paired | +0.01387 | +0.00497 |
| 8 | best_party | 6 | paired | +0.01387 | +0.00497 |
| 8 | cost_aware | 6 | paired | +0.01387 | +0.00497 |
| 8 | diversity_selection | 6 | paired | +0.01387 | +0.00497 |
| 8 | dynamic_selection | 6 | paired | +0.04339 | +0.01461 |
| 8 | equal_weights | 6 | paired | +0.00885 | +0.00585 |
| 8 | exhaustive_selection | 6 | paired | +0.01387 | +0.00497 |
| 8 | forward_selection | 6 | paired | +0.01387 | +0.00497 |
| 8 | learned_weights | 6 | paired | +0.00909 | +0.00592 |
| 8 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 6 | paired | +0.00885 | +0.00585 |
| 8 | top_k | 6 | paired | +0.01387 | +0.00497 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01722 | +0.00754 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02287 | +0.00748 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01821 | +0.00762 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05551 | +0.01517 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02195 | +0.00851 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01722 | +0.00754 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02287 | +0.00748 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0345 | 0.2377 | – | 8052736 | – |
| 2 | – | – | 0.0537 | 0.1972 | – | 8527872 | – |
| 3 | – | – | 0.0370 | 0.1898 | – | 8478720 | – |
| 4 | – | – | 0.8339 | – | backward_elimination 0.3029, best_party 0.1511, cost_aware 0.1046, diversity_selection 0.2111, dynamic_selection 0.3560, equal_weights 0.2790, exhaustive_selection 0.2988, forward_selection 0.2501, learned_weights 0.3980, stacking 0.3861, threshold 0.3947, top_k 0.2629 | 10518528 | – |
| 5 | – | – | 0.7586 | 0.2615 | – | – | – |
| 6 | – | – | 0.6759 | 0.3645 | – | – | – |
| 7 | – | – | 0.6845 | – | backward_elimination 0.2089, best_party 0.1266, cost_aware 0.1149, diversity_selection 0.2964, dynamic_selection 0.3116, equal_weights 0.2690, exhaustive_selection 0.1875, forward_selection 0.2545, learned_weights 0.3893, stacking 0.4017, threshold 0.3207, top_k 0.2287 | 10354688 | – |
| 8 | – | – | 0.8007 | – | backward_elimination 0.1156, best_party 0.1174, cost_aware 0.0971, diversity_selection 0.0895, dynamic_selection 0.2934, equal_weights 0.2723, exhaustive_selection 0.1015, forward_selection 0.1043, learned_weights 0.3074, stacking 0.2844, threshold 0.2825, top_k 0.1139 | 9949184 | – |
| 9 | – | – | 0.7115 | 0.2285 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
