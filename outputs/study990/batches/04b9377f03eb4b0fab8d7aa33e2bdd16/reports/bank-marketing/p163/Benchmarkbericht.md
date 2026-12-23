# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55419 | 0.87758 |
| 2 | bank-marketing | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60456 | 0.89074 |
| 3 | bank-marketing | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60456 | 0.89074 |
| 3 | bank-marketing | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60456 | 0.89074 |
| 3 | bank-marketing | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60456 | 0.89074 |
| 3 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47452 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48746 | 0.88389 |
| 3 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60456 | 0.89074 |
| 3 | bank-marketing | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60456 | 0.89074 |
| 3 | bank-marketing | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58203 | 0.88997 |
| 3 | bank-marketing | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61032 | 0.88897 |
| 3 | bank-marketing | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52786 | 0.88709 |
| 3 | bank-marketing | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60456 | 0.89074 |
| 4 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 6 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47499 | 0.88168 |
| 8 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |
| 9 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |
| 9 | bank-marketing | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |
| 9 | bank-marketing | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |
| 9 | bank-marketing | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |
| 9 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |
| 9 | bank-marketing | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |
| 9 | bank-marketing | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52145 | 0.88234 |
| 9 | bank-marketing | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55029 | 0.88179 |
| 9 | bank-marketing | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |
| 9 | bank-marketing | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65340 | 0.86929 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.07966 | +0.00066 |
| 2 | – | 6 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 5 | paired | -0.03311 | +0.01261 |
| 3 | best_party | 5 | paired | -0.03311 | +0.01261 |
| 3 | cost_aware | 5 | paired | -0.03311 | +0.01261 |
| 3 | diversity_selection | 5 | paired | -0.03311 | +0.01261 |
| 3 | dynamic_selection | 5 | paired | -0.16314 | +0.00487 |
| 3 | equal_weights | 5 | paired | -0.15020 | +0.00575 |
| 3 | exhaustive_selection | 5 | paired | -0.03311 | +0.01261 |
| 3 | forward_selection | 5 | paired | -0.03311 | +0.01261 |
| 3 | learned_weights | 5 | paired | -0.05564 | +0.01183 |
| 3 | stacking | 5 | paired | -0.02734 | +0.01084 |
| 3 | threshold | 5 | paired | -0.10981 | +0.00896 |
| 3 | top_k | 5 | paired | -0.03311 | +0.01261 |
| 4 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 4 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 4 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 4 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 4 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 7 | – | 5 | paired | -0.16267 | +0.00354 |
| 9 | backward_elimination | 8 | paired | +0.01955 | -0.00763 |
| 9 | best_party | 8 | paired | +0.01955 | -0.00763 |
| 9 | cost_aware | 8 | paired | +0.01955 | -0.00763 |
| 9 | diversity_selection | 8 | paired | +0.01955 | -0.00763 |
| 9 | dynamic_selection | 8 | paired | -0.16492 | +0.00608 |
| 9 | equal_weights | 8 | paired | -0.16492 | +0.00608 |
| 9 | exhaustive_selection | 8 | paired | +0.01955 | -0.00763 |
| 9 | forward_selection | 8 | paired | +0.01955 | -0.00763 |
| 9 | learned_weights | 8 | paired | -0.11240 | +0.00542 |
| 9 | stacking | 8 | paired | -0.08356 | +0.00487 |
| 9 | threshold | 8 | paired | +0.01955 | -0.00763 |
| 9 | top_k | 8 | paired | +0.01955 | -0.00763 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05601 | +0.00575 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00166 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00166 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00166 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08078 | +0.00140 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10504 | +0.00394 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00166 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00166 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03009 | +0.00044 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10935 | +0.00365 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03697 | +0.00523 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00166 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00166 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0331 | 0.0367 | – | 561152 | – |
| 2 | – | – | 0.0326 | 0.0370 | – | 73728 | – |
| 3 | – | – | 54.8020 | – | backward_elimination 0.0363, best_party 0.0231, cost_aware 0.0349, diversity_selection 0.0219, dynamic_selection 0.0773, equal_weights 0.0849, exhaustive_selection 0.0447, forward_selection 0.0334, learned_weights 0.0901, stacking 0.0962, threshold 0.0623, top_k 0.0316 | 5505024 | – |
| 4 | – | – | 0.8745 | – | backward_elimination 0.0473, best_party 0.0346, cost_aware 0.0347, diversity_selection 0.0349, dynamic_selection 0.1063, equal_weights 0.0976, exhaustive_selection 0.0319, forward_selection 0.0438, learned_weights 0.0893, stacking 0.0786, threshold 0.0812, top_k 0.0271 | 6275072 | – |
| 5 | – | – | 21.7295 | 0.0539 | – | – | – |
| 6 | – | – | 0.2943 | 0.0475 | – | – | – |
| 7 | – | – | 0.0158 | 0.0336 | – | 24576 | – |
| 8 | – | – | 20.9477 | 0.0627 | – | – | – |
| 9 | – | – | 36.3641 | – | backward_elimination 0.0248, best_party 0.0210, cost_aware 0.0259, diversity_selection 0.0347, dynamic_selection 0.0833, equal_weights 0.0686, exhaustive_selection 0.0327, forward_selection 0.0392, learned_weights 0.1059, stacking 0.0729, threshold 0.0259, top_k 0.0233 | 5570560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
