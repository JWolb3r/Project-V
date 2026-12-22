# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.18928 | 0.49538 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26080 | 0.63940 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20608 | 0.59911 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49735 | 0.71027 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 2 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31355 | 0.67073 |
| 3 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.22877 | 0.63736 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.18579 | 0.59548 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30179 | 0.66801 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50461 | 0.71619 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 4 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30180 | 0.66802 |
| 5 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.10659 | 0.49057 |
| 6 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.19239 | 0.53685 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23083 | 0.64076 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.19009 | 0.59383 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52316 | 0.71790 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 8 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31545 | 0.67250 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.31174 | -0.21678 |
| 2 | backward_elimination | 7 | paired | -0.18748 | -0.04143 |
| 2 | best_party | 7 | paired | -0.18748 | -0.04143 |
| 2 | cost_aware | 7 | paired | -0.18748 | -0.04143 |
| 2 | diversity_selection | 7 | paired | -0.18748 | -0.04143 |
| 2 | dynamic_selection | 7 | paired | -0.24022 | -0.07276 |
| 2 | equal_weights | 7 | paired | -0.29494 | -0.11305 |
| 2 | exhaustive_selection | 7 | paired | -0.18748 | -0.04143 |
| 2 | forward_selection | 7 | paired | -0.18748 | -0.04143 |
| 2 | learned_weights | 7 | paired | -0.18748 | -0.04143 |
| 2 | stacking | 7 | paired | -0.00367 | -0.00188 |
| 2 | threshold | 7 | paired | -0.18748 | -0.04143 |
| 2 | top_k | 7 | paired | -0.18748 | -0.04143 |
| 4 | backward_elimination | 9 | paired | -0.19295 | -0.04689 |
| 4 | best_party | 9 | paired | -0.19295 | -0.04689 |
| 4 | cost_aware | 9 | paired | -0.19295 | -0.04689 |
| 4 | diversity_selection | 9 | paired | -0.19295 | -0.04689 |
| 4 | dynamic_selection | 9 | paired | -0.26597 | -0.07755 |
| 4 | equal_weights | 9 | paired | -0.30895 | -0.11943 |
| 4 | exhaustive_selection | 9 | paired | -0.19295 | -0.04689 |
| 4 | forward_selection | 9 | paired | -0.19295 | -0.04689 |
| 4 | learned_weights | 9 | paired | -0.19295 | -0.04690 |
| 4 | stacking | 9 | paired | +0.00987 | +0.00127 |
| 4 | threshold | 9 | paired | -0.19295 | -0.04689 |
| 4 | top_k | 9 | paired | -0.19295 | -0.04689 |
| 5 | – | 3 | paired | -0.39053 | -0.22364 |
| 6 | – | 9 | paired | -0.30235 | -0.17807 |
| 8 | backward_elimination | 3 | paired | -0.18167 | -0.04172 |
| 8 | best_party | 3 | paired | -0.18167 | -0.04172 |
| 8 | cost_aware | 3 | paired | -0.18167 | -0.04172 |
| 8 | diversity_selection | 3 | paired | -0.18167 | -0.04172 |
| 8 | dynamic_selection | 3 | paired | -0.26629 | -0.07346 |
| 8 | equal_weights | 3 | paired | -0.30703 | -0.12038 |
| 8 | exhaustive_selection | 3 | paired | -0.18167 | -0.04172 |
| 8 | forward_selection | 3 | paired | -0.18167 | -0.04172 |
| 8 | learned_weights | 3 | paired | -0.18167 | -0.04172 |
| 8 | stacking | 3 | paired | +0.02604 | +0.00368 |
| 8 | threshold | 3 | paired | -0.18167 | -0.04172 |
| 8 | top_k | 3 | paired | -0.18167 | -0.04172 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.30364 | -0.11762 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33487 | -0.20616 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.04335 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25749 | -0.07459 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01074 | +0.00102 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0377 | 0.1839 | – | – | – |
| 2 | – | – | 36.8714 | – | backward_elimination 0.1011, best_party 0.0994, cost_aware 0.0959, diversity_selection 0.0967, dynamic_selection 0.4609, equal_weights 0.4793, exhaustive_selection 0.1001, forward_selection 0.0984, learned_weights 0.4461, stacking 0.4307, threshold 0.0902, top_k 0.0880 | – | – |
| 3 | – | – | 126.8816 | 0.2198 | – | – | – |
| 4 | – | – | 35.9253 | – | backward_elimination 0.0994, best_party 0.0919, cost_aware 0.0884, diversity_selection 0.0983, dynamic_selection 0.4475, equal_weights 0.4172, exhaustive_selection 0.0898, forward_selection 0.0967, learned_weights 0.4010, stacking 0.4310, threshold 0.0909, top_k 0.0873 | – | – |
| 5 | – | – | 0.0672 | 0.2150 | – | – | – |
| 6 | – | – | 0.0274 | 0.1770 | – | – | – |
| 7 | – | – | 133.6245 | 0.2332 | – | – | – |
| 8 | – | – | 38.8882 | – | backward_elimination 0.0982, best_party 0.1007, cost_aware 0.0960, diversity_selection 0.0898, dynamic_selection 0.4483, equal_weights 0.4152, exhaustive_selection 0.0947, forward_selection 0.0900, learned_weights 0.4180, stacking 0.4354, threshold 0.1007, top_k 0.0896 | – | – |
| 9 | – | – | 140.9342 | 0.2121 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
