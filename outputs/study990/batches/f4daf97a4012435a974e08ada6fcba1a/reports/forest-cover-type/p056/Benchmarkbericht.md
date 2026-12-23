# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.04313 | 0.04169 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.09105 | 0.06414 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.11207 | 0.09754 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.11207 | 0.09754 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13970 | 0.14309 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13318 | 0.19022 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.09105 | 0.06414 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13970 | 0.14309 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13970 | 0.14309 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.02295 | 0.03094 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32766 | 0.59657 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.11207 | 0.09754 |
| 2 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.11207 | 0.09754 |
| 3 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16325 | 0.12005 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13696 | 0.08791 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16325 | 0.12005 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16325 | 0.12005 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22236 | 0.23122 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.04795 | 0.04236 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16325 | 0.12005 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16325 | 0.12005 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13560 | 0.08631 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34166 | 0.61506 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16325 | 0.12005 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16325 | 0.12005 |
| 5 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 6 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.02298 | 0.03021 |
| 7 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.12854 | 0.10406 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.10879 | 0.08070 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.10879 | 0.08070 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13554 | 0.10141 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13554 | 0.10141 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.15563 | 0.19290 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.04961 | 0.04410 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13554 | 0.10141 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.13554 | 0.10141 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.05210 | 0.06505 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35024 | 0.62960 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.10879 | 0.08070 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.10879 | 0.08070 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.08597 | -0.04796 |
| 2 | backward_elimination | 5 | paired | -0.03726 | -0.02466 |
| 2 | best_party | 5 | paired | -0.01625 | +0.00874 |
| 2 | cost_aware | 5 | paired | -0.01625 | +0.00874 |
| 2 | diversity_selection | 5 | paired | +0.01139 | +0.05430 |
| 2 | dynamic_selection | 5 | paired | +0.00486 | +0.10143 |
| 2 | equal_weights | 5 | paired | -0.03726 | -0.02466 |
| 2 | exhaustive_selection | 5 | paired | +0.01139 | +0.05430 |
| 2 | forward_selection | 5 | paired | +0.01139 | +0.05430 |
| 2 | learned_weights | 5 | paired | -0.10536 | -0.05786 |
| 2 | stacking | 5 | paired | +0.19935 | +0.50778 |
| 2 | threshold | 5 | paired | -0.01625 | +0.00874 |
| 2 | top_k | 5 | paired | -0.01625 | +0.00874 |
| 4 | backward_elimination | 3 | paired | +0.03845 | +0.03322 |
| 4 | best_party | 3 | paired | +0.01215 | +0.00108 |
| 4 | cost_aware | 3 | paired | +0.03845 | +0.03322 |
| 4 | diversity_selection | 3 | paired | +0.03845 | +0.03322 |
| 4 | dynamic_selection | 3 | paired | +0.09756 | +0.14439 |
| 4 | equal_weights | 3 | paired | -0.07685 | -0.04447 |
| 4 | exhaustive_selection | 3 | paired | +0.03845 | +0.03322 |
| 4 | forward_selection | 3 | paired | +0.03845 | +0.03322 |
| 4 | learned_weights | 3 | paired | +0.01079 | -0.00052 |
| 4 | stacking | 3 | paired | +0.21686 | +0.52823 |
| 4 | threshold | 3 | paired | +0.03845 | +0.03322 |
| 4 | top_k | 3 | paired | +0.03845 | +0.03322 |
| 6 | – | 5 | paired | -0.10534 | -0.05858 |
| 7 | – | 3 | paired | +0.00374 | +0.01723 |
| 9 | backward_elimination | 8 | paired | -0.02031 | -0.00894 |
| 9 | best_party | 8 | paired | -0.02031 | -0.00894 |
| 9 | cost_aware | 8 | paired | +0.00644 | +0.01176 |
| 9 | diversity_selection | 8 | paired | +0.00644 | +0.01176 |
| 9 | dynamic_selection | 8 | paired | +0.02653 | +0.10325 |
| 9 | equal_weights | 8 | paired | -0.07949 | -0.04555 |
| 9 | exhaustive_selection | 8 | paired | +0.00644 | +0.01176 |
| 9 | forward_selection | 8 | paired | +0.00644 | +0.01176 |
| 9 | learned_weights | 8 | paired | -0.07699 | -0.02459 |
| 9 | stacking | 8 | paired | +0.22114 | +0.53995 |
| 9 | threshold | 8 | paired | -0.02031 | -0.00894 |
| 9 | top_k | 8 | paired | -0.02031 | -0.00894 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04298 | +0.11635 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01876 | +0.03309 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01876 | +0.03309 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00637 | -0.00013 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00955 | +0.01791 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06453 | -0.03823 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05719 | -0.02766 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00063 | +0.01101 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00063 | +0.01101 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06252 | -0.02977 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01876 | +0.03309 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00813 | +0.00029 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.21245 | +0.52532 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2619 | 1.6697 | – | 16760832 | – |
| 2 | – | – | 6.2996 | – | backward_elimination 2.9041, best_party 0.8645, cost_aware 1.0217, diversity_selection 3.2150, dynamic_selection 3.6001, equal_weights 4.0689, exhaustive_selection 2.6107, forward_selection 3.1306, learned_weights 5.7520, stacking 4.4169, threshold 0.7640, top_k 0.8238 | 26857472 | – |
| 3 | – | – | 4.6437 | 2.4870 | – | – | – |
| 4 | – | – | 6.5663 | – | backward_elimination 2.8311, best_party 0.5978, cost_aware 2.1257, diversity_selection 2.3744, dynamic_selection 5.8473, equal_weights 4.7682, exhaustive_selection 2.3488, forward_selection 2.0787, learned_weights 5.3689, stacking 3.6069, threshold 1.9348, top_k 2.7095 | 24784896 | – |
| 5 | – | – | 4.9375 | 2.3048 | – | – | – |
| 6 | – | – | 0.2750 | 1.1109 | – | 15065088 | – |
| 7 | – | – | 0.2461 | 2.1799 | – | 19456000 | – |
| 8 | – | – | 4.4378 | 2.1397 | – | – | – |
| 9 | – | – | 6.4272 | – | backward_elimination 1.3294, best_party 1.3316, cost_aware 1.6725, diversity_selection 1.1053, dynamic_selection 5.8100, equal_weights 4.8999, exhaustive_selection 2.3747, forward_selection 2.1681, learned_weights 5.4124, stacking 5.5803, threshold 1.2453, top_k 0.9447 | 17588224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
