# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.25826 | 0.54530 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24329 | 0.54484 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27658 | 0.55733 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28044 | 0.55920 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35948 | 0.57944 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39066 | 0.58413 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36288 | 0.57934 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27568 | 0.55678 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28169 | 0.55934 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34152 | 0.57417 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38815 | 0.58456 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35063 | 0.57491 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23665 | 0.53910 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26981 | 0.55202 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26433 | 0.55021 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34957 | 0.57526 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39466 | 0.58637 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34968 | 0.57467 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.10465 | -0.03611 |
| 3 | – | 2 | paired | -0.12377 | -0.03272 |
| 4 | backward_elimination | 2 | paired | -0.00418 | +0.00178 |
| 4 | best_party | 2 | paired | -0.00418 | +0.00178 |
| 4 | cost_aware | 2 | paired | -0.00418 | +0.00178 |
| 4 | diversity_selection | 2 | paired | -0.00418 | +0.00178 |
| 4 | dynamic_selection | 2 | paired | -0.09048 | -0.02024 |
| 4 | equal_weights | 2 | paired | -0.08662 | -0.01836 |
| 4 | exhaustive_selection | 2 | paired | -0.00418 | +0.00178 |
| 4 | forward_selection | 2 | paired | -0.00418 | +0.00178 |
| 4 | learned_weights | 2 | paired | -0.00758 | +0.00188 |
| 4 | stacking | 2 | paired | +0.02360 | +0.00656 |
| 4 | threshold | 2 | paired | -0.00418 | +0.00178 |
| 4 | top_k | 2 | paired | -0.00418 | +0.00178 |
| 5 | backward_elimination | 9 | paired | -0.01228 | -0.00650 |
| 5 | best_party | 9 | paired | -0.01228 | -0.00650 |
| 5 | cost_aware | 9 | paired | -0.01228 | -0.00650 |
| 5 | diversity_selection | 9 | paired | -0.01228 | -0.00650 |
| 5 | dynamic_selection | 9 | paired | -0.08723 | -0.02463 |
| 5 | equal_weights | 9 | paired | -0.08122 | -0.02207 |
| 5 | exhaustive_selection | 9 | paired | -0.01228 | -0.00650 |
| 5 | forward_selection | 9 | paired | -0.01228 | -0.00650 |
| 5 | learned_weights | 9 | paired | -0.02139 | -0.00724 |
| 5 | stacking | 9 | paired | +0.02524 | +0.00315 |
| 5 | threshold | 9 | paired | -0.01228 | -0.00650 |
| 5 | top_k | 9 | paired | -0.01228 | -0.00650 |
| 7 | – | 6 | paired | -0.12988 | -0.04110 |
| 8 | backward_elimination | 6 | paired | -0.01685 | -0.00553 |
| 8 | best_party | 6 | paired | -0.01685 | -0.00553 |
| 8 | cost_aware | 6 | paired | -0.01685 | -0.00553 |
| 8 | diversity_selection | 6 | paired | -0.01685 | -0.00553 |
| 8 | dynamic_selection | 6 | paired | -0.09672 | -0.02819 |
| 8 | equal_weights | 6 | paired | -0.10219 | -0.03000 |
| 8 | exhaustive_selection | 6 | paired | -0.01685 | -0.00553 |
| 8 | forward_selection | 6 | paired | -0.01685 | -0.00553 |
| 8 | learned_weights | 6 | paired | -0.01695 | -0.00494 |
| 8 | stacking | 6 | paired | +0.02813 | +0.00617 |
| 8 | threshold | 6 | paired | -0.01685 | -0.00553 |
| 8 | top_k | 6 | paired | -0.01685 | -0.00553 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01531 | -0.00344 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09001 | -0.02348 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09148 | -0.02435 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02566 | +0.00529 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11943 | -0.03665 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01110 | -0.00342 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0117 | 0.1455 | – | – | – |
| 2 | – | – | 19.1212 | 0.2404 | – | – | – |
| 3 | – | – | 0.0100 | 0.1271 | – | – | – |
| 4 | – | – | 10.5184 | – | backward_elimination 0.1605, best_party 0.1217, cost_aware 0.1379, diversity_selection 0.1360, dynamic_selection 0.4048, equal_weights 0.3996, exhaustive_selection 0.1306, forward_selection 0.1324, learned_weights 0.3557, stacking 0.4238, threshold 0.1341, top_k 0.1444 | – | – |
| 5 | – | – | 10.4192 | – | backward_elimination 0.1203, best_party 0.1013, cost_aware 0.1051, diversity_selection 0.1189, dynamic_selection 0.3957, equal_weights 0.3458, exhaustive_selection 0.1018, forward_selection 0.0997, learned_weights 0.3228, stacking 0.3212, threshold 0.0917, top_k 0.0885 | – | – |
| 6 | – | – | 15.2778 | 0.2045 | – | – | – |
| 7 | – | – | 0.0100 | 0.1214 | – | – | – |
| 8 | – | – | 10.0681 | – | backward_elimination 0.1169, best_party 0.0944, cost_aware 0.0924, diversity_selection 0.0904, dynamic_selection 0.3098, equal_weights 0.3186, exhaustive_selection 0.0957, forward_selection 0.1018, learned_weights 0.3820, stacking 0.3495, threshold 0.1110, top_k 0.1062 | – | – |
| 9 | – | – | 20.7371 | 0.2437 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
