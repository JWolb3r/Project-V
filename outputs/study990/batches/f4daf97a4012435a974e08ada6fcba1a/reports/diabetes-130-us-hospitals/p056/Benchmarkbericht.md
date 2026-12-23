# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34759 | 0.37635 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34706 | 0.43218 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36671 | 0.40238 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36671 | 0.40238 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32542 | 0.46443 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30081 | 0.33754 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36671 | 0.40238 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36671 | 0.40238 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34641 | 0.40492 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32974 | 0.54497 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34706 | 0.43218 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36671 | 0.40238 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30224 | 0.39899 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30224 | 0.39899 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30224 | 0.39899 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29813 | 0.33123 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35975 | 0.43181 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.11013 | 0.14086 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30224 | 0.39899 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30224 | 0.39899 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25296 | 0.29224 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28734 | 0.54208 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30224 | 0.39899 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30224 | 0.39899 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.12809 | 0.14794 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25559 | 0.28488 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34706 | 0.43218 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24756 | 0.24351 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23345 | 0.23243 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24756 | 0.24351 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24756 | 0.24351 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32971 | 0.34573 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.09189 | 0.12400 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24756 | 0.24351 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24756 | 0.24351 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21816 | 0.21415 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25121 | 0.54126 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23345 | 0.23243 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23345 | 0.23243 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.10340 | +0.13344 |
| 2 | best_party | 1 | paired | +0.10286 | +0.18927 |
| 2 | cost_aware | 1 | paired | +0.12251 | +0.15947 |
| 2 | diversity_selection | 1 | paired | +0.12251 | +0.15947 |
| 2 | dynamic_selection | 1 | paired | +0.08123 | +0.22152 |
| 2 | equal_weights | 1 | paired | +0.05662 | +0.09464 |
| 2 | exhaustive_selection | 1 | paired | +0.12251 | +0.15947 |
| 2 | forward_selection | 1 | paired | +0.12251 | +0.15947 |
| 2 | learned_weights | 1 | paired | +0.10221 | +0.16202 |
| 2 | stacking | 1 | paired | +0.08555 | +0.30206 |
| 2 | threshold | 1 | paired | +0.10286 | +0.18927 |
| 2 | top_k | 1 | paired | +0.12251 | +0.15947 |
| 3 | backward_elimination | 6 | paired | +0.08959 | +0.18089 |
| 3 | best_party | 6 | paired | +0.08959 | +0.18089 |
| 3 | cost_aware | 6 | paired | +0.08959 | +0.18089 |
| 3 | diversity_selection | 6 | paired | +0.08548 | +0.11312 |
| 3 | dynamic_selection | 6 | paired | +0.14711 | +0.21371 |
| 3 | equal_weights | 6 | paired | -0.10252 | -0.07724 |
| 3 | exhaustive_selection | 6 | paired | +0.08959 | +0.18089 |
| 3 | forward_selection | 6 | paired | +0.08959 | +0.18089 |
| 3 | learned_weights | 6 | paired | +0.04031 | +0.07413 |
| 3 | stacking | 6 | paired | +0.07469 | +0.32397 |
| 3 | threshold | 6 | paired | +0.08959 | +0.18089 |
| 3 | top_k | 6 | paired | +0.08959 | +0.18089 |
| 4 | – | 8 | paired | -0.07607 | -0.06000 |
| 5 | – | 6 | paired | +0.04295 | +0.06678 |
| 7 | – | 1 | paired | +0.10286 | +0.18927 |
| 9 | backward_elimination | 8 | paired | +0.04340 | +0.03557 |
| 9 | best_party | 8 | paired | +0.02929 | +0.02448 |
| 9 | cost_aware | 8 | paired | +0.04340 | +0.03557 |
| 9 | diversity_selection | 8 | paired | +0.04340 | +0.03557 |
| 9 | dynamic_selection | 8 | paired | +0.12555 | +0.13779 |
| 9 | equal_weights | 8 | paired | -0.11227 | -0.08395 |
| 9 | exhaustive_selection | 8 | paired | +0.04340 | +0.03557 |
| 9 | forward_selection | 8 | paired | +0.04340 | +0.03557 |
| 9 | learned_weights | 8 | paired | +0.01400 | +0.00621 |
| 9 | stacking | 8 | paired | +0.04705 | +0.33332 |
| 9 | threshold | 8 | paired | +0.02929 | +0.02448 |
| 9 | top_k | 8 | paired | +0.02929 | +0.02448 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07879 | +0.11663 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06910 | +0.31978 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07391 | +0.13155 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07391 | +0.13155 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08380 | +0.10272 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02325 | +0.06535 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08517 | +0.12531 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05272 | -0.02218 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08517 | +0.12531 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11796 | +0.19101 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08517 | +0.12531 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08047 | +0.12162 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05217 | +0.08079 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.4403 | 1.1280 | – | – | – |
| 2 | – | – | 1.7016 | – | backward_elimination 0.4620, best_party 0.2587, cost_aware 0.4514, diversity_selection 0.4469, dynamic_selection 1.2093, equal_weights 1.5918, exhaustive_selection 0.5705, forward_selection 0.4072, learned_weights 1.2355, stacking 1.1085, threshold 0.3145, top_k 0.5021 | 99147776 | – |
| 3 | – | – | 1.7075 | – | backward_elimination 0.2600, best_party 0.3156, cost_aware 0.2838, diversity_selection 0.4348, dynamic_selection 1.1481, equal_weights 1.1650, exhaustive_selection 0.2819, forward_selection 0.3004, learned_weights 1.2541, stacking 1.5803, threshold 0.3514, top_k 0.3438 | 90312704 | – |
| 4 | – | – | 0.0343 | 0.3477 | – | 12238848 | – |
| 5 | – | – | 0.0280 | 0.2065 | – | 13930496 | – |
| 6 | – | – | 4.3536 | 1.0589 | – | – | – |
| 7 | – | – | 0.0287 | 0.3517 | – | 12308480 | – |
| 8 | – | – | 4.4212 | 0.9585 | – | – | – |
| 9 | – | – | 1.7225 | – | backward_elimination 0.4879, best_party 0.2661, cost_aware 0.4004, diversity_selection 0.4021, dynamic_selection 1.2155, equal_weights 1.2155, exhaustive_selection 0.4409, forward_selection 0.5158, learned_weights 1.1452, stacking 1.2448, threshold 0.2802, top_k 0.2540 | 89030656 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
