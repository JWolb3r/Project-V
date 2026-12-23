# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35497 | 0.52075 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35497 | 0.52075 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35497 | 0.52075 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35138 | 0.54301 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25533 | 0.54780 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35497 | 0.52075 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35497 | 0.52075 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33031 | 0.55525 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32973 | 0.55639 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35497 | 0.52075 |
| 3 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35497 | 0.52075 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24228 | 0.54461 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23789 | 0.54382 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34887 | 0.56993 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36574 | 0.57229 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36721 | 0.57116 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36227 | 0.52638 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36227 | 0.52638 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36227 | 0.52638 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35755 | 0.54624 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.27399 | 0.54947 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29105 | 0.55686 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36227 | 0.52638 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36227 | 0.52638 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33593 | 0.57203 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37597 | 0.58245 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34999 | 0.56743 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36227 | 0.52638 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33442 | 0.56410 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 9 | paired | -0.03181 | -0.05997 |
| 3 | best_party | 9 | paired | -0.03181 | -0.05997 |
| 3 | cost_aware | 9 | paired | -0.03181 | -0.05997 |
| 3 | diversity_selection | 9 | paired | -0.03539 | -0.03771 |
| 3 | dynamic_selection | 9 | paired | -0.15210 | -0.03746 |
| 3 | equal_weights | 9 | paired | -0.13145 | -0.03292 |
| 3 | exhaustive_selection | 9 | paired | -0.03181 | -0.05997 |
| 3 | forward_selection | 9 | paired | -0.03181 | -0.05997 |
| 3 | learned_weights | 9 | paired | -0.05647 | -0.02547 |
| 3 | stacking | 9 | paired | -0.05704 | -0.02433 |
| 3 | threshold | 9 | paired | -0.03181 | -0.05997 |
| 3 | top_k | 9 | paired | -0.03181 | -0.05997 |
| 4 | backward_elimination | 1 | paired | +0.13273 | +0.02862 |
| 4 | best_party | 1 | paired | +0.13273 | +0.02862 |
| 4 | cost_aware | 1 | paired | +0.13273 | +0.02862 |
| 4 | diversity_selection | 1 | paired | +0.13273 | +0.02862 |
| 4 | dynamic_selection | 1 | paired | +0.00780 | +0.00207 |
| 4 | equal_weights | 1 | paired | +0.00341 | +0.00128 |
| 4 | exhaustive_selection | 1 | paired | +0.13273 | +0.02862 |
| 4 | forward_selection | 1 | paired | +0.13273 | +0.02862 |
| 4 | learned_weights | 1 | paired | +0.11439 | +0.02739 |
| 4 | stacking | 1 | paired | +0.13126 | +0.02976 |
| 4 | threshold | 1 | paired | +0.13273 | +0.02862 |
| 4 | top_k | 1 | paired | +0.13273 | +0.02862 |
| 5 | – | 9 | paired | -0.15210 | -0.03746 |
| 6 | – | 1 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 2 | paired | +0.12866 | -0.01307 |
| 7 | best_party | 2 | paired | +0.12866 | -0.01307 |
| 7 | cost_aware | 2 | paired | +0.12866 | -0.01307 |
| 7 | diversity_selection | 2 | paired | +0.12394 | +0.00680 |
| 7 | dynamic_selection | 2 | paired | +0.04038 | +0.01003 |
| 7 | equal_weights | 2 | paired | +0.05744 | +0.01742 |
| 7 | exhaustive_selection | 2 | paired | +0.12866 | -0.01307 |
| 7 | forward_selection | 2 | paired | +0.12866 | -0.01307 |
| 7 | learned_weights | 2 | paired | +0.10232 | +0.03259 |
| 7 | stacking | 2 | paired | +0.14236 | +0.04301 |
| 7 | threshold | 2 | paired | +0.11639 | +0.02799 |
| 7 | top_k | 2 | paired | +0.12866 | -0.01307 |
| 8 | – | 2 | paired | +0.10081 | +0.02466 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07653 | -0.01480 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07653 | -0.01480 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07653 | -0.01480 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07653 | -0.01480 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03464 | -0.00845 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07219 | +0.01615 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07653 | -0.01480 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07244 | -0.00112 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02353 | -0.00474 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07376 | -0.00076 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07653 | -0.01480 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01709 | -0.00427 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05341 | +0.01150 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4722 | 0.5464 | – | – | – |
| 2 | – | – | 5.3758 | 0.4836 | – | – | – |
| 3 | – | – | 324.6430 | – | backward_elimination 0.3070, best_party 0.2941, cost_aware 0.2811, diversity_selection 0.4374, dynamic_selection 0.6527, equal_weights 0.7071, exhaustive_selection 0.3370, forward_selection 0.3109, learned_weights 0.5421, stacking 0.6159, threshold 0.2651, top_k 0.4152 | 96845824 | – |
| 4 | – | – | 144.1378 | – | backward_elimination 0.0879, best_party 0.0906, cost_aware 0.0820, diversity_selection 0.0879, dynamic_selection 0.6874, equal_weights 0.7282, exhaustive_selection 0.0877, forward_selection 0.0900, learned_weights 0.7593, stacking 0.6856, threshold 0.0610, top_k 0.0661 | 97816576 | – |
| 5 | – | – | 0.0278 | 0.1805 | – | 13807616 | – |
| 6 | – | – | 0.0412 | 0.1585 | – | 12783616 | – |
| 7 | – | – | 491.6411 | – | backward_elimination 0.3380, best_party 0.3287, cost_aware 0.3662, diversity_selection 0.5001, dynamic_selection 0.7149, equal_weights 0.6332, exhaustive_selection 0.3303, forward_selection 0.3076, learned_weights 0.6318, stacking 0.6944, threshold 0.4846, top_k 0.2686 | 99917824 | – |
| 8 | – | – | 0.0375 | 0.2647 | – | 12460032 | – |
| 9 | – | – | 269.4997 | 0.7124 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
