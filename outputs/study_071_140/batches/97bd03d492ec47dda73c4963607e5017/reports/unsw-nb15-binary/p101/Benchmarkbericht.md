# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 3 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76550 | 0.77261 |
| 4 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 5 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83896 | 0.85365 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83344 | 0.84272 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71842 | 0.73545 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83344 | 0.84272 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83344 | 0.84272 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85508 | 0.86655 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84790 | 0.85841 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83344 | 0.84272 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83344 | 0.84272 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83054 | 0.83988 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85860 | 0.86925 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84790 | 0.85841 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83344 | 0.84272 |
| 7 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.76102 | 0.77859 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85958 | 0.87025 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84725 | 0.86251 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85958 | 0.87025 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85958 | 0.87025 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86615 | 0.87665 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86709 | 0.87769 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85958 | 0.87025 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85958 | 0.87025 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86549 | 0.87705 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86638 | 0.87718 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86709 | 0.87769 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85958 | 0.87025 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86527 | 0.87602 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85248 | 0.86286 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85248 | 0.86286 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86527 | 0.87602 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86275 | 0.87345 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85908 | 0.87014 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86527 | 0.87602 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86527 | 0.87602 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85984 | 0.87029 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86123 | 0.87164 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86527 | 0.87602 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86527 | 0.87602 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 4 | paired | -0.10035 | -0.10253 |
| 5 | – | 1 | paired | -0.02722 | -0.02175 |
| 6 | backward_elimination | 4 | paired | -0.03240 | -0.03242 |
| 6 | best_party | 4 | paired | -0.14742 | -0.13969 |
| 6 | cost_aware | 4 | paired | -0.03240 | -0.03242 |
| 6 | diversity_selection | 4 | paired | -0.03240 | -0.03242 |
| 6 | dynamic_selection | 4 | paired | -0.01076 | -0.00859 |
| 6 | equal_weights | 4 | paired | -0.01794 | -0.01673 |
| 6 | exhaustive_selection | 4 | paired | -0.03240 | -0.03242 |
| 6 | forward_selection | 4 | paired | -0.03240 | -0.03242 |
| 6 | learned_weights | 4 | paired | -0.03530 | -0.03526 |
| 6 | stacking | 4 | paired | -0.00724 | -0.00589 |
| 6 | threshold | 4 | paired | -0.01794 | -0.01673 |
| 6 | top_k | 4 | paired | -0.03240 | -0.03242 |
| 7 | – | 2 | paired | -0.10499 | -0.09661 |
| 8 | backward_elimination | 1 | paired | -0.00660 | -0.00514 |
| 8 | best_party | 1 | paired | -0.01893 | -0.01288 |
| 8 | cost_aware | 1 | paired | -0.00660 | -0.00514 |
| 8 | diversity_selection | 1 | paired | -0.00660 | -0.00514 |
| 8 | dynamic_selection | 1 | paired | -0.00003 | +0.00125 |
| 8 | equal_weights | 1 | paired | +0.00092 | +0.00230 |
| 8 | exhaustive_selection | 1 | paired | -0.00660 | -0.00514 |
| 8 | forward_selection | 1 | paired | -0.00660 | -0.00514 |
| 8 | learned_weights | 1 | paired | -0.00068 | +0.00165 |
| 8 | stacking | 1 | paired | +0.00021 | +0.00179 |
| 8 | threshold | 1 | paired | +0.00092 | +0.00230 |
| 8 | top_k | 1 | paired | -0.00660 | -0.00514 |
| 9 | backward_elimination | 2 | paired | -0.00074 | +0.00083 |
| 9 | best_party | 2 | paired | -0.01353 | -0.01233 |
| 9 | cost_aware | 2 | paired | -0.01353 | -0.01233 |
| 9 | diversity_selection | 2 | paired | -0.00074 | +0.00083 |
| 9 | dynamic_selection | 2 | paired | -0.00326 | -0.00174 |
| 9 | equal_weights | 2 | paired | -0.00693 | -0.00505 |
| 9 | exhaustive_selection | 2 | paired | -0.00074 | +0.00083 |
| 9 | forward_selection | 2 | paired | -0.00074 | +0.00083 |
| 9 | learned_weights | 2 | paired | -0.00617 | -0.00490 |
| 9 | stacking | 2 | paired | -0.00478 | -0.00355 |
| 9 | threshold | 2 | paired | -0.00074 | +0.00083 |
| 9 | top_k | 2 | paired | -0.00074 | +0.00083 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01325 | -0.01224 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00394 | -0.00255 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01325 | -0.01224 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01325 | -0.01224 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01751 | -0.01663 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07752 | -0.07363 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00592 | -0.00453 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00799 | -0.00650 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01325 | -0.01224 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00468 | -0.00302 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05996 | -0.05497 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01325 | -0.01224 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01405 | -0.01284 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.1928 | 0.4290 | – | – | – |
| 2 | – | – | 4.9886 | 0.4773 | – | – | – |
| 3 | – | – | 0.0091 | 0.3611 | – | – | – |
| 4 | – | – | 9.2753 | 0.4644 | – | – | – |
| 5 | – | – | 0.0106 | 0.3718 | – | – | – |
| 6 | – | – | 2.6042 | – | backward_elimination 0.5646, best_party 0.2772, cost_aware 0.5716, diversity_selection 0.4966, dynamic_selection 0.7434, equal_weights 0.7735, exhaustive_selection 0.4800, forward_selection 0.5654, learned_weights 0.8269, stacking 0.7474, threshold 0.7551, top_k 0.5109 | – | – |
| 7 | – | – | 0.0139 | 0.3706 | – | – | – |
| 8 | – | – | 2.2030 | – | backward_elimination 0.5771, best_party 0.3211, cost_aware 0.6050, diversity_selection 0.5678, dynamic_selection 0.7685, equal_weights 0.7423, exhaustive_selection 0.5672, forward_selection 0.5050, learned_weights 0.7951, stacking 0.7484, threshold 0.7581, top_k 0.4867 | – | – |
| 9 | – | – | 2.2830 | – | backward_elimination 0.5466, best_party 0.2726, cost_aware 0.2809, diversity_selection 0.5310, dynamic_selection 0.7848, equal_weights 0.7541, exhaustive_selection 0.4680, forward_selection 0.5182, learned_weights 0.7121, stacking 0.7771, threshold 0.5059, top_k 0.5210 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
