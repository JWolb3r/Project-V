# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39181 | 0.56137 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39181 | 0.56137 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39181 | 0.56137 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37694 | 0.58363 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33999 | 0.57495 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37694 | 0.58363 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39181 | 0.56137 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39181 | 0.56137 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37362 | 0.58398 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38707 | 0.58452 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37694 | 0.58363 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39181 | 0.56137 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36692 | 0.57263 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31328 | 0.56577 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36033 | 0.57790 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36781 | 0.57727 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37050 | 0.57751 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24054 | 0.54421 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32044 | 0.55466 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32977 | 0.55293 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33594 | 0.55348 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35542 | 0.54747 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.00503 | -0.01935 |
| 2 | best_party | 7 | paired | +0.00503 | -0.01935 |
| 2 | cost_aware | 7 | paired | +0.00503 | -0.01935 |
| 2 | diversity_selection | 7 | paired | -0.00984 | +0.00291 |
| 2 | dynamic_selection | 7 | paired | -0.04679 | -0.00577 |
| 2 | equal_weights | 7 | paired | -0.00984 | +0.00291 |
| 2 | exhaustive_selection | 7 | paired | +0.00503 | -0.01935 |
| 2 | forward_selection | 7 | paired | +0.00503 | -0.01935 |
| 2 | learned_weights | 7 | paired | -0.01316 | +0.00326 |
| 2 | stacking | 7 | paired | +0.00030 | +0.00380 |
| 2 | threshold | 7 | paired | -0.00984 | +0.00291 |
| 2 | top_k | 7 | paired | +0.00503 | -0.01935 |
| 4 | – | 7 | paired | -0.01985 | -0.00809 |
| 5 | backward_elimination | 3 | paired | +0.13689 | +0.03807 |
| 5 | best_party | 3 | paired | +0.13689 | +0.03807 |
| 5 | cost_aware | 3 | paired | +0.13689 | +0.03807 |
| 5 | diversity_selection | 3 | paired | +0.13689 | +0.03807 |
| 5 | dynamic_selection | 3 | paired | +0.00000 | +0.00000 |
| 5 | equal_weights | 3 | paired | +0.07967 | +0.02633 |
| 5 | exhaustive_selection | 3 | paired | +0.13689 | +0.03807 |
| 5 | forward_selection | 3 | paired | +0.13689 | +0.03807 |
| 5 | learned_weights | 3 | paired | +0.12672 | +0.03846 |
| 5 | stacking | 3 | paired | +0.13420 | +0.03783 |
| 5 | threshold | 3 | paired | +0.13689 | +0.03807 |
| 5 | top_k | 3 | paired | +0.13689 | +0.03807 |
| 6 | – | 3 | paired | +0.00000 | +0.00000 |
| 8 | backward_elimination | 1 | paired | +0.12094 | +0.00493 |
| 8 | best_party | 1 | paired | +0.12094 | +0.00493 |
| 8 | cost_aware | 1 | paired | +0.12094 | +0.00493 |
| 8 | diversity_selection | 1 | paired | +0.12094 | +0.00493 |
| 8 | dynamic_selection | 1 | paired | +0.00606 | +0.00167 |
| 8 | equal_weights | 1 | paired | +0.08596 | +0.01212 |
| 8 | exhaustive_selection | 1 | paired | +0.12094 | +0.00493 |
| 8 | forward_selection | 1 | paired | +0.12094 | +0.00493 |
| 8 | learned_weights | 1 | paired | +0.09529 | +0.01039 |
| 8 | stacking | 1 | paired | +0.10146 | +0.01094 |
| 8 | threshold | 1 | paired | +0.12094 | +0.00493 |
| 8 | top_k | 1 | paired | +0.12094 | +0.00493 |
| 9 | – | 1 | paired | +0.12094 | +0.00493 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08762 | +0.00788 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07865 | +0.01752 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05193 | +0.01379 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01358 | -0.00137 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08762 | +0.00788 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03370 | -0.00106 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08762 | +0.00788 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08762 | +0.00788 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08267 | +0.01530 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06962 | +0.01737 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08762 | +0.00788 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08267 | +0.01530 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08762 | +0.00788 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8293 | 0.5081 | – | – | – |
| 2 | – | – | 327.4409 | – | backward_elimination 0.4754, best_party 0.4122, cost_aware 0.4560, diversity_selection 0.7696, dynamic_selection 1.0342, equal_weights 0.8749, exhaustive_selection 0.6670, forward_selection 0.5943, learned_weights 0.8241, stacking 0.8498, threshold 0.7981, top_k 0.4516 | 94732288 | – |
| 3 | – | – | 6.9725 | 0.7158 | – | – | – |
| 4 | – | – | 0.0398 | 0.5047 | – | 29687808 | – |
| 5 | – | – | 157.5304 | – | backward_elimination 0.3532, best_party 0.4450, cost_aware 0.3864, diversity_selection 0.4936, dynamic_selection 0.8855, equal_weights 1.2580, exhaustive_selection 0.6385, forward_selection 0.6097, learned_weights 1.0067, stacking 0.8237, threshold 0.3715, top_k 0.4204 | 99983360 | – |
| 6 | – | – | 0.0423 | 0.5512 | – | 26353664 | – |
| 7 | – | – | 256.7043 | 0.8063 | – | – | – |
| 8 | – | – | 162.9979 | – | backward_elimination 0.4904, best_party 0.4029, cost_aware 0.5004, diversity_selection 0.5130, dynamic_selection 0.8446, equal_weights 0.9125, exhaustive_selection 0.4905, forward_selection 0.4947, learned_weights 0.8722, stacking 0.9507, threshold 0.5124, top_k 0.3500 | 95879168 | – |
| 9 | – | – | 0.0465 | 0.5515 | – | 29863936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
