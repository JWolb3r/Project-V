# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16325 | 0.12005 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13696 | 0.08791 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16325 | 0.12005 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16325 | 0.12005 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22236 | 0.23122 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.04795 | 0.04236 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16325 | 0.12005 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16325 | 0.12005 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13560 | 0.08631 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34166 | 0.61506 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16325 | 0.12005 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16325 | 0.12005 |
| 2 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.04313 | 0.04169 |
| 3 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.02298 | 0.03021 |
| 4 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 5 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.10879 | 0.08070 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.10879 | 0.08070 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13554 | 0.10141 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13554 | 0.10141 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.15563 | 0.19290 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.04961 | 0.04410 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13554 | 0.10141 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13554 | 0.10141 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.05210 | 0.06505 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35024 | 0.62960 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.10879 | 0.08070 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.10879 | 0.08070 |
| 7 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.09105 | 0.06414 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.11207 | 0.09754 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.11207 | 0.09754 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13970 | 0.14309 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13318 | 0.19022 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.09105 | 0.06414 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13970 | 0.14309 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13970 | 0.14309 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.02295 | 0.03094 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32766 | 0.59657 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.11207 | 0.09754 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.11207 | 0.09754 |
| 9 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.12854 | 0.10406 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.03845 | +0.03322 |
| 1 | best_party | 4 | paired | +0.01215 | +0.00108 |
| 1 | cost_aware | 4 | paired | +0.03845 | +0.03322 |
| 1 | diversity_selection | 4 | paired | +0.03845 | +0.03322 |
| 1 | dynamic_selection | 4 | paired | +0.09756 | +0.14439 |
| 1 | equal_weights | 4 | paired | -0.07685 | -0.04447 |
| 1 | exhaustive_selection | 4 | paired | +0.03845 | +0.03322 |
| 1 | forward_selection | 4 | paired | +0.03845 | +0.03322 |
| 1 | learned_weights | 4 | paired | +0.01079 | -0.00052 |
| 1 | stacking | 4 | paired | +0.21686 | +0.52823 |
| 1 | threshold | 4 | paired | +0.03845 | +0.03322 |
| 1 | top_k | 4 | paired | +0.03845 | +0.03322 |
| 2 | – | 7 | paired | -0.08597 | -0.04796 |
| 3 | – | 5 | paired | -0.10534 | -0.05858 |
| 6 | backward_elimination | 7 | paired | -0.02031 | -0.00894 |
| 6 | best_party | 7 | paired | -0.02031 | -0.00894 |
| 6 | cost_aware | 7 | paired | +0.00644 | +0.01176 |
| 6 | diversity_selection | 7 | paired | +0.00644 | +0.01176 |
| 6 | dynamic_selection | 7 | paired | +0.02653 | +0.10325 |
| 6 | equal_weights | 7 | paired | -0.07949 | -0.04555 |
| 6 | exhaustive_selection | 7 | paired | +0.00644 | +0.01176 |
| 6 | forward_selection | 7 | paired | +0.00644 | +0.01176 |
| 6 | learned_weights | 7 | paired | -0.07699 | -0.02459 |
| 6 | stacking | 7 | paired | +0.22114 | +0.53995 |
| 6 | threshold | 7 | paired | -0.02031 | -0.00894 |
| 6 | top_k | 7 | paired | -0.02031 | -0.00894 |
| 8 | backward_elimination | 5 | paired | -0.03726 | -0.02466 |
| 8 | best_party | 5 | paired | -0.01625 | +0.00874 |
| 8 | cost_aware | 5 | paired | -0.01625 | +0.00874 |
| 8 | diversity_selection | 5 | paired | +0.01139 | +0.05430 |
| 8 | dynamic_selection | 5 | paired | +0.00486 | +0.10143 |
| 8 | equal_weights | 5 | paired | -0.03726 | -0.02466 |
| 8 | exhaustive_selection | 5 | paired | +0.01139 | +0.05430 |
| 8 | forward_selection | 5 | paired | +0.01139 | +0.05430 |
| 8 | learned_weights | 5 | paired | -0.10536 | -0.05786 |
| 8 | stacking | 5 | paired | +0.19935 | +0.50778 |
| 8 | threshold | 5 | paired | -0.01625 | +0.00874 |
| 8 | top_k | 5 | paired | -0.01625 | +0.00874 |
| 9 | – | 4 | paired | +0.00374 | +0.01723 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05719 | -0.02766 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04298 | +0.11635 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01876 | +0.03309 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06252 | -0.02977 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01876 | +0.03309 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00637 | -0.00013 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00063 | +0.01101 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01876 | +0.03309 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21245 | +0.52532 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06453 | -0.03823 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00813 | +0.00029 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00063 | +0.01101 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00955 | +0.01791 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6322 | – | backward_elimination 1.3931, best_party 0.8320, cost_aware 1.6696, diversity_selection 1.5625, dynamic_selection 3.7343, equal_weights 3.7909, exhaustive_selection 1.5083, forward_selection 2.0073, learned_weights 3.7190, stacking 3.0527, threshold 1.2811, top_k 1.0779 | 24629248 | – |
| 2 | – | – | 0.1926 | 1.2068 | – | 11702272 | – |
| 3 | – | – | 0.3587 | 1.3276 | – | 14303232 | – |
| 4 | – | – | 6.9297 | 2.0831 | – | – | – |
| 5 | – | – | 4.7639 | 2.8740 | – | – | – |
| 6 | – | – | 5.6090 | – | backward_elimination 0.6064, best_party 0.5804, cost_aware 1.0113, diversity_selection 1.0091, dynamic_selection 2.6065, equal_weights 2.4588, exhaustive_selection 0.8969, forward_selection 1.0559, learned_weights 2.8585, stacking 4.4945, threshold 1.0669, top_k 1.1603 | 19337216 | – |
| 7 | – | – | 3.5740 | 2.4639 | – | – | – |
| 8 | – | – | 6.1504 | – | backward_elimination 4.1817, best_party 1.0787, cost_aware 1.0800, diversity_selection 2.5479, dynamic_selection 6.2479, equal_weights 4.1142, exhaustive_selection 2.4047, forward_selection 2.8826, learned_weights 6.3009, stacking 4.9652, threshold 1.3472, top_k 0.9354 | 19709952 | – |
| 9 | – | – | 0.2568 | 1.0233 | – | 11247616 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
