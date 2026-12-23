# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74741 | 0.84193 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73553 | 0.84110 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73553 | 0.84110 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74741 | 0.84193 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74969 | 0.84694 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71439 | 0.82394 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74741 | 0.84193 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74741 | 0.84193 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74295 | 0.84291 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.78580 | 0.85833 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73553 | 0.84110 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74741 | 0.84193 |
| 4 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54435 | 0.64520 |
| 5 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73121 | 0.83884 |
| 5 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71702 | 0.82688 |
| 5 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71702 | 0.82688 |
| 5 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73121 | 0.83884 |
| 5 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73015 | 0.84140 |
| 5 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70651 | 0.82626 |
| 5 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73121 | 0.83884 |
| 5 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73121 | 0.83884 |
| 5 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73091 | 0.83542 |
| 5 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.77484 | 0.85102 |
| 5 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71702 | 0.82688 |
| 5 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73121 | 0.83884 |
| 6 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.45304 | 0.60311 |
| 7 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.37542 | 0.56018 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80212 |
| 9 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67115 | 0.77602 |
| 9 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80212 |
| 9 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80212 |
| 9 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70106 | 0.81178 |
| 9 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70209 | 0.80738 |
| 9 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80212 |
| 9 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80212 |
| 9 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71027 | 0.80289 |
| 9 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.75689 | 0.82222 |
| 9 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67115 | 0.77602 |
| 9 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70707 | 0.80212 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.11716 | -0.07829 |
| 3 | best_party | 2 | paired | -0.12904 | -0.07912 |
| 3 | cost_aware | 2 | paired | -0.12904 | -0.07912 |
| 3 | diversity_selection | 2 | paired | -0.11716 | -0.07829 |
| 3 | dynamic_selection | 2 | paired | -0.11488 | -0.07328 |
| 3 | equal_weights | 2 | paired | -0.15018 | -0.09628 |
| 3 | exhaustive_selection | 2 | paired | -0.11716 | -0.07829 |
| 3 | forward_selection | 2 | paired | -0.11716 | -0.07829 |
| 3 | learned_weights | 2 | paired | -0.12162 | -0.07730 |
| 3 | stacking | 2 | paired | -0.07877 | -0.06188 |
| 3 | threshold | 2 | paired | -0.12904 | -0.07912 |
| 3 | top_k | 2 | paired | -0.11716 | -0.07829 |
| 4 | – | 2 | paired | -0.32022 | -0.27502 |
| 5 | backward_elimination | 8 | paired | -0.13511 | -0.08187 |
| 5 | best_party | 8 | paired | -0.14930 | -0.09384 |
| 5 | cost_aware | 8 | paired | -0.14930 | -0.09384 |
| 5 | diversity_selection | 8 | paired | -0.13511 | -0.08187 |
| 5 | dynamic_selection | 8 | paired | -0.13617 | -0.07932 |
| 5 | equal_weights | 8 | paired | -0.15981 | -0.09446 |
| 5 | exhaustive_selection | 8 | paired | -0.13511 | -0.08187 |
| 5 | forward_selection | 8 | paired | -0.13511 | -0.08187 |
| 5 | learned_weights | 8 | paired | -0.13541 | -0.08530 |
| 5 | stacking | 8 | paired | -0.09148 | -0.06970 |
| 5 | threshold | 8 | paired | -0.14930 | -0.09384 |
| 5 | top_k | 8 | paired | -0.13511 | -0.08187 |
| 6 | – | 1 | paired | -0.41159 | -0.31897 |
| 7 | – | 8 | paired | -0.49091 | -0.36053 |
| 9 | backward_elimination | 1 | paired | -0.15756 | -0.11995 |
| 9 | best_party | 1 | paired | -0.19348 | -0.14605 |
| 9 | cost_aware | 1 | paired | -0.15756 | -0.11995 |
| 9 | diversity_selection | 1 | paired | -0.15756 | -0.11995 |
| 9 | dynamic_selection | 1 | paired | -0.16357 | -0.11030 |
| 9 | equal_weights | 1 | paired | -0.16253 | -0.11470 |
| 9 | exhaustive_selection | 1 | paired | -0.15756 | -0.11995 |
| 9 | forward_selection | 1 | paired | -0.15756 | -0.11995 |
| 9 | learned_weights | 1 | paired | -0.15436 | -0.11919 |
| 9 | stacking | 1 | paired | -0.10774 | -0.09985 |
| 9 | threshold | 1 | paired | -0.19348 | -0.14605 |
| 9 | top_k | 1 | paired | -0.15756 | -0.11995 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15727 | -0.10634 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14530 | -0.09764 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13821 | -0.08763 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15751 | -0.10181 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.40757 | -0.31817 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09266 | -0.07714 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13713 | -0.09393 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15727 | -0.10634 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13661 | -0.09337 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5666 | 229.5978 | – | – | – |
| 2 | – | – | 2.1229 | 235.7701 | – | – | – |
| 3 | – | – | 3.8663 | – | backward_elimination 385.6083, best_party 187.6465, cost_aware 182.7826, diversity_selection 375.2391, dynamic_selection 547.0706, equal_weights 503.2062, exhaustive_selection 385.0006, forward_selection 362.7078, learned_weights 572.9104, stacking 529.0622, threshold 194.4409, top_k 357.7911 | 20537344 | – |
| 4 | – | – | 0.2323 | 137.9951 | – | 16752640 | – |
| 5 | – | – | 2.6759 | – | backward_elimination 377.3058, best_party 184.3365, cost_aware 175.1828, diversity_selection 364.2885, dynamic_selection 556.4749, equal_weights 537.6119, exhaustive_selection 382.4791, forward_selection 368.4320, learned_weights 551.2308, stacking 560.8324, threshold 173.7992, top_k 358.6328 | 18022400 | – |
| 6 | – | – | 0.2320 | 139.0513 | – | 16797696 | – |
| 7 | – | – | 0.2074 | 137.4918 | – | 11706368 | – |
| 8 | – | – | 1.5752 | 218.5567 | – | – | – |
| 9 | – | – | 3.3339 | – | backward_elimination 342.8694, best_party 191.3706, cost_aware 378.3509, diversity_selection 366.0519, dynamic_selection 555.6290, equal_weights 544.8178, exhaustive_selection 348.8194, forward_selection 357.5399, learned_weights 536.5726, stacking 539.6831, threshold 177.8732, top_k 366.7782 | 19279872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
