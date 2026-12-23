# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 1 | bank-marketing | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 1 | bank-marketing | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 1 | bank-marketing | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 1 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50836 | 0.88367 |
| 1 | bank-marketing | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55434 | 0.88709 |
| 1 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 1 | bank-marketing | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 1 | bank-marketing | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59721 | 0.89008 |
| 1 | bank-marketing | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62226 | 0.88864 |
| 1 | bank-marketing | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 1 | bank-marketing | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64113 | 0.88798 |
| 2 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 2 | bank-marketing | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 2 | bank-marketing | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 2 | bank-marketing | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 2 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.56662 | 0.88698 |
| 2 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 2 | bank-marketing | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 2 | bank-marketing | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61636 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62395 | 0.88886 |
| 2 | bank-marketing | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 2 | bank-marketing | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 3 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 4 | bank-marketing | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66032 | 0.88754 |
| 5 | bank-marketing | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54732 | 0.87383 |
| 7 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00346 | +0.00984 |
| 1 | best_party | 3 | paired | +0.00346 | +0.00984 |
| 1 | cost_aware | 3 | paired | +0.00346 | +0.00984 |
| 1 | diversity_selection | 3 | paired | +0.00346 | +0.00984 |
| 1 | dynamic_selection | 3 | paired | -0.12930 | +0.00553 |
| 1 | equal_weights | 3 | paired | -0.08333 | +0.00896 |
| 1 | exhaustive_selection | 3 | paired | +0.00346 | +0.00984 |
| 1 | forward_selection | 3 | paired | +0.00346 | +0.00984 |
| 1 | learned_weights | 3 | paired | -0.04045 | +0.01194 |
| 1 | stacking | 3 | paired | -0.01541 | +0.01051 |
| 1 | threshold | 3 | paired | +0.00346 | +0.00984 |
| 1 | top_k | 3 | paired | +0.00346 | +0.00984 |
| 2 | backward_elimination | 8 | paired | +0.19139 | +0.00453 |
| 2 | best_party | 8 | paired | +0.19139 | +0.00453 |
| 2 | cost_aware | 8 | paired | +0.19139 | +0.00453 |
| 2 | diversity_selection | 8 | paired | +0.19139 | +0.00453 |
| 2 | dynamic_selection | 8 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 8 | paired | +0.09769 | +0.00398 |
| 2 | exhaustive_selection | 8 | paired | +0.19139 | +0.00453 |
| 2 | forward_selection | 8 | paired | +0.19139 | +0.00453 |
| 2 | learned_weights | 8 | paired | +0.14742 | +0.00597 |
| 2 | stacking | 8 | paired | +0.15502 | +0.00586 |
| 2 | threshold | 8 | paired | +0.19139 | +0.00453 |
| 2 | top_k | 8 | paired | +0.19139 | +0.00453 |
| 4 | – | 8 | paired | +0.19139 | +0.00453 |
| 5 | – | 9 | paired | -0.16492 | +0.00608 |
| 6 | – | 3 | paired | -0.09034 | -0.00431 |
| 7 | backward_elimination | 9 | paired | -0.16492 | +0.00608 |
| 7 | best_party | 9 | paired | -0.16492 | +0.00608 |
| 7 | cost_aware | 9 | paired | -0.16492 | +0.00608 |
| 7 | diversity_selection | 9 | paired | -0.16492 | +0.00608 |
| 7 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 7 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 7 | exhaustive_selection | 9 | paired | -0.16492 | +0.00608 |
| 7 | forward_selection | 9 | paired | -0.16492 | +0.00608 |
| 7 | learned_weights | 9 | paired | -0.16492 | +0.00608 |
| 7 | stacking | 9 | paired | -0.16492 | +0.00608 |
| 7 | threshold | 9 | paired | -0.16492 | +0.00608 |
| 7 | top_k | 9 | paired | -0.16492 | +0.00608 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00844 | +0.00748 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09807 | +0.00387 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02129 | +0.00210 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01931 | +0.00800 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00998 | +0.00682 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05019 | +0.00634 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 37.5582 | – | backward_elimination 0.0315, best_party 0.0533, cost_aware 0.0578, diversity_selection 0.0435, dynamic_selection 0.1002, equal_weights 0.1040, exhaustive_selection 0.0388, forward_selection 0.0366, learned_weights 0.0821, stacking 0.0905, threshold 0.0486, top_k 0.0477 | 5312512 | – |
| 2 | – | – | 38.7411 | – | backward_elimination 0.0396, best_party 0.0477, cost_aware 0.0436, diversity_selection 0.0369, dynamic_selection 0.0773, equal_weights 0.0759, exhaustive_selection 0.0439, forward_selection 0.0402, learned_weights 0.0695, stacking 0.0812, threshold 0.0335, top_k 0.0330 | 5214208 | – |
| 3 | – | – | 21.4315 | 0.0489 | – | – | – |
| 4 | – | – | 0.0348 | 0.0473 | – | 815104 | – |
| 5 | – | – | 0.0157 | 0.0378 | – | 249856 | – |
| 6 | – | – | 0.0361 | 0.0409 | – | 40960 | – |
| 7 | – | – | 0.6201 | – | backward_elimination 0.0345, best_party 0.0283, cost_aware 0.0300, diversity_selection 0.0283, dynamic_selection 0.0673, equal_weights 0.0644, exhaustive_selection 0.0282, forward_selection 0.0303, learned_weights 0.0654, stacking 0.1196, threshold 0.0998, top_k 0.0368 | 5529600 | – |
| 8 | – | – | 0.2850 | 0.0482 | – | – | – |
| 9 | – | – | 19.9660 | 0.0523 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
