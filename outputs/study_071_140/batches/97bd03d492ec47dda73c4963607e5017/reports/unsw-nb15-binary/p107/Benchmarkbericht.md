# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86274 | 0.87348 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86295 | 0.87627 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86274 | 0.87348 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86274 | 0.87348 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86151 | 0.87218 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84301 | 0.85435 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86274 | 0.87348 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86274 | 0.87348 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86348 | 0.87432 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86630 | 0.87689 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84301 | 0.85435 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86274 | 0.87348 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86363 | 0.87382 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82766 | 0.83612 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82766 | 0.83612 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86363 | 0.87382 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88063 | 0.89195 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86363 | 0.87382 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86363 | 0.87382 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82766 | 0.83612 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82774 | 0.83622 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86247 | 0.87318 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86363 | 0.87382 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86363 | 0.87382 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85472 | 0.86620 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83688 | 0.84842 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83688 | 0.84842 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85472 | 0.86620 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85056 | 0.86201 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85472 | 0.86620 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85472 | 0.86620 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85472 | 0.86620 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83583 | 0.84648 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84933 | 0.86059 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84367 | 0.85488 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85472 | 0.86620 |
| 7 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86295 | 0.87627 |
| 8 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79772 | 0.81578 |
| 9 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.75429 | 0.76148 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00344 | -0.00191 |
| 2 | best_party | 1 | paired | -0.00323 | +0.00088 |
| 2 | cost_aware | 1 | paired | -0.00344 | -0.00191 |
| 2 | diversity_selection | 1 | paired | -0.00344 | -0.00191 |
| 2 | dynamic_selection | 1 | paired | -0.00466 | -0.00321 |
| 2 | equal_weights | 1 | paired | -0.02317 | -0.02104 |
| 2 | exhaustive_selection | 1 | paired | -0.00344 | -0.00191 |
| 2 | forward_selection | 1 | paired | -0.00344 | -0.00191 |
| 2 | learned_weights | 1 | paired | -0.00269 | -0.00107 |
| 2 | stacking | 1 | paired | +0.00012 | +0.00150 |
| 2 | threshold | 1 | paired | -0.02317 | -0.02104 |
| 2 | top_k | 1 | paired | -0.00344 | -0.00191 |
| 4 | backward_elimination | 3 | paired | -0.00238 | -0.00137 |
| 4 | best_party | 3 | paired | -0.03835 | -0.03907 |
| 4 | cost_aware | 3 | paired | -0.03835 | -0.03907 |
| 4 | diversity_selection | 3 | paired | -0.00238 | -0.00137 |
| 4 | dynamic_selection | 3 | paired | +0.01462 | +0.01676 |
| 4 | equal_weights | 3 | paired | -0.00238 | -0.00137 |
| 4 | exhaustive_selection | 3 | paired | -0.00238 | -0.00137 |
| 4 | forward_selection | 3 | paired | -0.03835 | -0.03907 |
| 4 | learned_weights | 3 | paired | -0.03826 | -0.03898 |
| 4 | stacking | 3 | paired | -0.00354 | -0.00201 |
| 4 | threshold | 3 | paired | -0.00238 | -0.00137 |
| 4 | top_k | 3 | paired | -0.00238 | -0.00137 |
| 6 | backward_elimination | 5 | paired | -0.01112 | -0.00894 |
| 6 | best_party | 5 | paired | -0.02896 | -0.02673 |
| 6 | cost_aware | 5 | paired | -0.02896 | -0.02673 |
| 6 | diversity_selection | 5 | paired | -0.01112 | -0.00894 |
| 6 | dynamic_selection | 5 | paired | -0.01528 | -0.01313 |
| 6 | equal_weights | 5 | paired | -0.01112 | -0.00894 |
| 6 | exhaustive_selection | 5 | paired | -0.01112 | -0.00894 |
| 6 | forward_selection | 5 | paired | -0.01112 | -0.00894 |
| 6 | learned_weights | 5 | paired | -0.03002 | -0.02866 |
| 6 | stacking | 5 | paired | -0.01651 | -0.01455 |
| 6 | threshold | 5 | paired | -0.02217 | -0.02026 |
| 6 | top_k | 5 | paired | -0.01112 | -0.00894 |
| 7 | – | 1 | paired | -0.00323 | +0.00088 |
| 8 | – | 5 | paired | -0.06812 | -0.05936 |
| 9 | – | 3 | paired | -0.11172 | -0.11372 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00565 | -0.00407 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00664 | -0.00502 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00565 | -0.00407 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06102 | -0.05740 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00565 | -0.00407 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01764 | -0.01664 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02359 | -0.02257 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00565 | -0.00407 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02352 | -0.02164 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00177 | +0.00014 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01591 | -0.01422 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01223 | -0.01045 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02366 | -0.02290 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.8941 | 0.5404 | – | – | – |
| 2 | – | – | 2.9185 | – | backward_elimination 0.6687, best_party 0.2751, cost_aware 0.5054, diversity_selection 0.5502, dynamic_selection 0.8500, equal_weights 1.2868, exhaustive_selection 0.7632, forward_selection 0.6439, learned_weights 0.9543, stacking 0.9842, threshold 0.9879, top_k 0.6823 | – | – |
| 3 | – | – | 8.1648 | 0.6128 | – | – | – |
| 4 | – | – | 3.1068 | – | backward_elimination 0.8508, best_party 0.2900, cost_aware 0.3141, diversity_selection 0.9576, dynamic_selection 0.9285, equal_weights 1.0457, exhaustive_selection 0.9658, forward_selection 0.3329, learned_weights 1.0256, stacking 1.0304, threshold 1.0049, top_k 0.8062 | – | – |
| 5 | – | – | 15.8813 | 0.5630 | – | – | – |
| 6 | – | – | 3.5816 | – | backward_elimination 0.8911, best_party 0.3413, cost_aware 0.3132, diversity_selection 0.8183, dynamic_selection 0.8706, equal_weights 0.9205, exhaustive_selection 0.9127, forward_selection 1.0002, learned_weights 0.9932, stacking 0.9609, threshold 0.5970, top_k 0.8610 | – | – |
| 7 | – | – | 0.0107 | 0.4599 | – | – | – |
| 8 | – | – | 0.0107 | 0.3492 | – | – | – |
| 9 | – | – | 0.0158 | 0.4110 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
