# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65933 | 0.74523 |
| 1 | otto-group | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58336 | 0.69400 |
| 1 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65933 | 0.74523 |
| 1 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65933 | 0.74523 |
| 1 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63665 | 0.73998 |
| 1 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65933 | 0.74523 |
| 1 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65933 | 0.74523 |
| 1 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65933 | 0.74523 |
| 1 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63027 | 0.73037 |
| 1 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69312 | 0.76632 |
| 1 | otto-group | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58336 | 0.69400 |
| 1 | otto-group | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65933 | 0.74523 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65606 | 0.73739 |
| 3 | otto-group | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63250 | 0.70087 |
| 3 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65606 | 0.73739 |
| 3 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65606 | 0.73739 |
| 3 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63460 | 0.73691 |
| 3 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65606 | 0.73739 |
| 3 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65606 | 0.73739 |
| 3 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65606 | 0.73739 |
| 3 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66068 | 0.73529 |
| 3 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69836 | 0.76527 |
| 3 | otto-group | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63250 | 0.70087 |
| 3 | otto-group | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65606 | 0.73739 |
| 4 | otto-group | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58336 | 0.69400 |
| 5 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57893 | 0.65651 |
| 5 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63178 | 0.73125 |
| 5 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66269 | 0.74144 |
| 5 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69541 | 0.76042 |
| 5 | otto-group | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 5 | otto-group | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66138 | 0.74119 |
| 6 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 7 | otto-group | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49316 | 0.61312 |
| 8 | otto-group | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57893 | 0.65651 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.04880 | -0.02230 |
| 1 | best_party | 6 | paired | -0.12477 | -0.07353 |
| 1 | cost_aware | 6 | paired | -0.04880 | -0.02230 |
| 1 | diversity_selection | 6 | paired | -0.04880 | -0.02230 |
| 1 | dynamic_selection | 6 | paired | -0.07148 | -0.02755 |
| 1 | equal_weights | 6 | paired | -0.04880 | -0.02230 |
| 1 | exhaustive_selection | 6 | paired | -0.04880 | -0.02230 |
| 1 | forward_selection | 6 | paired | -0.04880 | -0.02230 |
| 1 | learned_weights | 6 | paired | -0.07786 | -0.03717 |
| 1 | stacking | 6 | paired | -0.01501 | -0.00121 |
| 1 | threshold | 6 | paired | -0.12477 | -0.07353 |
| 1 | top_k | 6 | paired | -0.04880 | -0.02230 |
| 3 | backward_elimination | 2 | paired | -0.05078 | -0.02990 |
| 3 | best_party | 2 | paired | -0.07435 | -0.06642 |
| 3 | cost_aware | 2 | paired | -0.05078 | -0.02990 |
| 3 | diversity_selection | 2 | paired | -0.05078 | -0.02990 |
| 3 | dynamic_selection | 2 | paired | -0.07225 | -0.03038 |
| 3 | equal_weights | 2 | paired | -0.05078 | -0.02990 |
| 3 | exhaustive_selection | 2 | paired | -0.05078 | -0.02990 |
| 3 | forward_selection | 2 | paired | -0.05078 | -0.02990 |
| 3 | learned_weights | 2 | paired | -0.04616 | -0.03200 |
| 3 | stacking | 2 | paired | -0.00848 | -0.00202 |
| 3 | threshold | 2 | paired | -0.07435 | -0.06642 |
| 3 | top_k | 2 | paired | -0.05078 | -0.02990 |
| 4 | – | 6 | paired | -0.12477 | -0.07353 |
| 5 | backward_elimination | 9 | paired | -0.04617 | -0.02634 |
| 5 | best_party | 9 | paired | -0.12862 | -0.11102 |
| 5 | cost_aware | 9 | paired | -0.04617 | -0.02634 |
| 5 | diversity_selection | 9 | paired | -0.04617 | -0.02634 |
| 5 | dynamic_selection | 9 | paired | -0.07577 | -0.03628 |
| 5 | equal_weights | 9 | paired | -0.04617 | -0.02634 |
| 5 | exhaustive_selection | 9 | paired | -0.04617 | -0.02634 |
| 5 | forward_selection | 9 | paired | -0.04617 | -0.02634 |
| 5 | learned_weights | 9 | paired | -0.04486 | -0.02610 |
| 5 | stacking | 9 | paired | -0.01214 | -0.00711 |
| 5 | threshold | 9 | paired | -0.04617 | -0.02634 |
| 5 | top_k | 9 | paired | -0.04617 | -0.02634 |
| 7 | – | 2 | paired | -0.21369 | -0.15417 |
| 8 | – | 9 | paired | -0.12862 | -0.11102 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08176 | -0.05543 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01188 | -0.00345 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05629 | -0.03176 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04859 | -0.02618 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07317 | -0.03140 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15569 | -0.11291 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10924 | -0.08366 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4373 | – | backward_elimination 6.2067, best_party 3.4874, cost_aware 7.4680, diversity_selection 6.7976, dynamic_selection 7.6890, equal_weights 7.5051, exhaustive_selection 5.1059, forward_selection 6.5001, learned_weights 6.1953, stacking 5.0044, threshold 4.1556, top_k 7.5641 | 10735616 | – |
| 2 | – | – | 0.4002 | 4.0378 | – | – | – |
| 3 | – | – | 0.5269 | – | backward_elimination 7.1768, best_party 3.4556, cost_aware 6.5573, diversity_selection 6.0719, dynamic_selection 8.0879, equal_weights 6.0863, exhaustive_selection 7.1017, forward_selection 7.0711, learned_weights 6.9060, stacking 6.3345, threshold 2.6157, top_k 7.2984 | 11091968 | – |
| 4 | – | – | 0.0773 | 2.9692 | – | 1605632 | – |
| 5 | – | – | 0.3535 | – | backward_elimination 5.6304, best_party 2.5437, cost_aware 5.5188, diversity_selection 7.0398, dynamic_selection 6.6812, equal_weights 6.3190, exhaustive_selection 6.9887, forward_selection 5.4603, learned_weights 5.0723, stacking 5.8093, threshold 6.9981, top_k 6.1418 | 11563008 | – |
| 6 | – | – | 0.3889 | 4.8449 | – | – | – |
| 7 | – | – | 0.0731 | 3.7596 | – | 1306624 | – |
| 8 | – | – | 0.0837 | 3.8123 | – | 1499136 | – |
| 9 | – | – | 0.2673 | 3.6125 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
