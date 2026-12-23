# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59826 | 0.59830 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72375 | 0.73281 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26544 | 0.33337 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69352 | 0.69476 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84005 | 0.85841 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84005 | 0.85841 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.75751 | 0.76677 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69802 | 0.70051 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64807 | 0.64825 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84005 | 0.85841 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84005 | 0.85841 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81580 | 0.83301 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82354 | 0.84079 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84005 | 0.85841 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84005 | 0.85841 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64261 | 0.64344 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64261 | 0.64344 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64261 | 0.64344 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65481 | 0.65617 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68004 | 0.68269 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59948 | 0.59977 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64261 | 0.64344 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64261 | 0.64344 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62653 | 0.62749 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69458 | 0.69809 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64261 | 0.64344 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64261 | 0.64344 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.74987 | 0.75606 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72375 | 0.73281 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72375 | 0.73281 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72375 | 0.73281 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.74863 | 0.75643 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.69026 | 0.69198 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.74953 | 0.75640 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72375 | 0.73281 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.74205 | 0.74965 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.75035 | 0.75820 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65429 | 0.65551 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.74135 | 0.74875 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02380 | -0.02384 |
| 3 | – | 9 | paired | +0.10202 | +0.11100 |
| 4 | – | 8 | paired | -0.35627 | -0.28843 |
| 5 | backward_elimination | 1 | paired | +0.07145 | +0.07262 |
| 5 | best_party | 1 | paired | +0.21799 | +0.23627 |
| 5 | cost_aware | 1 | paired | +0.21799 | +0.23627 |
| 5 | diversity_selection | 1 | paired | +0.13545 | +0.14463 |
| 5 | dynamic_selection | 1 | paired | +0.07596 | +0.07837 |
| 5 | equal_weights | 1 | paired | +0.02601 | +0.02611 |
| 5 | exhaustive_selection | 1 | paired | +0.21799 | +0.23627 |
| 5 | forward_selection | 1 | paired | +0.21799 | +0.23627 |
| 5 | learned_weights | 1 | paired | +0.19374 | +0.21086 |
| 5 | stacking | 1 | paired | +0.20148 | +0.21865 |
| 5 | threshold | 1 | paired | +0.21799 | +0.23627 |
| 5 | top_k | 1 | paired | +0.21799 | +0.23627 |
| 6 | backward_elimination | 8 | paired | +0.02090 | +0.02164 |
| 6 | best_party | 8 | paired | +0.02090 | +0.02164 |
| 6 | cost_aware | 8 | paired | +0.02090 | +0.02164 |
| 6 | diversity_selection | 8 | paired | +0.03309 | +0.03437 |
| 6 | dynamic_selection | 8 | paired | +0.05833 | +0.06089 |
| 6 | equal_weights | 8 | paired | -0.02223 | -0.02203 |
| 6 | exhaustive_selection | 8 | paired | +0.02090 | +0.02164 |
| 6 | forward_selection | 8 | paired | +0.02090 | +0.02164 |
| 6 | learned_weights | 8 | paired | +0.00481 | +0.00569 |
| 6 | stacking | 8 | paired | +0.07287 | +0.07629 |
| 6 | threshold | 8 | paired | +0.02090 | +0.02164 |
| 6 | top_k | 8 | paired | +0.02090 | +0.02164 |
| 7 | backward_elimination | 9 | paired | +0.12814 | +0.13424 |
| 7 | best_party | 9 | paired | +0.10202 | +0.11100 |
| 7 | cost_aware | 9 | paired | +0.10202 | +0.11100 |
| 7 | diversity_selection | 9 | paired | +0.10202 | +0.11100 |
| 7 | dynamic_selection | 9 | paired | +0.12689 | +0.13461 |
| 7 | equal_weights | 9 | paired | +0.06853 | +0.07016 |
| 7 | exhaustive_selection | 9 | paired | +0.12780 | +0.13458 |
| 7 | forward_selection | 9 | paired | +0.10202 | +0.11100 |
| 7 | learned_weights | 9 | paired | +0.12032 | +0.12784 |
| 7 | stacking | 9 | paired | +0.12862 | +0.13639 |
| 7 | threshold | 9 | paired | +0.03255 | +0.03369 |
| 7 | top_k | 9 | paired | +0.11962 | +0.12694 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.07350 | +0.07617 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.09019 | +0.09667 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.11364 | +0.12297 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.13432 | +0.14377 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.11950 | +0.12828 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.11364 | +0.12297 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02410 | +0.02475 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.12223 | +0.13083 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.11364 | +0.12297 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.09048 | +0.09720 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.10629 | +0.11480 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09268 | -0.06709 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.08706 | +0.09129 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3438 | 3.1230 | – | – | – |
| 2 | – | – | 0.0757 | 0.6417 | – | 5140480 | – |
| 3 | – | – | 0.0736 | 0.7795 | – | 3641344 | – |
| 4 | – | – | 0.0625 | 0.9224 | – | 2666496 | – |
| 5 | – | – | 1.6101 | – | backward_elimination 4.1471, best_party 0.4958, cost_aware 0.4331, diversity_selection 0.8916, dynamic_selection 4.4284, equal_weights 3.7355, exhaustive_selection 0.4034, forward_selection 0.5616, learned_weights 5.4449, stacking 4.4536, threshold 0.6090, top_k 0.5597 | 25407488 | – |
| 6 | – | – | 1.1165 | – | backward_elimination 0.4970, best_party 0.3759, cost_aware 0.3631, diversity_selection 0.9920, dynamic_selection 3.9398, equal_weights 4.0622, exhaustive_selection 0.4444, forward_selection 0.4053, learned_weights 3.8344, stacking 4.3401, threshold 0.3983, top_k 0.3600 | 24248320 | – |
| 7 | – | – | 1.5792 | – | backward_elimination 3.4194, best_party 0.5937, cost_aware 0.6001, diversity_selection 0.4912, dynamic_selection 4.4815, equal_weights 4.0398, exhaustive_selection 1.4381, forward_selection 0.5547, learned_weights 4.3670, stacking 3.7644, threshold 1.0522, top_k 1.2934 | 27242496 | – |
| 8 | – | – | 1.0145 | 2.8381 | – | – | – |
| 9 | – | – | 1.1495 | 2.7886 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
