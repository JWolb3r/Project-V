# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12897 | 0.14876 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12897 | 0.14876 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12897 | 0.14876 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12897 | 0.14876 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14253 | 0.17163 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.08904 | 0.07042 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12897 | 0.14876 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12897 | 0.14876 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12825 | 0.14820 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32822 | 0.60313 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.08904 | 0.07042 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12897 | 0.14876 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13002 | 0.13463 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.10176 | 0.08110 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14462 | 0.11507 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24916 | 0.59954 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 2 | forest-cover-type | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 3 | forest-cover-type | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14568 | 0.11594 |
| 4 | forest-cover-type | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12279 | 0.05807 |
| 5 | forest-cover-type | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.10582 | 0.06833 |
| 6 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 7 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12851 | 0.15902 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.08928 | 0.07521 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14196 | 0.15408 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.26368 | 0.60264 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 8 | forest-cover-type | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13283 | 0.14820 |
| 9 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00066 | +0.05996 |
| 1 | best_party | 9 | paired | +0.00066 | +0.05996 |
| 1 | cost_aware | 9 | paired | +0.00066 | +0.05996 |
| 1 | diversity_selection | 9 | paired | +0.00066 | +0.05996 |
| 1 | dynamic_selection | 9 | paired | +0.01421 | +0.08284 |
| 1 | equal_weights | 9 | paired | -0.03927 | -0.01837 |
| 1 | exhaustive_selection | 9 | paired | +0.00066 | +0.05996 |
| 1 | forward_selection | 9 | paired | +0.00066 | +0.05996 |
| 1 | learned_weights | 9 | paired | -0.00006 | +0.05940 |
| 1 | stacking | 9 | paired | +0.19991 | +0.51434 |
| 1 | threshold | 9 | paired | -0.03927 | -0.01837 |
| 1 | top_k | 9 | paired | +0.00066 | +0.05996 |
| 2 | backward_elimination | 7 | paired | +0.01658 | +0.02629 |
| 2 | best_party | 7 | paired | +0.01658 | +0.02629 |
| 2 | cost_aware | 7 | paired | +0.01658 | +0.02629 |
| 2 | diversity_selection | 7 | paired | +0.01658 | +0.02629 |
| 2 | dynamic_selection | 7 | paired | +0.00092 | +0.04498 |
| 2 | equal_weights | 7 | paired | -0.02733 | -0.00855 |
| 2 | exhaustive_selection | 7 | paired | +0.01658 | +0.02629 |
| 2 | forward_selection | 7 | paired | +0.01658 | +0.02629 |
| 2 | learned_weights | 7 | paired | +0.01552 | +0.02542 |
| 2 | stacking | 7 | paired | +0.12006 | +0.50989 |
| 2 | threshold | 7 | paired | +0.01658 | +0.02629 |
| 2 | top_k | 7 | paired | +0.01658 | +0.02629 |
| 3 | – | 7 | paired | +0.01658 | +0.02629 |
| 4 | – | 9 | paired | -0.00552 | -0.03072 |
| 5 | – | 6 | paired | -0.01898 | -0.01850 |
| 8 | backward_elimination | 6 | paired | +0.00803 | +0.06137 |
| 8 | best_party | 6 | paired | +0.00803 | +0.06137 |
| 8 | cost_aware | 6 | paired | +0.00803 | +0.06137 |
| 8 | diversity_selection | 6 | paired | +0.00803 | +0.06137 |
| 8 | dynamic_selection | 6 | paired | +0.00370 | +0.07219 |
| 8 | equal_weights | 6 | paired | -0.03552 | -0.01162 |
| 8 | exhaustive_selection | 6 | paired | +0.00803 | +0.06137 |
| 8 | forward_selection | 6 | paired | +0.00803 | +0.06137 |
| 8 | learned_weights | 6 | paired | +0.01716 | +0.06725 |
| 8 | stacking | 6 | paired | +0.13887 | +0.51580 |
| 8 | threshold | 6 | paired | +0.00803 | +0.06137 |
| 8 | top_k | 6 | paired | +0.00803 | +0.06137 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.04921 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00489 | +0.02309 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03404 | -0.01285 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00264 | -0.00764 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.04921 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.04921 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.04921 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01087 | +0.05069 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.04921 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.04921 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00628 | +0.06667 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.04921 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.15295 | +0.51335 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5436 | – | backward_elimination 1.0597, best_party 1.2013, cost_aware 0.8397, diversity_selection 0.8629, dynamic_selection 1.7759, equal_weights 1.8593, exhaustive_selection 0.7572, forward_selection 0.7126, learned_weights 1.5958, stacking 1.8038, threshold 1.5120, top_k 0.8183 | 25866240 | – |
| 2 | – | – | 2.0468 | – | backward_elimination 1.0236, best_party 0.8581, cost_aware 0.8540, diversity_selection 0.9140, dynamic_selection 2.0000, equal_weights 1.4087, exhaustive_selection 0.7251, forward_selection 0.7334, learned_weights 1.4452, stacking 1.5452, threshold 1.1249, top_k 0.9041 | 20983808 | – |
| 3 | – | – | 0.3090 | 1.2337 | – | 11829248 | – |
| 4 | – | – | 0.2478 | 1.0813 | – | 13062144 | – |
| 5 | – | – | 0.3217 | 1.3721 | – | 19238912 | – |
| 6 | – | – | 3.1795 | 1.7090 | – | – | – |
| 7 | – | – | 3.8007 | 1.5830 | – | – | – |
| 8 | – | – | 2.4552 | – | backward_elimination 0.9682, best_party 0.9743, cost_aware 0.8045, diversity_selection 1.0285, dynamic_selection 1.9463, equal_weights 1.9741, exhaustive_selection 0.6939, forward_selection 0.7250, learned_weights 1.9616, stacking 1.6951, threshold 0.7030, top_k 0.8530 | 24195072 | – |
| 9 | – | – | 3.1962 | 1.8132 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
