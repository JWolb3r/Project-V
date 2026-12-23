# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65606 | 0.73739 |
| 2 | otto-group | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63250 | 0.70087 |
| 2 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65606 | 0.73739 |
| 2 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65606 | 0.73739 |
| 2 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63460 | 0.73691 |
| 2 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65606 | 0.73739 |
| 2 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65606 | 0.73739 |
| 2 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65606 | 0.73739 |
| 2 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66068 | 0.73529 |
| 2 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69836 | 0.76527 |
| 2 | otto-group | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63250 | 0.70087 |
| 2 | otto-group | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65606 | 0.73739 |
| 3 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 4 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 4 | otto-group | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57893 | 0.65651 |
| 4 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 4 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 4 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63178 | 0.73125 |
| 4 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 4 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 4 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 4 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66269 | 0.74144 |
| 4 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69541 | 0.76042 |
| 4 | otto-group | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 4 | otto-group | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58336 | 0.69400 |
| 6 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65933 | 0.74523 |
| 6 | otto-group | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58336 | 0.69400 |
| 6 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65933 | 0.74523 |
| 6 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65933 | 0.74523 |
| 6 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63665 | 0.73998 |
| 6 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65933 | 0.74523 |
| 6 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65933 | 0.74523 |
| 6 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65933 | 0.74523 |
| 6 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.63027 | 0.73037 |
| 6 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.69312 | 0.76632 |
| 6 | otto-group | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58336 | 0.69400 |
| 6 | otto-group | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65933 | 0.74523 |
| 7 | otto-group | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57893 | 0.65651 |
| 8 | otto-group | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49316 | 0.61312 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.05078 | -0.02990 |
| 2 | best_party | 1 | paired | -0.07435 | -0.06642 |
| 2 | cost_aware | 1 | paired | -0.05078 | -0.02990 |
| 2 | diversity_selection | 1 | paired | -0.05078 | -0.02990 |
| 2 | dynamic_selection | 1 | paired | -0.07225 | -0.03038 |
| 2 | equal_weights | 1 | paired | -0.05078 | -0.02990 |
| 2 | exhaustive_selection | 1 | paired | -0.05078 | -0.02990 |
| 2 | forward_selection | 1 | paired | -0.05078 | -0.02990 |
| 2 | learned_weights | 1 | paired | -0.04616 | -0.03200 |
| 2 | stacking | 1 | paired | -0.00848 | -0.00202 |
| 2 | threshold | 1 | paired | -0.07435 | -0.06642 |
| 2 | top_k | 1 | paired | -0.05078 | -0.02990 |
| 4 | backward_elimination | 9 | paired | -0.04617 | -0.02634 |
| 4 | best_party | 9 | paired | -0.12862 | -0.11102 |
| 4 | cost_aware | 9 | paired | -0.04617 | -0.02634 |
| 4 | diversity_selection | 9 | paired | -0.04617 | -0.02634 |
| 4 | dynamic_selection | 9 | paired | -0.07577 | -0.03628 |
| 4 | equal_weights | 9 | paired | -0.04617 | -0.02634 |
| 4 | exhaustive_selection | 9 | paired | -0.04617 | -0.02634 |
| 4 | forward_selection | 9 | paired | -0.04617 | -0.02634 |
| 4 | learned_weights | 9 | paired | -0.04486 | -0.02610 |
| 4 | stacking | 9 | paired | -0.01214 | -0.00711 |
| 4 | threshold | 9 | paired | -0.04617 | -0.02634 |
| 4 | top_k | 9 | paired | -0.04617 | -0.02634 |
| 5 | – | 3 | paired | -0.12477 | -0.07353 |
| 6 | backward_elimination | 3 | paired | -0.04880 | -0.02230 |
| 6 | best_party | 3 | paired | -0.12477 | -0.07353 |
| 6 | cost_aware | 3 | paired | -0.04880 | -0.02230 |
| 6 | diversity_selection | 3 | paired | -0.04880 | -0.02230 |
| 6 | dynamic_selection | 3 | paired | -0.07148 | -0.02755 |
| 6 | equal_weights | 3 | paired | -0.04880 | -0.02230 |
| 6 | exhaustive_selection | 3 | paired | -0.04880 | -0.02230 |
| 6 | forward_selection | 3 | paired | -0.04880 | -0.02230 |
| 6 | learned_weights | 3 | paired | -0.07786 | -0.03717 |
| 6 | stacking | 3 | paired | -0.01501 | -0.00121 |
| 6 | threshold | 3 | paired | -0.12477 | -0.07353 |
| 6 | top_k | 3 | paired | -0.04880 | -0.02230 |
| 7 | – | 9 | paired | -0.12862 | -0.11102 |
| 8 | – | 1 | paired | -0.21369 | -0.15417 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08176 | -0.05543 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05629 | -0.03176 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10924 | -0.08366 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01188 | -0.00345 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15569 | -0.11291 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07317 | -0.03140 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4633 | 5.7931 | – | – | – |
| 2 | – | – | 0.6405 | – | backward_elimination 5.5358, best_party 2.5268, cost_aware 4.9057, diversity_selection 5.4289, dynamic_selection 5.0329, equal_weights 5.3096, exhaustive_selection 5.4137, forward_selection 5.3608, learned_weights 6.6131, stacking 6.2380, threshold 3.2992, top_k 6.9265 | 10682368 | – |
| 3 | – | – | 0.4207 | 4.2893 | – | – | – |
| 4 | – | – | 0.5913 | – | backward_elimination 7.3561, best_party 2.5420, cost_aware 7.3437, diversity_selection 5.8865, dynamic_selection 5.5597, equal_weights 5.7487, exhaustive_selection 4.9896, forward_selection 5.2549, learned_weights 5.5222, stacking 5.3534, threshold 7.4821, top_k 6.7436 | 11644928 | – |
| 5 | – | – | 0.1610 | 2.7167 | – | 1556480 | – |
| 6 | – | – | 0.6257 | – | backward_elimination 6.1901, best_party 4.0723, cost_aware 6.1874, diversity_selection 6.1985, dynamic_selection 5.8885, equal_weights 5.7799, exhaustive_selection 5.6145, forward_selection 7.6989, learned_weights 8.1792, stacking 5.7673, threshold 2.6771, top_k 5.5443 | 11104256 | – |
| 7 | – | – | 0.0924 | 2.9995 | – | 1429504 | – |
| 8 | – | – | 0.1425 | 3.9184 | – | 1679360 | – |
| 9 | – | – | 0.4058 | 3.3655 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
