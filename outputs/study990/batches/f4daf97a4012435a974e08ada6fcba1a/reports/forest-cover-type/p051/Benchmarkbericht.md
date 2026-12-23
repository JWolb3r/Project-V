# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16919 | 0.15500 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.13177 | 0.12340 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16919 | 0.15500 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16919 | 0.15500 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.18218 | 0.19419 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.07468 | 0.05738 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16919 | 0.15500 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16919 | 0.15500 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.03731 | 0.04655 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38666 | 0.61697 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16919 | 0.15500 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16919 | 0.15500 |
| 2 | forest-cover-type | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.07572 | 0.06161 |
| 3 | forest-cover-type | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.08465 | 0.08551 |
| 4 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 5 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 6 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.15431 | 0.09797 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.09672 | 0.12083 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17043 | 0.10650 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17043 | 0.10650 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22631 | 0.24340 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.06527 | 0.05360 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17043 | 0.10650 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17043 | 0.10650 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.06559 | 0.07501 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40098 | 0.63209 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17043 | 0.10650 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.17043 | 0.10650 |
| 8 | forest-cover-type | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.03206 | 0.02532 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.14973 | 0.12562 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.09080 | 0.07310 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.09080 | 0.07310 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.08958 | 0.06858 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.14381 | 0.19396 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.06358 | 0.06246 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.14973 | 0.12562 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.09080 | 0.07310 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.06004 | 0.05887 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32088 | 0.66750 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.09080 | 0.07310 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.09080 | 0.07310 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.04439 | +0.06817 |
| 1 | best_party | 4 | paired | +0.00696 | +0.03657 |
| 1 | cost_aware | 4 | paired | +0.04439 | +0.06817 |
| 1 | diversity_selection | 4 | paired | +0.04439 | +0.06817 |
| 1 | dynamic_selection | 4 | paired | +0.05738 | +0.10736 |
| 1 | equal_weights | 4 | paired | -0.05013 | -0.02945 |
| 1 | exhaustive_selection | 4 | paired | +0.04439 | +0.06817 |
| 1 | forward_selection | 4 | paired | +0.04439 | +0.06817 |
| 1 | learned_weights | 4 | paired | -0.08749 | -0.04028 |
| 1 | stacking | 4 | paired | +0.26185 | +0.53014 |
| 1 | threshold | 4 | paired | +0.04439 | +0.06817 |
| 1 | top_k | 4 | paired | +0.04439 | +0.06817 |
| 2 | – | 6 | paired | -0.05338 | -0.02804 |
| 3 | – | 5 | paired | -0.04367 | -0.00328 |
| 7 | backward_elimination | 5 | paired | +0.02600 | +0.00917 |
| 7 | best_party | 5 | paired | -0.03159 | +0.03204 |
| 7 | cost_aware | 5 | paired | +0.04211 | +0.01771 |
| 7 | diversity_selection | 5 | paired | +0.04211 | +0.01771 |
| 7 | dynamic_selection | 5 | paired | +0.09800 | +0.15461 |
| 7 | equal_weights | 5 | paired | -0.06304 | -0.03520 |
| 7 | exhaustive_selection | 5 | paired | +0.04211 | +0.01771 |
| 7 | forward_selection | 5 | paired | +0.04211 | +0.01771 |
| 7 | learned_weights | 5 | paired | -0.06272 | -0.01379 |
| 7 | stacking | 5 | paired | +0.27267 | +0.54330 |
| 7 | threshold | 5 | paired | +0.04211 | +0.01771 |
| 7 | top_k | 5 | paired | +0.04211 | +0.01771 |
| 8 | – | 4 | paired | -0.09274 | -0.06151 |
| 9 | backward_elimination | 6 | paired | +0.02063 | +0.03598 |
| 9 | best_party | 6 | paired | -0.03829 | -0.01654 |
| 9 | cost_aware | 6 | paired | -0.03829 | -0.01654 |
| 9 | diversity_selection | 6 | paired | -0.03951 | -0.02107 |
| 9 | dynamic_selection | 6 | paired | +0.01471 | +0.10432 |
| 9 | equal_weights | 6 | paired | -0.06552 | -0.02719 |
| 9 | exhaustive_selection | 6 | paired | +0.02063 | +0.03598 |
| 9 | forward_selection | 6 | paired | -0.03829 | -0.01654 |
| 9 | learned_weights | 6 | paired | -0.06906 | -0.03077 |
| 9 | stacking | 6 | paired | +0.19179 | +0.57785 |
| 9 | threshold | 6 | paired | -0.03829 | -0.01654 |
| 9 | top_k | 6 | paired | -0.03829 | -0.01654 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05670 | +0.12210 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01607 | +0.02311 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03034 | +0.03778 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06326 | -0.03094 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01607 | +0.02311 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01566 | +0.02161 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.24210 | +0.55043 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07309 | -0.02828 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01607 | +0.02311 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01607 | +0.02311 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02097 | +0.01735 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05956 | -0.03061 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03571 | +0.04062 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.8816 | – | backward_elimination 1.5781, best_party 0.8612, cost_aware 1.3763, diversity_selection 1.8961, dynamic_selection 4.0586, equal_weights 4.1746, exhaustive_selection 1.7000, forward_selection 1.6688, learned_weights 4.3163, stacking 4.5143, threshold 1.2738, top_k 1.6399 | 25387008 | – |
| 2 | – | – | 0.2291 | 1.4312 | – | 11206656 | – |
| 3 | – | – | 0.2084 | 1.0603 | – | 14426112 | – |
| 4 | – | – | 3.4443 | 2.1068 | – | – | – |
| 5 | – | – | 5.0508 | 2.5127 | – | – | – |
| 6 | – | – | 5.3659 | 1.9318 | – | – | – |
| 7 | – | – | 5.6889 | – | backward_elimination 3.0731, best_party 0.8129, cost_aware 1.3744, diversity_selection 2.4411, dynamic_selection 3.0985, equal_weights 2.8785, exhaustive_selection 1.6226, forward_selection 1.6510, learned_weights 4.1110, stacking 3.8365, threshold 1.3725, top_k 1.3061 | 27627520 | – |
| 8 | – | – | 0.2021 | 1.4466 | – | 19263488 | – |
| 9 | – | – | 5.9896 | – | backward_elimination 1.5968, best_party 0.7760, cost_aware 0.7066, diversity_selection 1.5599, dynamic_selection 3.6819, equal_weights 3.9654, exhaustive_selection 1.2481, forward_selection 0.5352, learned_weights 3.6877, stacking 4.4677, threshold 0.8391, top_k 1.2909 | 19337216 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
