# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39390 | 0.57781 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39390 | 0.57781 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39390 | 0.57781 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37366 | 0.58146 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33585 | 0.57105 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37366 | 0.58146 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39390 | 0.57781 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39390 | 0.57781 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38191 | 0.58329 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38997 | 0.58176 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37366 | 0.58146 |
| 1 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39390 | 0.57781 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34429 | 0.54415 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24155 | 0.54184 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33863 | 0.57154 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37049 | 0.57957 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37509 | 0.57917 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37989 | 0.57614 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31704 | 0.55288 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33824 | 0.55091 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.34266 | 0.54963 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35735 | 0.54481 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00712 | -0.00291 |
| 1 | best_party | 9 | paired | +0.00712 | -0.00291 |
| 1 | cost_aware | 9 | paired | +0.00712 | -0.00291 |
| 1 | diversity_selection | 9 | paired | -0.01311 | +0.00074 |
| 1 | dynamic_selection | 9 | paired | -0.05092 | -0.00967 |
| 1 | equal_weights | 9 | paired | -0.01311 | +0.00074 |
| 1 | exhaustive_selection | 9 | paired | +0.00712 | -0.00291 |
| 1 | forward_selection | 9 | paired | +0.00712 | -0.00291 |
| 1 | learned_weights | 9 | paired | -0.00486 | +0.00257 |
| 1 | stacking | 9 | paired | +0.00319 | +0.00104 |
| 1 | threshold | 9 | paired | -0.01311 | +0.00074 |
| 1 | top_k | 9 | paired | +0.00712 | -0.00291 |
| 3 | – | 4 | paired | +0.00000 | +0.00000 |
| 5 | – | 2 | paired | +0.12287 | +0.00227 |
| 6 | – | 9 | paired | -0.04248 | -0.03657 |
| 7 | backward_elimination | 4 | paired | +0.14629 | +0.03670 |
| 7 | best_party | 4 | paired | +0.14629 | +0.03670 |
| 7 | cost_aware | 4 | paired | +0.14629 | +0.03670 |
| 7 | diversity_selection | 4 | paired | +0.14629 | +0.03670 |
| 7 | dynamic_selection | 4 | paired | +0.00794 | +0.00240 |
| 7 | equal_weights | 4 | paired | +0.10502 | +0.03210 |
| 7 | exhaustive_selection | 4 | paired | +0.14629 | +0.03670 |
| 7 | forward_selection | 4 | paired | +0.14629 | +0.03670 |
| 7 | learned_weights | 4 | paired | +0.13688 | +0.04013 |
| 7 | stacking | 4 | paired | +0.14148 | +0.03973 |
| 7 | threshold | 4 | paired | +0.14629 | +0.03670 |
| 7 | top_k | 4 | paired | +0.14629 | +0.03670 |
| 8 | backward_elimination | 2 | paired | +0.12287 | +0.00227 |
| 8 | best_party | 2 | paired | +0.12287 | +0.00227 |
| 8 | cost_aware | 2 | paired | +0.12287 | +0.00227 |
| 8 | diversity_selection | 2 | paired | +0.12287 | +0.00227 |
| 8 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 2 | paired | +0.08256 | +0.01035 |
| 8 | exhaustive_selection | 2 | paired | +0.12287 | +0.00227 |
| 8 | forward_selection | 2 | paired | +0.12287 | +0.00227 |
| 8 | learned_weights | 2 | paired | +0.10376 | +0.00837 |
| 8 | stacking | 2 | paired | +0.10818 | +0.00709 |
| 8 | threshold | 2 | paired | +0.12287 | +0.00227 |
| 8 | top_k | 2 | paired | +0.12287 | +0.00227 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09209 | +0.01202 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01433 | -0.00243 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09209 | +0.01202 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09209 | +0.01202 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09209 | +0.01202 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09209 | +0.01202 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05816 | +0.01440 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07859 | +0.01702 |
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08429 | +0.01595 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09209 | +0.01202 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02680 | -0.01144 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08535 | +0.01324 |
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08535 | +0.01324 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 326.9117 | – | backward_elimination 0.4743, best_party 0.3843, cost_aware 0.4045, diversity_selection 1.0598, dynamic_selection 0.8616, equal_weights 1.1052, exhaustive_selection 0.4911, forward_selection 0.4296, learned_weights 1.0684, stacking 0.9457, threshold 0.9600, top_k 0.4680 | 97484800 | – |
| 2 | – | – | 6.5974 | 0.7007 | – | – | – |
| 3 | – | – | 0.0552 | 0.5894 | – | 16257024 | – |
| 4 | – | – | 5.5513 | 0.4423 | – | – | – |
| 5 | – | – | 0.0547 | 0.4891 | – | 15740928 | – |
| 6 | – | – | 0.0482 | 0.5165 | – | 15101952 | – |
| 7 | – | – | 145.2682 | – | backward_elimination 0.4603, best_party 0.4095, cost_aware 0.5894, diversity_selection 0.3926, dynamic_selection 0.7184, equal_weights 0.7576, exhaustive_selection 0.3672, forward_selection 0.3755, learned_weights 0.8766, stacking 0.8583, threshold 0.4479, top_k 0.3833 | 101425152 | – |
| 8 | – | – | 162.5236 | – | backward_elimination 0.4304, best_party 0.6155, cost_aware 0.3517, diversity_selection 0.4226, dynamic_selection 0.8329, equal_weights 0.8831, exhaustive_selection 0.4718, forward_selection 0.4701, learned_weights 0.8224, stacking 0.9466, threshold 0.5099, top_k 0.4716 | 98299904 | – |
| 9 | – | – | 259.0021 | 0.5717 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
