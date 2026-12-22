# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40632 | 0.68096 |
| 2 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 3 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86153 | 0.87093 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88194 | 0.89192 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88382 | 0.89373 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89245 | 0.90303 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87334 | 0.88285 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87662 | 0.88627 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87330 | 0.88281 |
| 7 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86812 | 0.87764 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86812 | 0.87764 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86812 | 0.87764 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87782 | 0.88775 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87450 | 0.88429 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88516 | 0.89547 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86812 | 0.87764 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86812 | 0.87764 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86819 | 0.87771 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87008 | 0.87970 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86812 | 0.87764 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86812 | 0.87764 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87597 | 0.88576 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86153 | 0.87093 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86153 | 0.87093 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87597 | 0.88576 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87677 | 0.88641 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88786 | 0.89806 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87597 | 0.88576 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87597 | 0.88576 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86157 | 0.87097 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87105 | 0.88060 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86153 | 0.87093 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86153 | 0.87093 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.45952 | -0.19418 |
| 2 | – | 4 | paired | +0.00729 | +0.00761 |
| 5 | – | 3 | paired | -0.00465 | -0.00446 |
| 6 | backward_elimination | 4 | paired | +0.00729 | +0.00761 |
| 6 | best_party | 4 | paired | +0.00729 | +0.00761 |
| 6 | cost_aware | 4 | paired | +0.00729 | +0.00761 |
| 6 | diversity_selection | 4 | paired | +0.01593 | +0.01673 |
| 6 | dynamic_selection | 4 | paired | +0.01781 | +0.01854 |
| 6 | equal_weights | 4 | paired | +0.02644 | +0.02784 |
| 6 | exhaustive_selection | 4 | paired | +0.00729 | +0.00761 |
| 6 | forward_selection | 4 | paired | +0.00729 | +0.00761 |
| 6 | learned_weights | 4 | paired | +0.00733 | +0.00765 |
| 6 | stacking | 4 | paired | +0.01061 | +0.01108 |
| 6 | threshold | 4 | paired | +0.00729 | +0.00761 |
| 6 | top_k | 4 | paired | +0.00729 | +0.00761 |
| 8 | backward_elimination | 7 | paired | +0.00228 | +0.00250 |
| 8 | best_party | 7 | paired | +0.00228 | +0.00250 |
| 8 | cost_aware | 7 | paired | +0.00228 | +0.00250 |
| 8 | diversity_selection | 7 | paired | +0.01198 | +0.01261 |
| 8 | dynamic_selection | 7 | paired | +0.00866 | +0.00915 |
| 8 | equal_weights | 7 | paired | +0.01932 | +0.02033 |
| 8 | exhaustive_selection | 7 | paired | +0.00228 | +0.00250 |
| 8 | forward_selection | 7 | paired | +0.00228 | +0.00250 |
| 8 | learned_weights | 7 | paired | +0.00235 | +0.00257 |
| 8 | stacking | 7 | paired | +0.00424 | +0.00456 |
| 8 | threshold | 7 | paired | +0.00228 | +0.00250 |
| 8 | top_k | 7 | paired | +0.00228 | +0.00250 |
| 9 | backward_elimination | 3 | paired | +0.00979 | +0.01037 |
| 9 | best_party | 3 | paired | -0.00465 | -0.00446 |
| 9 | cost_aware | 3 | paired | -0.00465 | -0.00446 |
| 9 | diversity_selection | 3 | paired | +0.00979 | +0.01037 |
| 9 | dynamic_selection | 3 | paired | +0.01059 | +0.01102 |
| 9 | equal_weights | 3 | paired | +0.02168 | +0.02266 |
| 9 | exhaustive_selection | 3 | paired | +0.00979 | +0.01037 |
| 9 | forward_selection | 3 | paired | +0.00979 | +0.01037 |
| 9 | learned_weights | 3 | paired | -0.00461 | -0.00442 |
| 9 | stacking | 3 | paired | +0.00487 | +0.00521 |
| 9 | threshold | 3 | paired | -0.00465 | -0.00446 |
| 9 | top_k | 3 | paired | -0.00465 | -0.00446 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00657 | +0.00695 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01235 | +0.01290 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01257 | +0.01324 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00169 | +0.00194 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15229 | -0.06368 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00164 | +0.00189 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02248 | +0.02361 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00645 | +0.00683 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00164 | +0.00189 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00164 | +0.00189 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00645 | +0.00683 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00645 | +0.00683 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00164 | +0.00189 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0098 | 0.3136 | – | – | – |
| 2 | – | – | 0.0098 | 0.3738 | – | – | – |
| 3 | – | – | 7.5859 | 0.4534 | – | – | – |
| 4 | – | – | 4.7371 | 0.3836 | – | – | – |
| 5 | – | – | 0.0097 | 0.4543 | – | – | – |
| 6 | – | – | 4.8052 | – | backward_elimination 0.3519, best_party 0.3084, cost_aware 0.2874, diversity_selection 0.4964, dynamic_selection 0.7463, equal_weights 0.7955, exhaustive_selection 0.2845, forward_selection 0.2585, learned_weights 0.7915, stacking 0.7517, threshold 0.2920, top_k 0.3056 | – | – |
| 7 | – | – | 11.8701 | 0.5731 | – | – | – |
| 8 | – | – | 7.9033 | – | backward_elimination 0.3146, best_party 0.3061, cost_aware 0.2908, diversity_selection 0.5679, dynamic_selection 0.8542, equal_weights 0.8969, exhaustive_selection 0.3558, forward_selection 0.3240, learned_weights 1.0183, stacking 1.0258, threshold 0.3918, top_k 0.3146 | – | – |
| 9 | – | – | 6.2602 | – | backward_elimination 0.6032, best_party 0.3265, cost_aware 0.3394, diversity_selection 0.7067, dynamic_selection 0.8609, equal_weights 0.7890, exhaustive_selection 0.5518, forward_selection 0.6202, learned_weights 0.9436, stacking 1.0304, threshold 0.3110, top_k 0.3186 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
