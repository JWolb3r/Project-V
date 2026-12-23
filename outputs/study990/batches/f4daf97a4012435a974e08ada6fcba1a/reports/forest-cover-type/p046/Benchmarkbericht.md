# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.09617 | 0.11291 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15361 | 0.11828 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12655 | 0.10545 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15361 | 0.11828 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15361 | 0.11828 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12616 | 0.17323 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.09585 | 0.09468 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15361 | 0.11828 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15361 | 0.11828 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.09401 | 0.11251 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26450 | 0.61703 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12655 | 0.10545 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12655 | 0.10545 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12952 | 0.09541 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.10343 | 0.09486 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12952 | 0.09541 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12952 | 0.09541 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14630 | 0.19153 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.08140 | 0.06292 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12952 | 0.09541 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12952 | 0.09541 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.10266 | 0.09535 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34121 | 0.61410 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.10343 | 0.09486 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12952 | 0.09541 |
| 4 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.06337 | 0.06532 |
| 5 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 6 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14489 | 0.11563 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14005 | 0.07385 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14005 | 0.07385 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14489 | 0.11563 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14584 | 0.15185 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.09003 | 0.09575 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14489 | 0.11563 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14489 | 0.11563 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.11799 | 0.06766 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.25629 | 0.59764 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14005 | 0.07385 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14489 | 0.11563 |
| 8 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14005 | 0.07385 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03293 | +0.02327 |
| 2 | backward_elimination | 9 | paired | +0.02451 | +0.02864 |
| 2 | best_party | 9 | paired | -0.00255 | +0.01581 |
| 2 | cost_aware | 9 | paired | +0.02451 | +0.02864 |
| 2 | diversity_selection | 9 | paired | +0.02451 | +0.02864 |
| 2 | dynamic_selection | 9 | paired | -0.00294 | +0.08359 |
| 2 | equal_weights | 9 | paired | -0.03325 | +0.00503 |
| 2 | exhaustive_selection | 9 | paired | +0.02451 | +0.02864 |
| 2 | forward_selection | 9 | paired | +0.02451 | +0.02864 |
| 2 | learned_weights | 9 | paired | -0.03509 | +0.02287 |
| 2 | stacking | 9 | paired | +0.13540 | +0.52739 |
| 2 | threshold | 9 | paired | -0.00255 | +0.01581 |
| 2 | top_k | 9 | paired | -0.00255 | +0.01581 |
| 3 | backward_elimination | 6 | paired | +0.00121 | +0.00662 |
| 3 | best_party | 6 | paired | -0.02488 | +0.00607 |
| 3 | cost_aware | 6 | paired | +0.00121 | +0.00662 |
| 3 | diversity_selection | 6 | paired | +0.00121 | +0.00662 |
| 3 | dynamic_selection | 6 | paired | +0.01799 | +0.10273 |
| 3 | equal_weights | 6 | paired | -0.04692 | -0.02587 |
| 3 | exhaustive_selection | 6 | paired | +0.00121 | +0.00662 |
| 3 | forward_selection | 6 | paired | +0.00121 | +0.00662 |
| 3 | learned_weights | 6 | paired | -0.02565 | +0.00656 |
| 3 | stacking | 6 | paired | +0.21290 | +0.52530 |
| 3 | threshold | 6 | paired | -0.02488 | +0.00607 |
| 3 | top_k | 6 | paired | +0.00121 | +0.00662 |
| 4 | – | 6 | paired | -0.06494 | -0.02348 |
| 7 | backward_elimination | 5 | paired | +0.02009 | +0.02880 |
| 7 | best_party | 5 | paired | +0.01525 | -0.01298 |
| 7 | cost_aware | 5 | paired | +0.01525 | -0.01298 |
| 7 | diversity_selection | 5 | paired | +0.02009 | +0.02880 |
| 7 | dynamic_selection | 5 | paired | +0.02103 | +0.06502 |
| 7 | equal_weights | 5 | paired | -0.03477 | +0.00892 |
| 7 | exhaustive_selection | 5 | paired | +0.02009 | +0.02880 |
| 7 | forward_selection | 5 | paired | +0.02009 | +0.02880 |
| 7 | learned_weights | 5 | paired | -0.00681 | -0.01917 |
| 7 | stacking | 5 | paired | +0.13149 | +0.51080 |
| 7 | threshold | 5 | paired | +0.01525 | -0.01298 |
| 7 | top_k | 5 | paired | +0.02009 | +0.02880 |
| 8 | – | 5 | paired | +0.01525 | -0.01298 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00625 | +0.01708 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01365 | +0.00743 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01203 | +0.08378 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02252 | +0.00342 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03831 | -0.00397 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00406 | +0.00297 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00406 | +0.00297 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15993 | +0.52117 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02754 | -0.00439 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2007 | 0.8624 | – | 12677120 | – |
| 2 | – | – | 3.3245 | – | backward_elimination 1.7610, best_party 1.2912, cost_aware 2.3591, diversity_selection 1.8477, dynamic_selection 2.8467, equal_weights 2.8218, exhaustive_selection 2.2367, forward_selection 2.3166, learned_weights 2.6570, stacking 2.5818, threshold 0.7624, top_k 0.9505 | 17702912 | – |
| 3 | – | – | 2.5293 | – | backward_elimination 1.9794, best_party 1.7325, cost_aware 1.6740, diversity_selection 2.7014, dynamic_selection 3.3964, equal_weights 3.4141, exhaustive_selection 1.7774, forward_selection 2.1144, learned_weights 3.4925, stacking 2.8679, threshold 0.7451, top_k 2.4309 | 25731072 | – |
| 4 | – | – | 0.4330 | 0.9914 | – | 12894208 | – |
| 5 | – | – | 2.8147 | 1.6398 | – | – | – |
| 6 | – | – | 3.0809 | 1.9696 | – | – | – |
| 7 | – | – | 2.9635 | – | backward_elimination 2.1639, best_party 1.1779, cost_aware 0.8589, diversity_selection 1.8572, dynamic_selection 1.9637, equal_weights 2.5866, exhaustive_selection 2.1399, forward_selection 1.4660, learned_weights 3.3723, stacking 3.1488, threshold 0.9618, top_k 1.9910 | 24940544 | – |
| 8 | – | – | 0.2404 | 1.2342 | – | 18055168 | – |
| 9 | – | – | 3.2564 | 2.1186 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
