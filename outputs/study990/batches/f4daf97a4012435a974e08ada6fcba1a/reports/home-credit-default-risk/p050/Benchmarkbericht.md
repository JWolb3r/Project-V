# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27873 | 0.29719 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.10706 | 0.10926 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26146 | 0.27485 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.22331 | 0.22882 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.11154 | 0.11331 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19591 | 0.19788 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19851 | 0.20072 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19414 | 0.19602 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19340 | 0.19518 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19340 | 0.19518 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19414 | 0.19602 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.22789 | 0.23430 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.11902 | 0.12022 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19414 | 0.19602 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19414 | 0.19602 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.15198 | 0.15198 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19340 | 0.19518 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19414 | 0.19602 |
| 7 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26776 | 0.28283 |
| 8 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19340 | 0.19518 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | +0.13284 | +0.14752 |
| 2 | best_party | 3 | paired | +0.13284 | +0.14752 |
| 2 | cost_aware | 3 | paired | +0.13284 | +0.14752 |
| 2 | diversity_selection | 3 | paired | +0.13284 | +0.14752 |
| 2 | dynamic_selection | 3 | paired | +0.14381 | +0.16188 |
| 2 | equal_weights | 3 | paired | -0.02786 | -0.02605 |
| 2 | exhaustive_selection | 3 | paired | +0.13284 | +0.14752 |
| 2 | forward_selection | 3 | paired | +0.13284 | +0.14752 |
| 2 | learned_weights | 3 | paired | +0.12653 | +0.13954 |
| 2 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 2 | threshold | 3 | paired | +0.13284 | +0.14752 |
| 2 | top_k | 3 | paired | +0.13284 | +0.14752 |
| 4 | – | 1 | paired | +0.06122 | +0.06317 |
| 5 | backward_elimination | 1 | paired | +0.06122 | +0.06317 |
| 5 | best_party | 1 | paired | +0.06122 | +0.06317 |
| 5 | cost_aware | 1 | paired | +0.06122 | +0.06317 |
| 5 | diversity_selection | 1 | paired | +0.06122 | +0.06317 |
| 5 | dynamic_selection | 1 | paired | +0.08602 | +0.09126 |
| 5 | equal_weights | 1 | paired | -0.02575 | -0.02424 |
| 5 | exhaustive_selection | 1 | paired | +0.06122 | +0.06317 |
| 5 | forward_selection | 1 | paired | +0.06122 | +0.06317 |
| 5 | learned_weights | 1 | paired | +0.05862 | +0.06032 |
| 5 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 1 | paired | +0.06122 | +0.06317 |
| 5 | top_k | 1 | paired | +0.06122 | +0.06317 |
| 6 | backward_elimination | 9 | paired | +0.05108 | +0.05284 |
| 6 | best_party | 9 | paired | +0.05033 | +0.05200 |
| 6 | cost_aware | 9 | paired | +0.05033 | +0.05200 |
| 6 | diversity_selection | 9 | paired | +0.05108 | +0.05284 |
| 6 | dynamic_selection | 9 | paired | +0.08482 | +0.09112 |
| 6 | equal_weights | 9 | paired | -0.02404 | -0.02296 |
| 6 | exhaustive_selection | 9 | paired | +0.05108 | +0.05284 |
| 6 | forward_selection | 9 | paired | +0.05108 | +0.05284 |
| 6 | learned_weights | 9 | paired | +0.00891 | +0.00880 |
| 6 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 6 | threshold | 9 | paired | +0.05033 | +0.05200 |
| 6 | top_k | 9 | paired | +0.05108 | +0.05284 |
| 7 | – | 3 | paired | +0.13284 | +0.14752 |
| 8 | – | 9 | paired | +0.05033 | +0.05200 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02589 | -0.02442 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08171 | +0.08784 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08171 | +0.08784 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08146 | +0.08756 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08171 | +0.08784 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08171 | +0.08784 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08146 | +0.08756 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08146 | +0.08756 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08146 | +0.08756 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08171 | +0.08784 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.06469 | +0.06955 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10488 | +0.11475 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.8169 | 2.5399 | – | – | – |
| 2 | – | – | 4.1553 | – | backward_elimination 0.8571, best_party 0.9439, cost_aware 1.1955, diversity_selection 0.8132, dynamic_selection 2.1255, equal_weights 2.1346, exhaustive_selection 0.7898, forward_selection 0.7606, learned_weights 2.1510, stacking 1.7478, threshold 0.9652, top_k 1.0329 | 25686016 | – |
| 3 | – | – | 11.4307 | 2.7090 | – | – | – |
| 4 | – | – | 0.1772 | 1.8024 | – | 7217152 | – |
| 5 | – | – | 3.9610 | – | backward_elimination 1.0369, best_party 1.0409, cost_aware 0.9761, diversity_selection 0.8675, dynamic_selection 2.5827, equal_weights 2.0686, exhaustive_selection 0.8454, forward_selection 1.5152, learned_weights 1.7483, stacking 2.0212, threshold 0.9414, top_k 0.9169 | 35213312 | – |
| 6 | – | – | 2.6740 | – | backward_elimination 1.9715, best_party 0.9280, cost_aware 0.9243, diversity_selection 1.2541, dynamic_selection 1.6341, equal_weights 2.3709, exhaustive_selection 1.2188, forward_selection 1.2417, learned_weights 1.7948, stacking 1.9640, threshold 0.8675, top_k 1.5193 | 34082816 | – |
| 7 | – | – | 0.1911 | 1.6928 | – | 6815744 | – |
| 8 | – | – | 0.2778 | 1.2098 | – | 5697536 | – |
| 9 | – | – | 8.0709 | 1.5560 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
