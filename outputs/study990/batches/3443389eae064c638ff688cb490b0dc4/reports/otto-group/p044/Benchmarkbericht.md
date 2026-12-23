# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 2 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33819 | 0.43956 |
| 2 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 2 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 2 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48128 | 0.62355 |
| 2 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 2 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 2 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 2 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38334 | 0.45871 |
| 2 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53992 | 0.67776 |
| 2 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 2 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44292 | 0.50881 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30231 | 0.41863 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33819 | 0.43956 |
| 7 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30849 | 0.40110 |
| 8 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 8 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33484 | 0.35795 |
| 8 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 8 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 8 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48530 | 0.61239 |
| 8 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 8 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 8 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 8 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35184 | 0.42308 |
| 8 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55791 | 0.68277 |
| 8 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 8 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41780 | 0.46808 |
| 9 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.48836 |
| 9 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.36229 | 0.41282 |
| 9 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.48836 |
| 9 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.48836 |
| 9 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47772 | 0.61522 |
| 9 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.48836 |
| 9 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.48836 |
| 9 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.48836 |
| 9 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38180 | 0.44037 |
| 9 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54633 | 0.67235 |
| 9 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41314 | 0.43964 |
| 9 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.48836 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.08806 | -0.10472 |
| 2 | best_party | 3 | paired | -0.19279 | -0.17397 |
| 2 | cost_aware | 3 | paired | -0.08806 | -0.10472 |
| 2 | diversity_selection | 3 | paired | -0.08806 | -0.10472 |
| 2 | dynamic_selection | 3 | paired | -0.04971 | +0.01002 |
| 2 | equal_weights | 3 | paired | -0.08806 | -0.10472 |
| 2 | exhaustive_selection | 3 | paired | -0.08806 | -0.10472 |
| 2 | forward_selection | 3 | paired | -0.08806 | -0.10472 |
| 2 | learned_weights | 3 | paired | -0.14765 | -0.15482 |
| 2 | stacking | 3 | paired | +0.00894 | +0.06424 |
| 2 | threshold | 3 | paired | -0.08806 | -0.10472 |
| 2 | top_k | 3 | paired | -0.08806 | -0.10472 |
| 4 | – | 1 | paired | -0.22999 | -0.19441 |
| 6 | – | 3 | paired | -0.19279 | -0.17397 |
| 7 | – | 5 | paired | -0.22983 | -0.21606 |
| 8 | backward_elimination | 1 | paired | -0.11449 | -0.14496 |
| 8 | best_party | 1 | paired | -0.19746 | -0.25509 |
| 8 | cost_aware | 1 | paired | -0.11449 | -0.14496 |
| 8 | diversity_selection | 1 | paired | -0.11449 | -0.14496 |
| 8 | dynamic_selection | 1 | paired | -0.04699 | -0.00065 |
| 8 | equal_weights | 1 | paired | -0.11449 | -0.14496 |
| 8 | exhaustive_selection | 1 | paired | -0.11449 | -0.14496 |
| 8 | forward_selection | 1 | paired | -0.11449 | -0.14496 |
| 8 | learned_weights | 1 | paired | -0.18045 | -0.18996 |
| 8 | stacking | 1 | paired | +0.02562 | +0.06973 |
| 8 | threshold | 1 | paired | -0.11449 | -0.14496 |
| 8 | top_k | 1 | paired | -0.11449 | -0.14496 |
| 9 | backward_elimination | 5 | paired | -0.10266 | -0.12880 |
| 9 | best_party | 5 | paired | -0.17602 | -0.20435 |
| 9 | cost_aware | 5 | paired | -0.10266 | -0.12880 |
| 9 | diversity_selection | 5 | paired | -0.10266 | -0.12880 |
| 9 | dynamic_selection | 5 | paired | -0.06059 | -0.00194 |
| 9 | equal_weights | 5 | paired | -0.10266 | -0.12880 |
| 9 | exhaustive_selection | 5 | paired | -0.10266 | -0.12880 |
| 9 | forward_selection | 5 | paired | -0.10266 | -0.12880 |
| 9 | learned_weights | 5 | paired | -0.15652 | -0.17679 |
| 9 | stacking | 5 | paired | +0.00801 | +0.05519 |
| 9 | threshold | 5 | paired | -0.12517 | -0.17752 |
| 9 | top_k | 5 | paired | -0.10266 | -0.12880 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01419 | +0.06305 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18876 | -0.21113 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16154 | -0.17386 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05243 | +0.00248 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10924 | -0.14240 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21754 | -0.19481 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6173 | 0.3331 | – | – | – |
| 2 | – | – | 0.5636 | – | backward_elimination 0.3671, best_party 0.1113, cost_aware 0.3936, diversity_selection 0.3834, dynamic_selection 0.3643, equal_weights 0.3425, exhaustive_selection 0.4641, forward_selection 0.3503, learned_weights 0.3925, stacking 0.3292, threshold 0.4262, top_k 0.3596 | 14118912 | – |
| 3 | – | – | 0.5171 | 0.2563 | – | – | – |
| 4 | – | – | 0.0320 | 0.1426 | – | 3305472 | – |
| 5 | – | – | 0.5889 | 0.2925 | – | – | – |
| 6 | – | – | 0.0329 | 0.1360 | – | 3121152 | – |
| 7 | – | – | 0.0346 | 0.1680 | – | 2514944 | – |
| 8 | – | – | 0.7372 | – | backward_elimination 0.3799, best_party 0.0998, cost_aware 0.2855, diversity_selection 0.2913, dynamic_selection 0.2959, equal_weights 0.2901, exhaustive_selection 0.3078, forward_selection 0.2830, learned_weights 0.2673, stacking 0.2886, threshold 0.2720, top_k 0.2749 | 12460032 | – |
| 9 | – | – | 0.7131 | – | backward_elimination 0.2724, best_party 0.0917, cost_aware 0.4519, diversity_selection 0.3799, dynamic_selection 0.3052, equal_weights 0.3236, exhaustive_selection 0.3149, forward_selection 0.3254, learned_weights 0.2817, stacking 0.3450, threshold 0.2151, top_k 0.3502 | 11591680 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
