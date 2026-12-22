# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24275 | 0.54578 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24656 | 0.54691 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.25829 | 0.54968 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38297 | 0.58768 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24656 | 0.54691 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24213 | 0.54267 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24401 | 0.54331 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29588 | 0.56073 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38505 | 0.58656 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 4 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24256 | 0.54426 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29257 | 0.55782 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23990 | 0.54421 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24287 | 0.54535 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29075 | 0.56047 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.38555 | 0.58895 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 6 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.31188 | 0.56303 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.30827 | 0.56234 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.01987 | -0.01214 |
| 2 | best_party | 7 | paired | -0.01987 | -0.01214 |
| 2 | cost_aware | 7 | paired | -0.01987 | -0.01214 |
| 2 | diversity_selection | 7 | paired | -0.01987 | -0.01214 |
| 2 | dynamic_selection | 7 | paired | -0.06969 | -0.02418 |
| 2 | equal_weights | 7 | paired | -0.06588 | -0.02305 |
| 2 | exhaustive_selection | 7 | paired | -0.01987 | -0.01214 |
| 2 | forward_selection | 7 | paired | -0.01987 | -0.01214 |
| 2 | learned_weights | 7 | paired | -0.05415 | -0.02029 |
| 2 | stacking | 7 | paired | +0.07053 | +0.01772 |
| 2 | threshold | 7 | paired | -0.06588 | -0.02305 |
| 2 | top_k | 7 | paired | -0.01987 | -0.01214 |
| 3 | backward_elimination | 9 | paired | +0.00187 | -0.00220 |
| 3 | best_party | 9 | paired | +0.00187 | -0.00220 |
| 3 | cost_aware | 9 | paired | +0.00187 | -0.00220 |
| 3 | diversity_selection | 9 | paired | +0.00187 | -0.00220 |
| 3 | dynamic_selection | 9 | paired | -0.06427 | -0.02187 |
| 3 | equal_weights | 9 | paired | -0.06239 | -0.02124 |
| 3 | exhaustive_selection | 9 | paired | +0.00187 | -0.00220 |
| 3 | forward_selection | 9 | paired | +0.00187 | -0.00220 |
| 3 | learned_weights | 9 | paired | -0.01053 | -0.00382 |
| 3 | stacking | 9 | paired | +0.07865 | +0.02202 |
| 3 | threshold | 9 | paired | +0.00187 | -0.00220 |
| 3 | top_k | 9 | paired | +0.00187 | -0.00220 |
| 4 | – | 1 | paired | -0.05375 | -0.01759 |
| 5 | – | 7 | paired | -0.01987 | -0.01214 |
| 6 | backward_elimination | 1 | paired | +0.01557 | +0.00118 |
| 6 | best_party | 1 | paired | +0.01557 | +0.00118 |
| 6 | cost_aware | 1 | paired | +0.01557 | +0.00118 |
| 6 | diversity_selection | 1 | paired | +0.01557 | +0.00118 |
| 6 | dynamic_selection | 1 | paired | -0.05641 | -0.01764 |
| 6 | equal_weights | 1 | paired | -0.05344 | -0.01650 |
| 6 | exhaustive_selection | 1 | paired | +0.01557 | +0.00118 |
| 6 | forward_selection | 1 | paired | +0.01557 | +0.00118 |
| 6 | learned_weights | 1 | paired | -0.00555 | -0.00138 |
| 6 | stacking | 1 | paired | +0.08925 | +0.02709 |
| 6 | threshold | 1 | paired | +0.01557 | +0.00118 |
| 6 | top_k | 1 | paired | +0.01557 | +0.00118 |
| 8 | – | 9 | paired | +0.00187 | -0.00220 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00081 | -0.00439 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00081 | -0.00439 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06057 | -0.02026 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.07947 | +0.02228 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06345 | -0.02123 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00081 | -0.00439 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00081 | -0.00439 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02341 | -0.00849 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00081 | -0.00439 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00081 | -0.00439 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02392 | -0.01064 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01615 | -0.00802 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00081 | -0.00439 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.1764 | 0.4240 | – | – | – |
| 2 | – | – | 11.8051 | – | backward_elimination 0.2928, best_party 0.2714, cost_aware 0.2707, diversity_selection 0.2761, dynamic_selection 0.8783, equal_weights 0.8676, exhaustive_selection 0.2853, forward_selection 0.2816, learned_weights 0.9131, stacking 0.8912, threshold 0.8867, top_k 0.2991 | – | – |
| 3 | – | – | 12.4139 | – | backward_elimination 0.4129, best_party 0.5402, cost_aware 0.3718, diversity_selection 0.3471, dynamic_selection 0.8485, equal_weights 0.9599, exhaustive_selection 0.3532, forward_selection 0.3627, learned_weights 0.9163, stacking 0.8237, threshold 0.3146, top_k 0.3017 | – | – |
| 4 | – | – | 0.0444 | 0.3154 | – | – | – |
| 5 | – | – | 0.0413 | 0.2949 | – | – | – |
| 6 | – | – | 11.2282 | – | backward_elimination 0.2862, best_party 0.2741, cost_aware 0.2644, diversity_selection 0.2894, dynamic_selection 0.7746, equal_weights 0.7569, exhaustive_selection 0.2852, forward_selection 0.2610, learned_weights 0.7340, stacking 0.7581, threshold 0.2723, top_k 0.2677 | – | – |
| 7 | – | – | 8.3294 | 0.4836 | – | – | – |
| 8 | – | – | 0.0498 | 0.3369 | – | – | – |
| 9 | – | – | 7.6066 | 0.4067 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
