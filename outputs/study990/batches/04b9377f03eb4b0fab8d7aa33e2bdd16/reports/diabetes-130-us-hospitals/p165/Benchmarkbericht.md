# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26937 | 0.55096 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34108 | 0.56098 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34364 | 0.56147 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38551 | 0.55219 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36516 | 0.55688 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36582 | 0.55417 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35988 | 0.57144 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36582 | 0.55417 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36582 | 0.55417 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35988 | 0.57144 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32668 | 0.56890 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35556 | 0.57570 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35988 | 0.57144 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35988 | 0.57144 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35506 | 0.57624 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.37195 | 0.57501 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35556 | 0.57570 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35988 | 0.57144 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38551 | 0.55219 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38551 | 0.55219 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38551 | 0.55219 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36666 | 0.57323 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32708 | 0.56712 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35627 | 0.57555 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38551 | 0.55219 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38551 | 0.55219 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35482 | 0.57431 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.37452 | 0.57870 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35627 | 0.57555 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38551 | 0.55219 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.02161 | -0.02384 |
| 2 | best_party | 7 | paired | -0.02161 | -0.02384 |
| 2 | cost_aware | 7 | paired | -0.02161 | -0.02384 |
| 2 | diversity_selection | 7 | paired | -0.02161 | -0.02384 |
| 2 | dynamic_selection | 7 | paired | -0.15210 | -0.03746 |
| 2 | equal_weights | 7 | paired | -0.11740 | -0.02976 |
| 2 | exhaustive_selection | 7 | paired | -0.02161 | -0.02384 |
| 2 | forward_selection | 7 | paired | -0.02161 | -0.02384 |
| 2 | learned_weights | 7 | paired | -0.04570 | -0.01974 |
| 2 | stacking | 7 | paired | -0.04314 | -0.01925 |
| 2 | threshold | 7 | paired | -0.02161 | -0.02384 |
| 2 | top_k | 7 | paired | -0.02161 | -0.02384 |
| 3 | – | 1 | paired | +0.15104 | +0.00966 |
| 4 | – | 7 | paired | -0.02161 | -0.02384 |
| 6 | – | 5 | paired | +0.13221 | +0.01473 |
| 8 | backward_elimination | 5 | paired | +0.12627 | +0.03200 |
| 8 | best_party | 5 | paired | +0.13221 | +0.01473 |
| 8 | cost_aware | 5 | paired | +0.13221 | +0.01473 |
| 8 | diversity_selection | 5 | paired | +0.12627 | +0.03200 |
| 8 | dynamic_selection | 5 | paired | +0.09307 | +0.02946 |
| 8 | equal_weights | 5 | paired | +0.12195 | +0.03626 |
| 8 | exhaustive_selection | 5 | paired | +0.12627 | +0.03200 |
| 8 | forward_selection | 5 | paired | +0.12627 | +0.03200 |
| 8 | learned_weights | 5 | paired | +0.12145 | +0.03680 |
| 8 | stacking | 5 | paired | +0.13834 | +0.03557 |
| 8 | threshold | 5 | paired | +0.12195 | +0.03626 |
| 8 | top_k | 5 | paired | +0.12627 | +0.03200 |
| 9 | backward_elimination | 1 | paired | +0.15104 | +0.00966 |
| 9 | best_party | 1 | paired | +0.15104 | +0.00966 |
| 9 | cost_aware | 1 | paired | +0.15104 | +0.00966 |
| 9 | diversity_selection | 1 | paired | +0.13218 | +0.03069 |
| 9 | dynamic_selection | 1 | paired | +0.09260 | +0.02458 |
| 9 | equal_weights | 1 | paired | +0.12179 | +0.03301 |
| 9 | exhaustive_selection | 1 | paired | +0.15104 | +0.00966 |
| 9 | forward_selection | 1 | paired | +0.15104 | +0.00966 |
| 9 | learned_weights | 1 | paired | +0.12034 | +0.03177 |
| 9 | stacking | 1 | paired | +0.14005 | +0.03616 |
| 9 | threshold | 1 | paired | +0.12179 | +0.03301 |
| 9 | top_k | 1 | paired | +0.15104 | +0.00966 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08523 | +0.00594 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04211 | +0.01317 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08721 | +0.00018 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08721 | +0.00018 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07895 | +0.01295 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07404 | +0.01514 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07842 | +0.01750 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06536 | +0.01628 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01119 | +0.00553 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08523 | +0.00594 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08721 | +0.00018 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08523 | +0.00594 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08523 | +0.00594 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.6917 | 0.5824 | – | – | – |
| 2 | – | – | 128.8048 | – | backward_elimination 0.4981, best_party 0.3865, cost_aware 0.4919, diversity_selection 0.4138, dynamic_selection 1.1309, equal_weights 1.1072, exhaustive_selection 0.4260, forward_selection 0.3943, learned_weights 1.1098, stacking 0.9852, threshold 0.3961, top_k 0.3950 | 91262976 | – |
| 3 | – | – | 0.0391 | 0.4535 | – | 30814208 | – |
| 4 | – | – | 0.0398 | 0.4859 | – | 29638656 | – |
| 5 | – | – | 5.7133 | 0.6122 | – | – | – |
| 6 | – | – | 0.0372 | 0.4999 | – | 29745152 | – |
| 7 | – | – | 267.0694 | 0.5858 | – | – | – |
| 8 | – | – | 389.0396 | – | backward_elimination 0.7660, best_party 0.3910, cost_aware 0.3809, diversity_selection 0.7820, dynamic_selection 1.0654, equal_weights 1.0561, exhaustive_selection 0.8216, forward_selection 0.7343, learned_weights 1.0763, stacking 1.2723, threshold 1.0376, top_k 0.7182 | 100200448 | – |
| 9 | – | – | 389.9431 | – | backward_elimination 0.3262, best_party 0.4005, cost_aware 0.3642, diversity_selection 0.8109, dynamic_selection 1.0797, equal_weights 1.0913, exhaustive_selection 0.3486, forward_selection 0.3596, learned_weights 0.9873, stacking 1.1338, threshold 1.0641, top_k 0.3923 | 95633408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
