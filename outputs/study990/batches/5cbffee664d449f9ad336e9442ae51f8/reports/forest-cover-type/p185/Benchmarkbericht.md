# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82382 | 0.88681 |
| 2 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81993 | 0.88768 |
| 2 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81993 | 0.88768 |
| 2 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82382 | 0.88681 |
| 2 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82721 | 0.89407 |
| 2 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82382 | 0.88681 |
| 2 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82382 | 0.88681 |
| 2 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82382 | 0.88681 |
| 2 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82410 | 0.88867 |
| 2 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84578 | 0.89816 |
| 2 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81993 | 0.88768 |
| 2 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82382 | 0.88681 |
| 3 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 4 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81436 | 0.87981 |
| 4 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81031 | 0.87544 |
| 4 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81031 | 0.87544 |
| 4 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81436 | 0.87981 |
| 4 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81933 | 0.88641 |
| 4 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81436 | 0.87981 |
| 4 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81436 | 0.87981 |
| 4 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81436 | 0.87981 |
| 4 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81452 | 0.87683 |
| 4 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83335 | 0.88933 |
| 4 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81031 | 0.87544 |
| 4 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81436 | 0.87981 |
| 5 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79640 | 0.87866 |
| 6 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81993 | 0.88768 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81234 | 0.88532 |
| 8 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79640 | 0.87866 |
| 8 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79640 | 0.87866 |
| 8 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81234 | 0.88532 |
| 8 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80795 | 0.88882 |
| 8 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81234 | 0.88532 |
| 8 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81234 | 0.88532 |
| 8 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81234 | 0.88532 |
| 8 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80231 | 0.87982 |
| 8 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83110 | 0.89287 |
| 8 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79640 | 0.87866 |
| 8 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81234 | 0.88532 |
| 9 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81031 | 0.87544 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.04250 | -0.03391 |
| 2 | best_party | 7 | paired | -0.04639 | -0.03304 |
| 2 | cost_aware | 7 | paired | -0.04639 | -0.03304 |
| 2 | diversity_selection | 7 | paired | -0.04250 | -0.03391 |
| 2 | dynamic_selection | 7 | paired | -0.03912 | -0.02664 |
| 2 | equal_weights | 7 | paired | -0.04250 | -0.03391 |
| 2 | exhaustive_selection | 7 | paired | -0.04250 | -0.03391 |
| 2 | forward_selection | 7 | paired | -0.04250 | -0.03391 |
| 2 | learned_weights | 7 | paired | -0.04223 | -0.03205 |
| 2 | stacking | 7 | paired | -0.02054 | -0.02256 |
| 2 | threshold | 7 | paired | -0.04639 | -0.03304 |
| 2 | top_k | 7 | paired | -0.04250 | -0.03391 |
| 4 | backward_elimination | 3 | paired | -0.05021 | -0.04041 |
| 4 | best_party | 3 | paired | -0.05426 | -0.04478 |
| 4 | cost_aware | 3 | paired | -0.05426 | -0.04478 |
| 4 | diversity_selection | 3 | paired | -0.05021 | -0.04041 |
| 4 | dynamic_selection | 3 | paired | -0.04524 | -0.03380 |
| 4 | equal_weights | 3 | paired | -0.05021 | -0.04041 |
| 4 | exhaustive_selection | 3 | paired | -0.05021 | -0.04041 |
| 4 | forward_selection | 3 | paired | -0.05021 | -0.04041 |
| 4 | learned_weights | 3 | paired | -0.05004 | -0.04339 |
| 4 | stacking | 3 | paired | -0.03122 | -0.03089 |
| 4 | threshold | 3 | paired | -0.05426 | -0.04478 |
| 4 | top_k | 3 | paired | -0.05021 | -0.04041 |
| 5 | – | 1 | paired | -0.06823 | -0.04342 |
| 6 | – | 7 | paired | -0.04639 | -0.03304 |
| 8 | backward_elimination | 1 | paired | -0.05229 | -0.03675 |
| 8 | best_party | 1 | paired | -0.06823 | -0.04342 |
| 8 | cost_aware | 1 | paired | -0.06823 | -0.04342 |
| 8 | diversity_selection | 1 | paired | -0.05229 | -0.03675 |
| 8 | dynamic_selection | 1 | paired | -0.05668 | -0.03325 |
| 8 | equal_weights | 1 | paired | -0.05229 | -0.03675 |
| 8 | exhaustive_selection | 1 | paired | -0.05229 | -0.03675 |
| 8 | forward_selection | 1 | paired | -0.05229 | -0.03675 |
| 8 | learned_weights | 1 | paired | -0.06232 | -0.04225 |
| 8 | stacking | 1 | paired | -0.03352 | -0.02921 |
| 8 | threshold | 1 | paired | -0.06823 | -0.04342 |
| 8 | top_k | 1 | paired | -0.05229 | -0.03675 |
| 9 | – | 3 | paired | -0.05426 | -0.04478 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05153 | -0.03923 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02843 | -0.02755 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04701 | -0.03123 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04833 | -0.03702 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05629 | -0.04041 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.7886 | 257.0086 | – | – | – |
| 2 | – | – | 2.1373 | – | backward_elimination 420.8033, best_party 229.7685, cost_aware 210.6486, diversity_selection 455.6949, dynamic_selection 442.6061, equal_weights 451.3001, exhaustive_selection 460.2969, forward_selection 456.0548, learned_weights 445.9278, stacking 434.2164, threshold 214.9113, top_k 443.8716 | 17702912 | – |
| 3 | – | – | 2.9800 | 367.7072 | – | – | – |
| 4 | – | – | 3.0903 | – | backward_elimination 433.7114, best_party 219.1855, cost_aware 229.6924, diversity_selection 434.1071, dynamic_selection 446.1948, equal_weights 440.0563, exhaustive_selection 444.5289, forward_selection 440.4975, learned_weights 450.5979, stacking 434.0122, threshold 222.1356, top_k 443.0066 | 20447232 | – |
| 5 | – | – | 0.3106 | 162.3213 | – | 12161024 | – |
| 6 | – | – | 0.3586 | 168.3942 | – | 15134720 | – |
| 7 | – | – | 1.5838 | 219.4437 | – | – | – |
| 8 | – | – | 2.1434 | – | backward_elimination 427.9167, best_party 220.9082, cost_aware 222.5198, diversity_selection 462.9853, dynamic_selection 453.2921, equal_weights 437.4794, exhaustive_selection 441.0192, forward_selection 359.9236, learned_weights 456.2918, stacking 448.9985, threshold 234.2488, top_k 423.1660 | 17940480 | – |
| 9 | – | – | 0.3673 | 244.0919 | – | 16330752 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
