# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.16473 | 0.18123 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.17754 | 0.18326 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21375 | 0.22264 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21351 | 0.21307 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21351 | 0.21307 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21375 | 0.22264 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.26243 | 0.26435 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21375 | 0.22264 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21375 | 0.22264 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21375 | 0.22264 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21156 | 0.21169 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21351 | 0.21307 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21375 | 0.22264 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20585 | 0.21242 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.19040 | 0.19829 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.19040 | 0.19829 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20585 | 0.21242 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25432 | 0.25563 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20585 | 0.21242 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20585 | 0.21242 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20585 | 0.21242 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.18901 | 0.19745 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23448 | 0.54254 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20585 | 0.21242 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.20585 | 0.21242 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.21012 | 0.21438 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.34471 | 0.36685 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.25295 | 0.25436 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27980 | 0.29326 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.23361 | 0.53944 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.28424 | 0.30363 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.04792 | -0.03687 |
| 3 | – | 9 | paired | -0.02662 | -0.02468 |
| 5 | backward_elimination | 4 | paired | +0.00111 | +0.00454 |
| 5 | best_party | 4 | paired | +0.00086 | -0.00503 |
| 5 | cost_aware | 4 | paired | +0.00086 | -0.00503 |
| 5 | diversity_selection | 4 | paired | +0.00111 | +0.00454 |
| 5 | dynamic_selection | 4 | paired | +0.04978 | +0.04625 |
| 5 | equal_weights | 4 | paired | +0.00111 | +0.00454 |
| 5 | exhaustive_selection | 4 | paired | +0.00111 | +0.00454 |
| 5 | forward_selection | 4 | paired | +0.00111 | +0.00454 |
| 5 | learned_weights | 4 | paired | -0.00109 | -0.00642 |
| 5 | stacking | 4 | paired | +0.02203 | +0.32516 |
| 5 | threshold | 4 | paired | +0.00086 | -0.00503 |
| 5 | top_k | 4 | paired | +0.00111 | +0.00454 |
| 6 | backward_elimination | 9 | paired | +0.00169 | +0.00448 |
| 6 | best_party | 9 | paired | -0.01376 | -0.00966 |
| 6 | cost_aware | 9 | paired | -0.01376 | -0.00966 |
| 6 | diversity_selection | 9 | paired | +0.00169 | +0.00448 |
| 6 | dynamic_selection | 9 | paired | +0.05016 | +0.04769 |
| 6 | equal_weights | 9 | paired | +0.00169 | +0.00448 |
| 6 | exhaustive_selection | 9 | paired | +0.00169 | +0.00448 |
| 6 | forward_selection | 9 | paired | +0.00169 | +0.00448 |
| 6 | learned_weights | 9 | paired | -0.01515 | -0.01049 |
| 6 | stacking | 9 | paired | +0.03032 | +0.33460 |
| 6 | threshold | 9 | paired | +0.00169 | +0.00448 |
| 6 | top_k | 9 | paired | +0.00169 | +0.00448 |
| 7 | – | 2 | paired | -0.03407 | -0.02853 |
| 8 | backward_elimination | 2 | paired | +0.04004 | +0.06073 |
| 8 | best_party | 2 | paired | +0.04004 | +0.06073 |
| 8 | cost_aware | 2 | paired | +0.04004 | +0.06073 |
| 8 | diversity_selection | 2 | paired | +0.04004 | +0.06073 |
| 8 | dynamic_selection | 2 | paired | +0.10051 | +0.12395 |
| 8 | equal_weights | 2 | paired | +0.00876 | +0.01145 |
| 8 | exhaustive_selection | 2 | paired | +0.04004 | +0.06073 |
| 8 | forward_selection | 2 | paired | +0.04004 | +0.06073 |
| 8 | learned_weights | 2 | paired | +0.03560 | +0.05035 |
| 8 | stacking | 2 | paired | -0.01059 | +0.29654 |
| 8 | threshold | 2 | paired | +0.04004 | +0.06073 |
| 8 | top_k | 2 | paired | +0.04004 | +0.06073 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00385 | +0.00682 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.06682 | +0.07263 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01428 | +0.02325 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01392 | +0.31876 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00905 | +0.01535 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01428 | +0.02325 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01420 | +0.02006 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01428 | +0.02325 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00905 | +0.01535 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00646 | +0.01115 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01428 | +0.02325 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03620 | -0.03003 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01428 | +0.02325 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0482 | 0.5177 | – | 12300288 | – |
| 2 | – | – | 3.8384 | 1.9558 | – | – | – |
| 3 | – | – | 0.0441 | 0.5990 | – | 13852672 | – |
| 4 | – | – | 6.2618 | 1.4586 | – | – | – |
| 5 | – | – | 1.6046 | – | backward_elimination 1.2199, best_party 0.6341, cost_aware 0.6409, diversity_selection 1.1323, dynamic_selection 1.2067, equal_weights 1.0892, exhaustive_selection 1.2198, forward_selection 1.2004, learned_weights 1.2799, stacking 1.0969, threshold 0.6567, top_k 1.0481 | 94478336 | – |
| 6 | – | – | 1.7469 | – | backward_elimination 1.2905, best_party 0.6459, cost_aware 0.5061, diversity_selection 1.1600, dynamic_selection 1.2736, equal_weights 1.0632, exhaustive_selection 1.1734, forward_selection 1.2314, learned_weights 1.3443, stacking 1.2309, threshold 1.1935, top_k 1.3651 | 95404032 | – |
| 7 | – | – | 0.0575 | 0.9050 | – | 13344768 | – |
| 8 | – | – | 1.6790 | – | backward_elimination 0.5733, best_party 0.5551, cost_aware 0.4764, diversity_selection 0.5182, dynamic_selection 1.3450, equal_weights 1.1378, exhaustive_selection 0.4896, forward_selection 0.4643, learned_weights 1.1788, stacking 1.0568, threshold 0.4282, top_k 0.4616 | 97296384 | – |
| 9 | – | – | 4.4720 | 1.0003 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
