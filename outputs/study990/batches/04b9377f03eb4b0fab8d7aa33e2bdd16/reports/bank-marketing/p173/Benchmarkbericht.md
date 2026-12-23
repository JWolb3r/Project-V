# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 2 | bank-marketing | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 2 | bank-marketing | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 2 | bank-marketing | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 2 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 2 | bank-marketing | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 2 | bank-marketing | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47078 | 0.88289 |
| 2 | bank-marketing | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61047 | 0.88953 |
| 2 | bank-marketing | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 2 | bank-marketing | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61726 | 0.89052 |
| 3 | bank-marketing | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 6 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.16873 | +0.00487 |
| 2 | backward_elimination | 6 | paired | +0.14833 | +0.00752 |
| 2 | best_party | 6 | paired | +0.14833 | +0.00752 |
| 2 | cost_aware | 6 | paired | +0.14833 | +0.00752 |
| 2 | diversity_selection | 6 | paired | +0.14833 | +0.00752 |
| 2 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 6 | paired | +0.14833 | +0.00752 |
| 2 | forward_selection | 6 | paired | +0.14833 | +0.00752 |
| 2 | learned_weights | 6 | paired | +0.00184 | -0.00011 |
| 2 | stacking | 6 | paired | +0.14154 | +0.00652 |
| 2 | threshold | 6 | paired | +0.14833 | +0.00752 |
| 2 | top_k | 6 | paired | +0.14833 | +0.00752 |
| 3 | – | 9 | paired | -0.16492 | +0.00608 |
| 4 | – | 6 | paired | +0.00000 | +0.00000 |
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
| 8 | backward_elimination | 5 | paired | -0.16873 | +0.00487 |
| 8 | best_party | 5 | paired | -0.16873 | +0.00487 |
| 8 | cost_aware | 5 | paired | -0.16873 | +0.00487 |
| 8 | diversity_selection | 5 | paired | -0.16873 | +0.00487 |
| 8 | dynamic_selection | 5 | paired | -0.16873 | +0.00487 |
| 8 | equal_weights | 5 | paired | -0.16873 | +0.00487 |
| 8 | exhaustive_selection | 5 | paired | -0.16873 | +0.00487 |
| 8 | forward_selection | 5 | paired | -0.16873 | +0.00487 |
| 8 | learned_weights | 5 | paired | -0.16873 | +0.00487 |
| 8 | stacking | 5 | paired | -0.16873 | +0.00487 |
| 8 | threshold | 5 | paired | -0.16873 | +0.00487 |
| 8 | top_k | 5 | paired | -0.16873 | +0.00487 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11060 | +0.00361 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06404 | +0.00582 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06177 | +0.00616 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0208 | 0.0388 | – | 53248 | – |
| 2 | – | – | 83.5703 | – | backward_elimination 0.0258, best_party 0.0377, cost_aware 0.0403, diversity_selection 0.0321, dynamic_selection 0.1298, equal_weights 0.1988, exhaustive_selection 0.0424, forward_selection 0.0413, learned_weights 0.1482, stacking 0.1362, threshold 0.0291, top_k 0.0305 | 5529600 | – |
| 3 | – | – | 0.0188 | 0.0446 | – | 40960 | – |
| 4 | – | – | 0.0186 | 0.0407 | – | 618496 | – |
| 5 | – | – | 29.4872 | 0.0705 | – | – | – |
| 6 | – | – | 0.4307 | 0.0567 | – | – | – |
| 7 | – | – | 1.7504 | – | backward_elimination 0.0266, best_party 0.0227, cost_aware 0.0223, diversity_selection 0.0235, dynamic_selection 0.1317, equal_weights 0.1354, exhaustive_selection 0.0157, forward_selection 0.0226, learned_weights 0.1365, stacking 0.1578, threshold 0.0999, top_k 0.0240 | 5402624 | – |
| 8 | – | – | 2.6861 | – | backward_elimination 0.0284, best_party 0.0185, cost_aware 0.0246, diversity_selection 0.0291, dynamic_selection 0.1540, equal_weights 0.1386, exhaustive_selection 0.0312, forward_selection 0.0289, learned_weights 0.1663, stacking 0.1269, threshold 0.1177, top_k 0.0331 | 5304320 | – |
| 9 | – | – | 27.6102 | 0.0661 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
