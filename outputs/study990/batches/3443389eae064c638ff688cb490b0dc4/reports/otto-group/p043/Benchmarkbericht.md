# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30231 | 0.41863 |
| 3 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 3 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33484 | 0.35795 |
| 3 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 3 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 3 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48530 | 0.61239 |
| 3 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 3 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 3 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 3 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35184 | 0.42308 |
| 3 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55791 | 0.68277 |
| 3 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 3 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41780 | 0.46808 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33819 | 0.43956 |
| 7 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 7 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33819 | 0.43956 |
| 7 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 7 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 7 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48128 | 0.62355 |
| 7 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 7 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 7 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 7 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38334 | 0.45871 |
| 7 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53992 | 0.67776 |
| 7 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 7 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44292 | 0.50881 |
| 8 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43565 | 0.48836 |
| 8 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36229 | 0.41282 |
| 8 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43565 | 0.48836 |
| 8 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43565 | 0.48836 |
| 8 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47772 | 0.61522 |
| 8 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43565 | 0.48836 |
| 8 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43565 | 0.48836 |
| 8 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43565 | 0.48836 |
| 8 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38180 | 0.44037 |
| 8 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54633 | 0.67235 |
| 8 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41314 | 0.43964 |
| 8 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43565 | 0.48836 |
| 9 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30849 | 0.40110 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.22999 | -0.19441 |
| 3 | backward_elimination | 1 | paired | -0.11449 | -0.14496 |
| 3 | best_party | 1 | paired | -0.19746 | -0.25509 |
| 3 | cost_aware | 1 | paired | -0.11449 | -0.14496 |
| 3 | diversity_selection | 1 | paired | -0.11449 | -0.14496 |
| 3 | dynamic_selection | 1 | paired | -0.04699 | -0.00065 |
| 3 | equal_weights | 1 | paired | -0.11449 | -0.14496 |
| 3 | exhaustive_selection | 1 | paired | -0.11449 | -0.14496 |
| 3 | forward_selection | 1 | paired | -0.11449 | -0.14496 |
| 3 | learned_weights | 1 | paired | -0.18045 | -0.18996 |
| 3 | stacking | 1 | paired | +0.02562 | +0.06973 |
| 3 | threshold | 1 | paired | -0.11449 | -0.14496 |
| 3 | top_k | 1 | paired | -0.11449 | -0.14496 |
| 6 | – | 4 | paired | -0.19279 | -0.17397 |
| 7 | backward_elimination | 4 | paired | -0.08806 | -0.10472 |
| 7 | best_party | 4 | paired | -0.19279 | -0.17397 |
| 7 | cost_aware | 4 | paired | -0.08806 | -0.10472 |
| 7 | diversity_selection | 4 | paired | -0.08806 | -0.10472 |
| 7 | dynamic_selection | 4 | paired | -0.04971 | +0.01002 |
| 7 | equal_weights | 4 | paired | -0.08806 | -0.10472 |
| 7 | exhaustive_selection | 4 | paired | -0.08806 | -0.10472 |
| 7 | forward_selection | 4 | paired | -0.08806 | -0.10472 |
| 7 | learned_weights | 4 | paired | -0.14765 | -0.15482 |
| 7 | stacking | 4 | paired | +0.00894 | +0.06424 |
| 7 | threshold | 4 | paired | -0.08806 | -0.10472 |
| 7 | top_k | 4 | paired | -0.08806 | -0.10472 |
| 8 | backward_elimination | 5 | paired | -0.10266 | -0.12880 |
| 8 | best_party | 5 | paired | -0.17602 | -0.20435 |
| 8 | cost_aware | 5 | paired | -0.10266 | -0.12880 |
| 8 | diversity_selection | 5 | paired | -0.10266 | -0.12880 |
| 8 | dynamic_selection | 5 | paired | -0.06059 | -0.00194 |
| 8 | equal_weights | 5 | paired | -0.10266 | -0.12880 |
| 8 | exhaustive_selection | 5 | paired | -0.10266 | -0.12880 |
| 8 | forward_selection | 5 | paired | -0.10266 | -0.12880 |
| 8 | learned_weights | 5 | paired | -0.15652 | -0.17679 |
| 8 | stacking | 5 | paired | +0.00801 | +0.05519 |
| 8 | threshold | 5 | paired | -0.12517 | -0.17752 |
| 8 | top_k | 5 | paired | -0.10266 | -0.12880 |
| 9 | – | 5 | paired | -0.22983 | -0.21606 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01419 | +0.06305 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18876 | -0.21113 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10924 | -0.14240 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21754 | -0.19481 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05243 | +0.00248 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16154 | -0.17386 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10174 | -0.12616 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4616 | 0.3705 | – | – | – |
| 2 | – | – | 0.0282 | 0.1226 | – | 3125248 | – |
| 3 | – | – | 0.4069 | – | backward_elimination 0.3603, best_party 0.1158, cost_aware 0.3300, diversity_selection 0.2649, dynamic_selection 0.2871, equal_weights 0.2981, exhaustive_selection 0.2749, forward_selection 0.2909, learned_weights 0.3358, stacking 0.3292, threshold 0.3466, top_k 0.3827 | 11038720 | – |
| 4 | – | – | 0.5411 | 0.4039 | – | – | – |
| 5 | – | – | 0.4249 | 0.3300 | – | – | – |
| 6 | – | – | 0.0237 | 0.1204 | – | 3112960 | – |
| 7 | – | – | 0.5551 | – | backward_elimination 0.4181, best_party 0.1577, cost_aware 0.2833, diversity_selection 0.3568, dynamic_selection 0.3238, equal_weights 0.4405, exhaustive_selection 0.3547, forward_selection 0.2878, learned_weights 0.3098, stacking 0.3570, threshold 0.2942, top_k 0.6267 | 13537280 | – |
| 8 | – | – | 0.5151 | – | backward_elimination 0.3203, best_party 0.0870, cost_aware 0.3838, diversity_selection 0.2666, dynamic_selection 0.3699, equal_weights 0.3303, exhaustive_selection 0.2538, forward_selection 0.3593, learned_weights 0.4039, stacking 0.3924, threshold 0.2083, top_k 0.3368 | 11407360 | – |
| 9 | – | – | 0.0257 | 0.1330 | – | 1769472 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
