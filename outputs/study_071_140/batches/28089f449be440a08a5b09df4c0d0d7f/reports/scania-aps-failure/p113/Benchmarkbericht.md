# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61547 | 0.97956 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72244 | 0.98313 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81711 | 0.98656 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84096 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.81574 | 0.98675 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 4 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68438 | 0.98150 |
| 5 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 6 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58087 | 0.97844 |
| 7 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.78000 | 0.98431 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80345 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80345 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80345 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80345 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58744 | 0.97862 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69205 | 0.98188 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80345 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80345 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80333 | 0.98600 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82620 | 0.98700 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80585 | 0.98606 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80345 | 0.98594 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83213 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83213 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83213 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83213 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68299 | 0.98169 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74197 | 0.98388 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83213 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83213 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82730 | 0.98694 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83500 | 0.98750 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82894 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83213 | 0.98700 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.01459 | -0.00138 |
| 1 | best_party | 5 | paired | -0.01459 | -0.00138 |
| 1 | cost_aware | 5 | paired | -0.01459 | -0.00138 |
| 1 | diversity_selection | 5 | paired | -0.01459 | -0.00138 |
| 1 | dynamic_selection | 5 | paired | -0.22532 | -0.00862 |
| 1 | equal_weights | 5 | paired | -0.11836 | -0.00506 |
| 1 | exhaustive_selection | 5 | paired | -0.01459 | -0.00138 |
| 1 | forward_selection | 5 | paired | -0.01459 | -0.00138 |
| 1 | learned_weights | 5 | paired | -0.02368 | -0.00162 |
| 1 | stacking | 5 | paired | +0.00017 | -0.00031 |
| 1 | threshold | 5 | paired | -0.02505 | -0.00144 |
| 1 | top_k | 5 | paired | -0.01459 | -0.00138 |
| 4 | – | 3 | paired | -0.16119 | -0.00687 |
| 6 | – | 5 | paired | -0.25992 | -0.00975 |
| 7 | – | 2 | paired | -0.06802 | -0.00438 |
| 8 | backward_elimination | 2 | paired | -0.04457 | -0.00275 |
| 8 | best_party | 2 | paired | -0.04457 | -0.00275 |
| 8 | cost_aware | 2 | paired | -0.04457 | -0.00275 |
| 8 | diversity_selection | 2 | paired | -0.04457 | -0.00275 |
| 8 | dynamic_selection | 2 | paired | -0.26058 | -0.01006 |
| 8 | equal_weights | 2 | paired | -0.15597 | -0.00681 |
| 8 | exhaustive_selection | 2 | paired | -0.04457 | -0.00275 |
| 8 | forward_selection | 2 | paired | -0.04457 | -0.00275 |
| 8 | learned_weights | 2 | paired | -0.04469 | -0.00269 |
| 8 | stacking | 2 | paired | -0.02183 | -0.00169 |
| 8 | threshold | 2 | paired | -0.04217 | -0.00263 |
| 8 | top_k | 2 | paired | -0.04457 | -0.00275 |
| 9 | backward_elimination | 3 | paired | -0.01344 | -0.00138 |
| 9 | best_party | 3 | paired | -0.01344 | -0.00138 |
| 9 | cost_aware | 3 | paired | -0.01344 | -0.00138 |
| 9 | diversity_selection | 3 | paired | -0.01344 | -0.00138 |
| 9 | dynamic_selection | 3 | paired | -0.16258 | -0.00669 |
| 9 | equal_weights | 3 | paired | -0.10360 | -0.00450 |
| 9 | exhaustive_selection | 3 | paired | -0.01344 | -0.00138 |
| 9 | forward_selection | 3 | paired | -0.01344 | -0.00138 |
| 9 | learned_weights | 3 | paired | -0.01827 | -0.00144 |
| 9 | stacking | 3 | paired | -0.01057 | -0.00087 |
| 9 | threshold | 3 | paired | -0.01663 | -0.00138 |
| 9 | top_k | 3 | paired | -0.01344 | -0.00138 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02795 | -0.00181 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21616 | -0.00846 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01074 | -0.00096 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02888 | -0.00192 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12598 | -0.00546 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02420 | -0.00183 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16305 | -0.00700 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.7200 | – | backward_elimination 0.0166, best_party 0.0157, cost_aware 0.0156, diversity_selection 0.0156, dynamic_selection 0.0918, equal_weights 0.0740, exhaustive_selection 0.0155, forward_selection 0.0155, learned_weights 0.0736, stacking 0.0741, threshold 0.0297, top_k 0.0154 | – | – |
| 2 | – | – | 39.0000 | 0.0655 | – | – | – |
| 3 | – | – | 44.5637 | 0.0707 | – | – | – |
| 4 | – | – | 0.0068 | 0.0284 | – | – | – |
| 5 | – | – | 45.8656 | 0.0763 | – | – | – |
| 6 | – | – | 0.0069 | 0.0283 | – | – | – |
| 7 | – | – | 0.0059 | 0.0259 | – | – | – |
| 8 | – | – | 3.7848 | – | backward_elimination 0.0166, best_party 0.0155, cost_aware 0.0158, diversity_selection 0.0159, dynamic_selection 0.0781, equal_weights 0.0752, exhaustive_selection 0.0153, forward_selection 0.0317, learned_weights 0.0752, stacking 0.0752, threshold 0.0295, top_k 0.0156 | – | – |
| 9 | – | – | 26.7783 | – | backward_elimination 0.0172, best_party 0.0171, cost_aware 0.0152, diversity_selection 0.0155, dynamic_selection 0.0785, equal_weights 0.0770, exhaustive_selection 0.0169, forward_selection 0.0160, learned_weights 0.0768, stacking 0.0768, threshold 0.0301, top_k 0.0160 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
