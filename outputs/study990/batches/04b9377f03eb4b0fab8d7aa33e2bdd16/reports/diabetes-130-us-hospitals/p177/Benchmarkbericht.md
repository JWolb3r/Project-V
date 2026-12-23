# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32892 | 0.54238 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32892 | 0.54238 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32892 | 0.54238 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32892 | 0.54238 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25502 | 0.54233 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24815 | 0.54247 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32892 | 0.54238 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32892 | 0.54238 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30032 | 0.55290 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34604 | 0.55573 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31740 | 0.54977 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32892 | 0.54238 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23361 | 0.53944 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32681 | 0.53554 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32681 | 0.53554 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32681 | 0.53554 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32703 | 0.54648 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24021 | 0.54338 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25601 | 0.54510 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32681 | 0.53554 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32681 | 0.53554 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31490 | 0.54924 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32224 | 0.54924 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31358 | 0.55072 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32681 | 0.53554 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24028 | 0.54454 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25262 | 0.54899 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34755 | 0.56991 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35374 | 0.57006 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34304 | 0.56868 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35758 | 0.56675 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00000 | +0.00000 |
| 4 | backward_elimination | 3 | paired | +0.09531 | +0.00294 |
| 4 | best_party | 3 | paired | +0.09531 | +0.00294 |
| 4 | cost_aware | 3 | paired | +0.09531 | +0.00294 |
| 4 | diversity_selection | 3 | paired | +0.09531 | +0.00294 |
| 4 | dynamic_selection | 3 | paired | +0.02141 | +0.00289 |
| 4 | equal_weights | 3 | paired | +0.01454 | +0.00303 |
| 4 | exhaustive_selection | 3 | paired | +0.09531 | +0.00294 |
| 4 | forward_selection | 3 | paired | +0.09531 | +0.00294 |
| 4 | learned_weights | 3 | paired | +0.06671 | +0.01346 |
| 4 | stacking | 3 | paired | +0.11243 | +0.01629 |
| 4 | threshold | 3 | paired | +0.08379 | +0.01032 |
| 4 | top_k | 3 | paired | +0.09531 | +0.00294 |
| 5 | – | 8 | paired | -0.02919 | -0.01397 |
| 6 | – | 3 | paired | +0.00000 | +0.00000 |
| 7 | backward_elimination | 1 | paired | +0.09233 | -0.00700 |
| 7 | best_party | 1 | paired | +0.09233 | -0.00700 |
| 7 | cost_aware | 1 | paired | +0.09233 | -0.00700 |
| 7 | diversity_selection | 1 | paired | +0.09255 | +0.00394 |
| 7 | dynamic_selection | 1 | paired | +0.00573 | +0.00084 |
| 7 | equal_weights | 1 | paired | +0.02153 | +0.00256 |
| 7 | exhaustive_selection | 1 | paired | +0.09233 | -0.00700 |
| 7 | forward_selection | 1 | paired | +0.09233 | -0.00700 |
| 7 | learned_weights | 1 | paired | +0.08042 | +0.00670 |
| 7 | stacking | 1 | paired | +0.08776 | +0.00670 |
| 7 | threshold | 1 | paired | +0.07910 | +0.00818 |
| 7 | top_k | 1 | paired | +0.09233 | -0.00700 |
| 9 | backward_elimination | 8 | paired | -0.02919 | -0.01397 |
| 9 | best_party | 8 | paired | -0.02919 | -0.01397 |
| 9 | cost_aware | 8 | paired | -0.02919 | -0.01397 |
| 9 | diversity_selection | 8 | paired | -0.02919 | -0.01397 |
| 9 | dynamic_selection | 8 | paired | -0.14650 | -0.03618 |
| 9 | equal_weights | 8 | paired | -0.13416 | -0.03174 |
| 9 | exhaustive_selection | 8 | paired | -0.02919 | -0.01397 |
| 9 | forward_selection | 8 | paired | -0.02919 | -0.01397 |
| 9 | learned_weights | 8 | paired | -0.03922 | -0.01081 |
| 9 | stacking | 8 | paired | -0.03304 | -0.01066 |
| 9 | threshold | 8 | paired | -0.04374 | -0.01204 |
| 9 | top_k | 8 | paired | -0.02919 | -0.01397 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03597 | +0.00312 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03972 | +0.00215 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03270 | -0.00871 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05282 | -0.00601 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05282 | -0.00601 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05282 | -0.00601 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03978 | -0.01082 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05572 | +0.00411 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05282 | -0.00601 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05282 | -0.00601 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00973 | -0.00466 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05282 | -0.00601 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05289 | -0.00236 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.2232 | 0.5331 | – | – | – |
| 2 | – | – | 0.0387 | 0.3579 | – | 27607040 | – |
| 3 | – | – | 6.0252 | 0.7109 | – | – | – |
| 4 | – | – | 335.4783 | – | backward_elimination 0.3624, best_party 0.3145, cost_aware 0.3509, diversity_selection 0.3193, dynamic_selection 1.6799, equal_weights 1.6814, exhaustive_selection 0.3418, forward_selection 0.3183, learned_weights 1.5978, stacking 1.5993, threshold 0.6552, top_k 0.3873 | 99819520 | – |
| 5 | – | – | 0.0523 | 0.5103 | – | 26058752 | – |
| 6 | – | – | 0.0456 | 0.5169 | – | 23834624 | – |
| 7 | – | – | 289.3859 | – | backward_elimination 0.3064, best_party 0.3202, cost_aware 0.3029, diversity_selection 0.4898, dynamic_selection 1.4707, equal_weights 1.6325, exhaustive_selection 0.3381, forward_selection 0.3521, learned_weights 1.6952, stacking 1.4502, threshold 0.9959, top_k 0.3378 | 90030080 | – |
| 8 | – | – | 262.4971 | 0.6829 | – | – | – |
| 9 | – | – | 224.4572 | – | backward_elimination 0.3225, best_party 0.4975, cost_aware 0.2605, diversity_selection 0.3760, dynamic_selection 1.6061, equal_weights 1.6135, exhaustive_selection 0.3069, forward_selection 0.3212, learned_weights 1.5948, stacking 1.6935, threshold 0.6075, top_k 0.2851 | 92385280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
