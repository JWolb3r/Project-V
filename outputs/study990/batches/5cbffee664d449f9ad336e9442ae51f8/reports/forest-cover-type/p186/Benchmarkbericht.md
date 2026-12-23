# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82382 | 0.88681 |
| 3 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81993 | 0.88768 |
| 3 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81993 | 0.88768 |
| 3 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82382 | 0.88681 |
| 3 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82721 | 0.89407 |
| 3 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82382 | 0.88681 |
| 3 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82382 | 0.88681 |
| 3 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82382 | 0.88681 |
| 3 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82410 | 0.88867 |
| 3 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84578 | 0.89816 |
| 3 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81993 | 0.88768 |
| 3 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82382 | 0.88681 |
| 4 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81234 | 0.88532 |
| 4 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79640 | 0.87866 |
| 4 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79640 | 0.87866 |
| 4 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81234 | 0.88532 |
| 4 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80795 | 0.88882 |
| 4 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81234 | 0.88532 |
| 4 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81234 | 0.88532 |
| 4 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81234 | 0.88532 |
| 4 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80231 | 0.87982 |
| 4 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83110 | 0.89287 |
| 4 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79640 | 0.87866 |
| 4 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81234 | 0.88532 |
| 5 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81031 | 0.87544 |
| 6 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81436 | 0.87981 |
| 6 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81031 | 0.87544 |
| 6 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81031 | 0.87544 |
| 6 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81436 | 0.87981 |
| 6 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81933 | 0.88641 |
| 6 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81436 | 0.87981 |
| 6 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81436 | 0.87981 |
| 6 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81436 | 0.87981 |
| 6 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81452 | 0.87683 |
| 6 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83335 | 0.88933 |
| 6 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81031 | 0.87544 |
| 6 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81436 | 0.87981 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81993 | 0.88768 |
| 9 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79640 | 0.87866 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 7 | paired | -0.04250 | -0.03391 |
| 3 | best_party | 7 | paired | -0.04639 | -0.03304 |
| 3 | cost_aware | 7 | paired | -0.04639 | -0.03304 |
| 3 | diversity_selection | 7 | paired | -0.04250 | -0.03391 |
| 3 | dynamic_selection | 7 | paired | -0.03912 | -0.02664 |
| 3 | equal_weights | 7 | paired | -0.04250 | -0.03391 |
| 3 | exhaustive_selection | 7 | paired | -0.04250 | -0.03391 |
| 3 | forward_selection | 7 | paired | -0.04250 | -0.03391 |
| 3 | learned_weights | 7 | paired | -0.04223 | -0.03205 |
| 3 | stacking | 7 | paired | -0.02054 | -0.02256 |
| 3 | threshold | 7 | paired | -0.04639 | -0.03304 |
| 3 | top_k | 7 | paired | -0.04250 | -0.03391 |
| 4 | backward_elimination | 1 | paired | -0.05229 | -0.03675 |
| 4 | best_party | 1 | paired | -0.06823 | -0.04342 |
| 4 | cost_aware | 1 | paired | -0.06823 | -0.04342 |
| 4 | diversity_selection | 1 | paired | -0.05229 | -0.03675 |
| 4 | dynamic_selection | 1 | paired | -0.05668 | -0.03325 |
| 4 | equal_weights | 1 | paired | -0.05229 | -0.03675 |
| 4 | exhaustive_selection | 1 | paired | -0.05229 | -0.03675 |
| 4 | forward_selection | 1 | paired | -0.05229 | -0.03675 |
| 4 | learned_weights | 1 | paired | -0.06232 | -0.04225 |
| 4 | stacking | 1 | paired | -0.03352 | -0.02921 |
| 4 | threshold | 1 | paired | -0.06823 | -0.04342 |
| 4 | top_k | 1 | paired | -0.05229 | -0.03675 |
| 5 | – | 2 | paired | -0.05426 | -0.04478 |
| 6 | backward_elimination | 2 | paired | -0.05021 | -0.04041 |
| 6 | best_party | 2 | paired | -0.05426 | -0.04478 |
| 6 | cost_aware | 2 | paired | -0.05426 | -0.04478 |
| 6 | diversity_selection | 2 | paired | -0.05021 | -0.04041 |
| 6 | dynamic_selection | 2 | paired | -0.04524 | -0.03380 |
| 6 | equal_weights | 2 | paired | -0.05021 | -0.04041 |
| 6 | exhaustive_selection | 2 | paired | -0.05021 | -0.04041 |
| 6 | forward_selection | 2 | paired | -0.05021 | -0.04041 |
| 6 | learned_weights | 2 | paired | -0.05004 | -0.04339 |
| 6 | stacking | 2 | paired | -0.03122 | -0.03089 |
| 6 | threshold | 2 | paired | -0.05426 | -0.04478 |
| 6 | top_k | 2 | paired | -0.05021 | -0.04041 |
| 8 | – | 7 | paired | -0.04639 | -0.03304 |
| 9 | – | 1 | paired | -0.06823 | -0.04342 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02843 | -0.02755 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05153 | -0.03923 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04701 | -0.03123 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5932 | 231.9550 | – | – | – |
| 2 | – | – | 2.6686 | 367.1011 | – | – | – |
| 3 | – | – | 2.2057 | – | backward_elimination 435.9930, best_party 211.9929, cost_aware 211.4136, diversity_selection 447.4224, dynamic_selection 445.8966, equal_weights 459.0632, exhaustive_selection 462.2454, forward_selection 440.5892, learned_weights 459.2280, stacking 434.7973, threshold 223.2458, top_k 433.2511 | 19804160 | – |
| 4 | – | – | 2.3090 | – | backward_elimination 441.8408, best_party 220.0663, cost_aware 216.6858, diversity_selection 442.5673, dynamic_selection 434.8022, equal_weights 439.6255, exhaustive_selection 457.6061, forward_selection 449.5816, learned_weights 443.7741, stacking 453.6432, threshold 217.5359, top_k 452.7075 | 18182144 | – |
| 5 | – | – | 0.3206 | 236.8471 | – | 16637952 | – |
| 6 | – | – | 2.9739 | – | backward_elimination 442.2852, best_party 214.3484, cost_aware 227.9288, diversity_selection 439.9465, dynamic_selection 463.3795, equal_weights 431.9630, exhaustive_selection 410.9858, forward_selection 379.8397, learned_weights 449.0524, stacking 441.8938, threshold 224.3099, top_k 444.8301 | 21028864 | – |
| 7 | – | – | 1.6381 | 223.1219 | – | – | – |
| 8 | – | – | 0.3115 | 173.1416 | – | 15544320 | – |
| 9 | – | – | 0.3066 | 158.2006 | – | 12062720 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
