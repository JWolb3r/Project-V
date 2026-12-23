# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92297 | 0.92982 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96266 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97212 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.56503 | +0.32456 |
| 2 | best_party | 1 | paired | +0.56503 | +0.32456 |
| 2 | cost_aware | 1 | paired | +0.56503 | +0.32456 |
| 2 | diversity_selection | 1 | paired | +0.53588 | +0.29825 |
| 2 | dynamic_selection | 1 | paired | +0.54511 | +0.30702 |
| 2 | equal_weights | 1 | paired | +0.53588 | +0.29825 |
| 2 | exhaustive_selection | 1 | paired | +0.56503 | +0.32456 |
| 2 | forward_selection | 1 | paired | +0.56503 | +0.32456 |
| 2 | learned_weights | 1 | paired | +0.56503 | +0.32456 |
| 2 | stacking | 1 | paired | +0.55444 | +0.31579 |
| 2 | threshold | 1 | paired | +0.53588 | +0.29825 |
| 2 | top_k | 1 | paired | +0.56503 | +0.32456 |
| 3 | – | 8 | paired | +0.00026 | +0.00000 |
| 4 | – | 6 | paired | -0.59405 | -0.35088 |
| 5 | – | 1 | paired | +0.56503 | +0.32456 |
| 7 | backward_elimination | 6 | paired | -0.59405 | -0.35088 |
| 7 | best_party | 6 | paired | -0.59405 | -0.35088 |
| 7 | cost_aware | 6 | paired | -0.59405 | -0.35088 |
| 7 | diversity_selection | 6 | paired | -0.59405 | -0.35088 |
| 7 | dynamic_selection | 6 | paired | -0.59405 | -0.35088 |
| 7 | equal_weights | 6 | paired | -0.59405 | -0.35088 |
| 7 | exhaustive_selection | 6 | paired | -0.59405 | -0.35088 |
| 7 | forward_selection | 6 | paired | -0.59405 | -0.35088 |
| 7 | learned_weights | 6 | paired | -0.59405 | -0.35088 |
| 7 | stacking | 6 | paired | -0.59405 | -0.35088 |
| 7 | threshold | 6 | paired | -0.59405 | -0.35088 |
| 7 | top_k | 6 | paired | -0.59405 | -0.35088 |
| 9 | backward_elimination | 8 | paired | +0.00026 | +0.00000 |
| 9 | best_party | 8 | paired | +0.00026 | +0.00000 |
| 9 | cost_aware | 8 | paired | +0.00026 | +0.00000 |
| 9 | diversity_selection | 8 | paired | +0.00026 | +0.00000 |
| 9 | dynamic_selection | 8 | paired | -0.00028 | +0.00000 |
| 9 | equal_weights | 8 | paired | -0.00028 | +0.00000 |
| 9 | exhaustive_selection | 8 | paired | +0.00026 | +0.00000 |
| 9 | forward_selection | 8 | paired | +0.00026 | +0.00000 |
| 9 | learned_weights | 8 | paired | +0.00026 | +0.00000 |
| 9 | stacking | 8 | paired | -0.00920 | -0.00877 |
| 9 | threshold | 8 | paired | -0.00028 | +0.00000 |
| 9 | top_k | 8 | paired | +0.00026 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01949 | -0.01754 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01627 | -0.01462 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01641 | -0.01462 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01949 | -0.01754 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00959 | -0.00877 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01931 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0055 | 0.0020 | – | – | – |
| 2 | – | – | 0.1103 | – | backward_elimination 0.0034, best_party 0.0030, cost_aware 0.0036, diversity_selection 0.0050, dynamic_selection 0.0109, equal_weights 0.0107, exhaustive_selection 0.0041, forward_selection 0.0117, learned_weights 0.0190, stacking 0.0096, threshold 0.0130, top_k 0.0042 | 24576 | – |
| 3 | – | – | 0.0130 | 0.0047 | – | 16384 | – |
| 4 | – | – | 0.0113 | 0.0042 | – | 28672 | – |
| 5 | – | – | 0.0134 | 0.0047 | – | 16384 | – |
| 6 | – | – | 0.0211 | 0.0022 | – | – | – |
| 7 | – | – | 0.0485 | – | backward_elimination 0.0051, best_party 0.0046, cost_aware 0.0046, diversity_selection 0.0115, dynamic_selection 0.0068, equal_weights 0.0077, exhaustive_selection 0.0040, forward_selection 0.0162, learned_weights 0.0196, stacking 0.0188, threshold 0.0062, top_k 0.0031 | 253952 | – |
| 8 | – | – | 0.0241 | 0.0032 | – | – | – |
| 9 | – | – | 0.1736 | – | backward_elimination 0.0094, best_party 0.0127, cost_aware 0.0059, diversity_selection 0.0050, dynamic_selection 0.0061, equal_weights 0.0081, exhaustive_selection 0.0070, forward_selection 0.0029, learned_weights 0.0253, stacking 0.0075, threshold 0.0123, top_k 0.0084 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
