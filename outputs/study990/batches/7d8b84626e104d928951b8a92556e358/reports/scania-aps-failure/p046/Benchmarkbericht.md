# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78433 | 0.97044 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77638 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77638 | 0.96875 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78433 | 0.97044 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78847 | 0.97300 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77916 | 0.96906 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78433 | 0.97044 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78433 | 0.97044 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77943 | 0.96913 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77916 | 0.96906 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78433 | 0.97044 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.75898 | 0.96306 |
| 4 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.76760 | 0.96631 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77868 | 0.96869 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77938 | 0.96937 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77152 | 0.96813 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77152 | 0.96813 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77938 | 0.96937 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78854 | 0.97269 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77588 | 0.96819 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77938 | 0.96937 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77938 | 0.96937 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77588 | 0.96819 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77588 | 0.96819 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77938 | 0.96937 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78461 | 0.97025 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77868 | 0.96869 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77868 | 0.96869 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78461 | 0.97025 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79729 | 0.97413 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77693 | 0.96800 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78461 | 0.97025 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78461 | 0.97025 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77790 | 0.96850 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77693 | 0.96800 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.78461 | 0.97025 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.01697 | +0.00494 |
| 1 | best_party | 5 | paired | +0.00901 | +0.00325 |
| 1 | cost_aware | 5 | paired | +0.00901 | +0.00325 |
| 1 | diversity_selection | 5 | paired | +0.01697 | +0.00494 |
| 1 | dynamic_selection | 5 | paired | +0.02111 | +0.00750 |
| 1 | equal_weights | 5 | paired | +0.01180 | +0.00356 |
| 1 | exhaustive_selection | 5 | paired | +0.01697 | +0.00494 |
| 1 | forward_selection | 5 | paired | +0.01697 | +0.00494 |
| 1 | learned_weights | 5 | paired | +0.01206 | +0.00362 |
| 1 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 1 | threshold | 5 | paired | +0.01180 | +0.00356 |
| 1 | top_k | 5 | paired | +0.01697 | +0.00494 |
| 3 | – | 5 | paired | -0.00839 | -0.00244 |
| 4 | – | 2 | paired | +0.00507 | +0.00219 |
| 6 | – | 8 | paired | +0.01709 | +0.00481 |
| 7 | backward_elimination | 2 | paired | +0.01686 | +0.00525 |
| 7 | best_party | 2 | paired | +0.00900 | +0.00400 |
| 7 | cost_aware | 2 | paired | +0.00900 | +0.00400 |
| 7 | diversity_selection | 2 | paired | +0.01686 | +0.00525 |
| 7 | dynamic_selection | 2 | paired | +0.02601 | +0.00856 |
| 7 | equal_weights | 2 | paired | +0.01336 | +0.00406 |
| 7 | exhaustive_selection | 2 | paired | +0.01686 | +0.00525 |
| 7 | forward_selection | 2 | paired | +0.01686 | +0.00525 |
| 7 | learned_weights | 2 | paired | +0.01336 | +0.00406 |
| 7 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 7 | threshold | 2 | paired | +0.01336 | +0.00406 |
| 7 | top_k | 2 | paired | +0.01686 | +0.00525 |
| 9 | backward_elimination | 8 | paired | +0.02301 | +0.00637 |
| 9 | best_party | 8 | paired | +0.01709 | +0.00481 |
| 9 | cost_aware | 8 | paired | +0.01709 | +0.00481 |
| 9 | diversity_selection | 8 | paired | +0.02301 | +0.00637 |
| 9 | dynamic_selection | 8 | paired | +0.03569 | +0.01025 |
| 9 | equal_weights | 8 | paired | +0.01533 | +0.00412 |
| 9 | exhaustive_selection | 8 | paired | +0.02301 | +0.00637 |
| 9 | forward_selection | 8 | paired | +0.02301 | +0.00637 |
| 9 | learned_weights | 8 | paired | +0.01631 | +0.00462 |
| 9 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 9 | threshold | 8 | paired | +0.01533 | +0.00412 |
| 9 | top_k | 8 | paired | +0.02301 | +0.00637 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01391 | +0.00410 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01895 | +0.00552 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01895 | +0.00552 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01170 | +0.00402 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02760 | +0.00877 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01895 | +0.00552 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01170 | +0.00402 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01895 | +0.00552 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01349 | +0.00392 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01349 | +0.00392 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01895 | +0.00552 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00459 | +0.00152 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0183 | – | backward_elimination 0.2322, best_party 0.1586, cost_aware 0.1077, diversity_selection 0.2099, dynamic_selection 0.3298, equal_weights 0.3614, exhaustive_selection 0.3246, forward_selection 0.2631, learned_weights 0.3536, stacking 0.3471, threshold 0.3761, top_k 0.2332 | 24305664 | – |
| 2 | – | – | 1.1963 | 0.3548 | – | – | – |
| 3 | – | – | 0.0600 | 0.2136 | – | 5464064 | – |
| 4 | – | – | 0.0709 | 0.1423 | – | 4476928 | – |
| 5 | – | – | 1.8437 | 0.4701 | – | – | – |
| 6 | – | – | 0.0468 | 0.1411 | – | 5468160 | – |
| 7 | – | – | 0.9296 | – | backward_elimination 0.2399, best_party 0.1144, cost_aware 0.1071, diversity_selection 0.2816, dynamic_selection 0.4398, equal_weights 0.4322, exhaustive_selection 0.2527, forward_selection 0.3073, learned_weights 0.3983, stacking 0.3770, threshold 0.3138, top_k 0.4824 | 24666112 | – |
| 8 | – | – | 1.6381 | 0.4011 | – | – | – |
| 9 | – | – | 1.0499 | – | backward_elimination 0.2750, best_party 0.1023, cost_aware 0.1981, diversity_selection 0.2137, dynamic_selection 0.2721, equal_weights 0.2931, exhaustive_selection 0.2060, forward_selection 0.1961, learned_weights 0.2996, stacking 0.3700, threshold 0.3946, top_k 0.2191 | 22773760 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
