# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24157 | 0.54515 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32706 | 0.55678 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32880 | 0.55687 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35383 | 0.53396 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35383 | 0.53396 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35383 | 0.53396 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35133 | 0.56004 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28186 | 0.55128 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31461 | 0.55627 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35383 | 0.53396 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35383 | 0.53396 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34627 | 0.56180 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35379 | 0.56249 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35133 | 0.56004 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35383 | 0.53396 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35383 | 0.53396 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.27264 | 0.55466 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30897 | 0.56463 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35967 | 0.57401 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37209 | 0.57574 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37293 | 0.56473 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32890 | 0.55692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.09442 | +0.01438 |
| 2 | best_party | 1 | paired | +0.09442 | +0.01438 |
| 2 | cost_aware | 1 | paired | +0.09442 | +0.01438 |
| 2 | diversity_selection | 1 | paired | +0.09442 | +0.01438 |
| 2 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 1 | paired | +0.00709 | +0.00261 |
| 2 | exhaustive_selection | 1 | paired | +0.09442 | +0.01438 |
| 2 | forward_selection | 1 | paired | +0.09442 | +0.01438 |
| 2 | learned_weights | 1 | paired | +0.09258 | +0.01424 |
| 2 | stacking | 1 | paired | +0.09432 | +0.01434 |
| 2 | threshold | 1 | paired | +0.09442 | +0.01438 |
| 2 | top_k | 1 | paired | +0.09442 | +0.01438 |
| 3 | backward_elimination | 4 | paired | +0.12022 | -0.00548 |
| 3 | best_party | 4 | paired | +0.12022 | -0.00548 |
| 3 | cost_aware | 4 | paired | +0.12022 | -0.00548 |
| 3 | diversity_selection | 4 | paired | +0.11772 | +0.02060 |
| 3 | dynamic_selection | 4 | paired | +0.04825 | +0.01184 |
| 3 | equal_weights | 4 | paired | +0.08100 | +0.01683 |
| 3 | exhaustive_selection | 4 | paired | +0.12022 | -0.00548 |
| 3 | forward_selection | 4 | paired | +0.12022 | -0.00548 |
| 3 | learned_weights | 4 | paired | +0.11266 | +0.02236 |
| 3 | stacking | 4 | paired | +0.12018 | +0.02305 |
| 3 | threshold | 4 | paired | +0.11772 | +0.02060 |
| 3 | top_k | 4 | paired | +0.12022 | -0.00548 |
| 5 | – | 7 | paired | -0.15210 | -0.03746 |
| 6 | – | 4 | paired | +0.12022 | -0.00548 |
| 8 | backward_elimination | 7 | paired | -0.01384 | -0.01599 |
| 8 | best_party | 7 | paired | -0.01384 | -0.01599 |
| 8 | cost_aware | 7 | paired | -0.01384 | -0.01599 |
| 8 | diversity_selection | 7 | paired | -0.01384 | -0.01599 |
| 8 | dynamic_selection | 7 | paired | -0.11414 | -0.02606 |
| 8 | equal_weights | 7 | paired | -0.07781 | -0.01609 |
| 8 | exhaustive_selection | 7 | paired | -0.01384 | -0.01599 |
| 8 | forward_selection | 7 | paired | -0.01384 | -0.01599 |
| 8 | learned_weights | 7 | paired | -0.02710 | -0.00671 |
| 8 | stacking | 7 | paired | -0.01469 | -0.00498 |
| 8 | threshold | 7 | paired | -0.01384 | -0.01599 |
| 8 | top_k | 7 | paired | -0.01384 | -0.01599 |
| 9 | – | 1 | paired | +0.09442 | +0.01438 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06693 | -0.00236 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06693 | -0.00236 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06610 | +0.00633 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02085 | -0.00952 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02196 | -0.00474 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06693 | -0.00236 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05938 | +0.00996 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06660 | +0.01080 |
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06693 | -0.00236 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06693 | -0.00236 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06693 | -0.00236 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00343 | +0.00112 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06610 | +0.00633 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.1993 | 0.5627 | – | – | – |
| 2 | – | – | 139.0070 | – | backward_elimination 0.1515, best_party 0.1589, cost_aware 0.1836, diversity_selection 0.1916, dynamic_selection 0.5655, equal_weights 0.5873, exhaustive_selection 0.1978, forward_selection 0.2326, learned_weights 0.5243, stacking 0.6223, threshold 0.2289, top_k 0.2289 | 93376512 | – |
| 3 | – | – | 295.0263 | – | backward_elimination 0.2786, best_party 0.2751, cost_aware 0.3173, diversity_selection 0.4651, dynamic_selection 0.5127, equal_weights 0.4990, exhaustive_selection 0.2684, forward_selection 0.2339, learned_weights 0.5410, stacking 0.5894, threshold 0.3991, top_k 0.2885 | 99942400 | – |
| 4 | – | – | 5.2068 | 0.4605 | – | – | – |
| 5 | – | – | 0.0310 | 0.2075 | – | 14151680 | – |
| 6 | – | – | 0.0525 | 0.4182 | – | 12271616 | – |
| 7 | – | – | 261.5037 | 0.7240 | – | – | – |
| 8 | – | – | 332.4991 | – | backward_elimination 0.2483, best_party 0.2340, cost_aware 0.2800, diversity_selection 0.2621, dynamic_selection 0.5657, equal_weights 0.5206, exhaustive_selection 0.2902, forward_selection 0.2415, learned_weights 0.5398, stacking 0.5332, threshold 0.2542, top_k 0.2445 | 92012544 | – |
| 9 | – | – | 0.0410 | 0.2887 | – | 14299136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
