# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23468 | 0.54326 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23448 | 0.54254 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23458 | 0.54259 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28696 | 0.54653 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29673 | 0.54771 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33276 | 0.53436 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35637 | 0.56865 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35637 | 0.56865 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35637 | 0.56865 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35637 | 0.56865 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24910 | 0.54521 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26845 | 0.55153 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35637 | 0.56865 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35637 | 0.56865 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33856 | 0.57345 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39139 | 0.58529 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33883 | 0.57360 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35637 | 0.56865 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.24570 | 0.54716 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34229 | 0.56700 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35291 | 0.56833 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35657 | 0.56508 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31556 | 0.52721 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.15210 | -0.03746 |
| 4 | backward_elimination | 2 | paired | +0.09828 | -0.00818 |
| 4 | best_party | 2 | paired | +0.09828 | -0.00818 |
| 4 | cost_aware | 2 | paired | +0.09828 | -0.00818 |
| 4 | diversity_selection | 2 | paired | +0.09828 | -0.00818 |
| 4 | dynamic_selection | 2 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 2 | paired | +0.00010 | +0.00005 |
| 4 | exhaustive_selection | 2 | paired | +0.09828 | -0.00818 |
| 4 | forward_selection | 2 | paired | +0.09828 | -0.00818 |
| 4 | learned_weights | 2 | paired | +0.05248 | +0.00399 |
| 4 | stacking | 2 | paired | +0.06225 | +0.00517 |
| 4 | threshold | 2 | paired | +0.09828 | -0.00818 |
| 4 | top_k | 2 | paired | +0.09828 | -0.00818 |
| 5 | – | 2 | paired | +0.09828 | -0.00818 |
| 6 | backward_elimination | 3 | paired | +0.12276 | +0.02921 |
| 6 | best_party | 3 | paired | +0.12276 | +0.02921 |
| 6 | cost_aware | 3 | paired | +0.12276 | +0.02921 |
| 6 | diversity_selection | 3 | paired | +0.12276 | +0.02921 |
| 6 | dynamic_selection | 3 | paired | +0.01549 | +0.00577 |
| 6 | equal_weights | 3 | paired | +0.03484 | +0.01209 |
| 6 | exhaustive_selection | 3 | paired | +0.12276 | +0.02921 |
| 6 | forward_selection | 3 | paired | +0.12276 | +0.02921 |
| 6 | learned_weights | 3 | paired | +0.10495 | +0.03401 |
| 6 | stacking | 3 | paired | +0.15778 | +0.04585 |
| 6 | threshold | 3 | paired | +0.10522 | +0.03416 |
| 6 | top_k | 3 | paired | +0.12276 | +0.02921 |
| 7 | backward_elimination | 8 | paired | -0.03020 | -0.01565 |
| 7 | best_party | 8 | paired | -0.03020 | -0.01565 |
| 7 | cost_aware | 8 | paired | -0.03020 | -0.01565 |
| 7 | diversity_selection | 8 | paired | -0.03020 | -0.01565 |
| 7 | dynamic_selection | 8 | paired | -0.15210 | -0.03746 |
| 7 | equal_weights | 8 | paired | -0.14108 | -0.03356 |
| 7 | exhaustive_selection | 8 | paired | -0.03020 | -0.01565 |
| 7 | forward_selection | 8 | paired | -0.03020 | -0.01565 |
| 7 | learned_weights | 8 | paired | -0.04448 | -0.01372 |
| 7 | stacking | 8 | paired | -0.03386 | -0.01239 |
| 7 | threshold | 8 | paired | -0.03020 | -0.01565 |
| 7 | top_k | 8 | paired | -0.03020 | -0.01565 |
| 9 | – | 3 | paired | +0.08196 | -0.01223 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06361 | +0.00180 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00938 | -0.01929 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06361 | +0.00180 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03538 | -0.00714 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06361 | +0.00180 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.03765 | +0.00809 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04553 | -0.01056 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06361 | +0.00180 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06206 | +0.01288 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06361 | +0.00180 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06361 | +0.00180 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05777 | +0.00344 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.06361 | +0.00180 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0290 | 0.1574 | – | 13062144 | – |
| 2 | – | – | 6.8255 | 0.5542 | – | – | – |
| 3 | – | – | 6.5323 | 0.6265 | – | – | – |
| 4 | – | – | 213.8398 | – | backward_elimination 0.1266, best_party 0.1726, cost_aware 0.1451, diversity_selection 0.1216, dynamic_selection 0.6638, equal_weights 0.6847, exhaustive_selection 0.1587, forward_selection 0.1573, learned_weights 0.6738, stacking 0.7343, threshold 0.1727, top_k 0.1579 | 95219712 | – |
| 5 | – | – | 0.0300 | 0.2291 | – | 15134720 | – |
| 6 | – | – | 433.5254 | – | backward_elimination 0.1001, best_party 0.0869, cost_aware 0.0939, diversity_selection 0.0669, dynamic_selection 0.6265, equal_weights 0.6613, exhaustive_selection 0.0711, forward_selection 0.0726, learned_weights 0.5291, stacking 0.6304, threshold 0.2060, top_k 0.0902 | 100028416 | – |
| 7 | – | – | 200.1090 | – | backward_elimination 0.0624, best_party 0.0630, cost_aware 0.0855, diversity_selection 0.0535, dynamic_selection 0.5770, equal_weights 0.6579, exhaustive_selection 0.1098, forward_selection 0.0636, learned_weights 0.5612, stacking 0.6549, threshold 0.0711, top_k 0.1378 | 90849280 | – |
| 8 | – | – | 271.0350 | 0.6737 | – | – | – |
| 9 | – | – | 0.0344 | 0.1875 | – | 12709888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
