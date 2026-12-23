# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30479 | 0.36164 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25728 | 0.25343 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.21762 | 0.21545 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25728 | 0.25343 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25728 | 0.25343 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35326 | 0.37928 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.09039 | 0.12184 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25728 | 0.25343 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25728 | 0.25343 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.14268 | 0.15771 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25388 | 0.53983 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25728 | 0.25343 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25728 | 0.25343 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31886 | 0.37169 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30479 | 0.36164 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31886 | 0.37169 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31886 | 0.37169 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35597 | 0.44155 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.13462 | 0.14646 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31886 | 0.37169 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31886 | 0.37169 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30391 | 0.34815 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23684 | 0.54274 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30479 | 0.36164 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31886 | 0.37169 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28033 | 0.28478 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27263 | 0.35931 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27263 | 0.35931 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28033 | 0.28478 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34990 | 0.42500 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.09124 | 0.12403 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28033 | 0.28478 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28033 | 0.28478 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27530 | 0.34727 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23477 | 0.54326 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27263 | 0.35931 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28033 | 0.28478 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22053 | 0.22172 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19383 | 0.19273 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | +0.10063 | +0.15370 |
| 4 | backward_elimination | 1 | paired | +0.01309 | +0.01052 |
| 4 | best_party | 1 | paired | -0.02657 | -0.02745 |
| 4 | cost_aware | 1 | paired | +0.01309 | +0.01052 |
| 4 | diversity_selection | 1 | paired | +0.01309 | +0.01052 |
| 4 | dynamic_selection | 1 | paired | +0.10906 | +0.13638 |
| 4 | equal_weights | 1 | paired | -0.15381 | -0.12106 |
| 4 | exhaustive_selection | 1 | paired | +0.01309 | +0.01052 |
| 4 | forward_selection | 1 | paired | +0.01309 | +0.01052 |
| 4 | learned_weights | 1 | paired | -0.10152 | -0.08519 |
| 4 | stacking | 1 | paired | +0.00968 | +0.29693 |
| 4 | threshold | 1 | paired | +0.01309 | +0.01052 |
| 4 | top_k | 1 | paired | +0.01309 | +0.01052 |
| 5 | backward_elimination | 9 | paired | +0.11470 | +0.16375 |
| 5 | best_party | 9 | paired | +0.10063 | +0.15370 |
| 5 | cost_aware | 9 | paired | +0.11470 | +0.16375 |
| 5 | diversity_selection | 9 | paired | +0.11470 | +0.16375 |
| 5 | dynamic_selection | 9 | paired | +0.15181 | +0.23361 |
| 5 | equal_weights | 9 | paired | -0.06954 | -0.06148 |
| 5 | exhaustive_selection | 9 | paired | +0.11470 | +0.16375 |
| 5 | forward_selection | 9 | paired | +0.11470 | +0.16375 |
| 5 | learned_weights | 9 | paired | +0.09975 | +0.14020 |
| 5 | stacking | 9 | paired | +0.03268 | +0.33479 |
| 5 | threshold | 9 | paired | +0.10063 | +0.15370 |
| 5 | top_k | 9 | paired | +0.11470 | +0.16375 |
| 6 | backward_elimination | 3 | paired | +0.06768 | +0.06668 |
| 6 | best_party | 3 | paired | +0.05999 | +0.14121 |
| 6 | cost_aware | 3 | paired | +0.05999 | +0.14121 |
| 6 | diversity_selection | 3 | paired | +0.06768 | +0.06668 |
| 6 | dynamic_selection | 3 | paired | +0.13726 | +0.20690 |
| 6 | equal_weights | 3 | paired | -0.12141 | -0.09407 |
| 6 | exhaustive_selection | 3 | paired | +0.06768 | +0.06668 |
| 6 | forward_selection | 3 | paired | +0.06768 | +0.06668 |
| 6 | learned_weights | 3 | paired | +0.06265 | +0.12916 |
| 6 | stacking | 3 | paired | +0.02212 | +0.32516 |
| 6 | threshold | 3 | paired | +0.05999 | +0.14121 |
| 6 | top_k | 3 | paired | +0.06768 | +0.06668 |
| 7 | – | 1 | paired | -0.02367 | -0.02119 |
| 8 | – | 3 | paired | -0.01882 | -0.02537 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05790 | +0.10181 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06516 | +0.08032 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02149 | +0.31896 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06516 | +0.08032 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01938 | +0.03572 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.13271 | +0.19229 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06516 | +0.08032 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02029 | +0.06139 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04468 | +0.08915 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06516 | +0.08032 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06516 | +0.08032 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.06259 | +0.10516 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11492 | -0.09220 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.0232 | 1.0603 | – | – | – |
| 2 | – | – | 0.0511 | 0.4918 | – | 26431488 | – |
| 3 | – | – | 4.4250 | 1.1475 | – | – | – |
| 4 | – | – | 1.8530 | – | backward_elimination 0.9188, best_party 0.4537, cost_aware 1.0722, diversity_selection 0.8595, dynamic_selection 2.5202, equal_weights 2.5174, exhaustive_selection 0.8555, forward_selection 0.8946, learned_weights 2.3059, stacking 2.4017, threshold 0.9019, top_k 1.0505 | 100048896 | – |
| 5 | – | – | 2.4424 | – | backward_elimination 0.9869, best_party 0.4050, cost_aware 0.8088, diversity_selection 0.8469, dynamic_selection 2.2251, equal_weights 2.6525, exhaustive_selection 0.9669, forward_selection 0.9079, learned_weights 2.6619, stacking 2.4075, threshold 0.3533, top_k 0.8899 | 95883264 | – |
| 6 | – | – | 2.0628 | – | backward_elimination 0.8559, best_party 0.4039, cost_aware 0.5863, diversity_selection 0.8578, dynamic_selection 2.8278, equal_weights 2.2775, exhaustive_selection 0.9246, forward_selection 1.1392, learned_weights 2.5909, stacking 2.5747, threshold 0.5234, top_k 0.9629 | 93339648 | – |
| 7 | – | – | 0.0544 | 0.5572 | – | 24887296 | – |
| 8 | – | – | 0.0664 | 0.4649 | – | 24317952 | – |
| 9 | – | – | 4.2886 | 0.9765 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
