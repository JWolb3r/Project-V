# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.11975 | 0.23773 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17084 | 0.39152 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18649 | 0.49472 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18649 | 0.49472 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18649 | 0.49472 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19436 | 0.49887 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18301 | 0.47859 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.15927 | 0.38678 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19436 | 0.49887 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19436 | 0.49887 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18691 | 0.49541 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27788 | 0.65865 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18649 | 0.49472 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19436 | 0.49887 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19026 | 0.50292 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18903 | 0.49190 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18903 | 0.49190 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19026 | 0.50292 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18717 | 0.51909 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17117 | 0.44501 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19026 | 0.50292 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19026 | 0.50292 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18895 | 0.49228 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28219 | 0.65079 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18903 | 0.49190 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18903 | 0.49190 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.13316 | 0.29033 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19248 | 0.49792 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17084 | 0.39152 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19248 | 0.49792 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19248 | 0.49792 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19446 | 0.51525 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16881 | 0.42373 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19248 | 0.49792 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.19248 | 0.49792 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17107 | 0.42663 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30059 | 0.67069 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18154 | 0.40454 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18154 | 0.40454 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.09154 | -0.29118 |
| 3 | – | 2 | paired | -0.04252 | -0.13421 |
| 4 | backward_elimination | 7 | paired | -0.02540 | -0.03052 |
| 4 | best_party | 7 | paired | -0.02540 | -0.03052 |
| 4 | cost_aware | 7 | paired | -0.02540 | -0.03052 |
| 4 | diversity_selection | 7 | paired | -0.01754 | -0.02637 |
| 4 | dynamic_selection | 7 | paired | -0.02889 | -0.04665 |
| 4 | equal_weights | 7 | paired | -0.05263 | -0.13845 |
| 4 | exhaustive_selection | 7 | paired | -0.01754 | -0.02637 |
| 4 | forward_selection | 7 | paired | -0.01754 | -0.02637 |
| 4 | learned_weights | 7 | paired | -0.02499 | -0.02983 |
| 4 | stacking | 7 | paired | +0.06598 | +0.13342 |
| 4 | threshold | 7 | paired | -0.02540 | -0.03052 |
| 4 | top_k | 7 | paired | -0.01754 | -0.02637 |
| 5 | backward_elimination | 9 | paired | -0.02102 | -0.02599 |
| 5 | best_party | 9 | paired | -0.02226 | -0.03701 |
| 5 | cost_aware | 9 | paired | -0.02226 | -0.03701 |
| 5 | diversity_selection | 9 | paired | -0.02102 | -0.02599 |
| 5 | dynamic_selection | 9 | paired | -0.02412 | -0.00983 |
| 5 | equal_weights | 9 | paired | -0.04012 | -0.08390 |
| 5 | exhaustive_selection | 9 | paired | -0.02102 | -0.02599 |
| 5 | forward_selection | 9 | paired | -0.02102 | -0.02599 |
| 5 | learned_weights | 9 | paired | -0.02234 | -0.03664 |
| 5 | stacking | 9 | paired | +0.07091 | +0.12188 |
| 5 | threshold | 9 | paired | -0.02226 | -0.03701 |
| 5 | top_k | 9 | paired | -0.02226 | -0.03701 |
| 6 | – | 7 | paired | -0.07874 | -0.23490 |
| 8 | backward_elimination | 2 | paired | -0.02088 | -0.02781 |
| 8 | best_party | 2 | paired | -0.04252 | -0.13421 |
| 8 | cost_aware | 2 | paired | -0.02088 | -0.02781 |
| 8 | diversity_selection | 2 | paired | -0.02088 | -0.02781 |
| 8 | dynamic_selection | 2 | paired | -0.01890 | -0.01048 |
| 8 | equal_weights | 2 | paired | -0.04455 | -0.10200 |
| 8 | exhaustive_selection | 2 | paired | -0.02088 | -0.02781 |
| 8 | forward_selection | 2 | paired | -0.02088 | -0.02781 |
| 8 | learned_weights | 2 | paired | -0.04228 | -0.09910 |
| 8 | stacking | 2 | paired | +0.08723 | +0.14496 |
| 8 | threshold | 2 | paired | -0.03182 | -0.12119 |
| 8 | top_k | 2 | paired | -0.03182 | -0.12119 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02397 | -0.02232 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02649 | -0.06291 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03006 | -0.06725 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01981 | -0.02672 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02244 | -0.02811 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02285 | -0.03178 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02387 | -0.06152 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01981 | -0.02672 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07471 | +0.13342 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04577 | -0.10812 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01981 | -0.02672 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07093 | -0.22010 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02987 | -0.05519 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0895 | 2.9977 | – | 2805760 | – |
| 2 | – | – | 1.0984 | 9.7583 | – | – | – |
| 3 | – | – | 0.1327 | 2.7174 | – | 4038656 | – |
| 4 | – | – | 2.9296 | – | backward_elimination 3.2924, best_party 2.8684, cost_aware 2.3192, diversity_selection 5.6192, dynamic_selection 16.2555, equal_weights 13.5552, exhaustive_selection 6.8365, forward_selection 5.5756, learned_weights 14.3123, stacking 14.6038, threshold 2.5429, top_k 5.8020 | 25260032 | – |
| 5 | – | – | 2.5493 | – | backward_elimination 6.6092, best_party 2.9621, cost_aware 3.5634, diversity_selection 5.8746, dynamic_selection 12.1603, equal_weights 13.3036, exhaustive_selection 5.7469, forward_selection 6.7486, learned_weights 13.2980, stacking 13.5301, threshold 3.0677, top_k 2.8769 | 24817664 | – |
| 6 | – | – | 0.1287 | 3.6137 | – | 3727360 | – |
| 7 | – | – | 1.4136 | 7.1864 | – | – | – |
| 8 | – | – | 2.0206 | – | backward_elimination 5.2346, best_party 2.8404, cost_aware 6.9037, diversity_selection 4.5322, dynamic_selection 13.4229, equal_weights 13.1967, exhaustive_selection 4.4920, forward_selection 5.4119, learned_weights 12.9179, stacking 12.7389, threshold 4.6826, top_k 4.1739 | 24801280 | – |
| 9 | – | – | 1.4980 | 9.9186 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
