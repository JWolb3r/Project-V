# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86114 | 0.87142 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82838 | 0.84065 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85813 | 0.86831 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86114 | 0.87142 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85205 | 0.86210 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86114 | 0.87142 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86114 | 0.87142 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86114 | 0.87142 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.83286 | 0.84568 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86253 | 0.87259 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85813 | 0.86831 |
| 2 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86114 | 0.87142 |
| 3 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86409 | 0.87412 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85477 | 0.86656 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86710 | 0.87702 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86838 | 0.87826 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.86700 | 0.87692 |
| 7 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82838 | 0.84065 |
| 8 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87295 | 0.88415 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87127 | 0.88251 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85539 | 0.86709 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87478 | 0.88565 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87488 | 0.88562 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87477 | 0.88563 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00470 | -0.00372 |
| 2 | best_party | 8 | paired | -0.03746 | -0.03449 |
| 2 | cost_aware | 8 | paired | -0.00771 | -0.00683 |
| 2 | diversity_selection | 8 | paired | -0.00470 | -0.00372 |
| 2 | dynamic_selection | 8 | paired | -0.01379 | -0.01304 |
| 2 | equal_weights | 8 | paired | -0.00470 | -0.00372 |
| 2 | exhaustive_selection | 8 | paired | -0.00470 | -0.00372 |
| 2 | forward_selection | 8 | paired | -0.00470 | -0.00372 |
| 2 | learned_weights | 8 | paired | -0.03298 | -0.02946 |
| 2 | stacking | 8 | paired | -0.00331 | -0.00256 |
| 2 | threshold | 8 | paired | -0.00771 | -0.00683 |
| 2 | top_k | 8 | paired | -0.00470 | -0.00372 |
| 3 | – | 1 | paired | +0.00082 | +0.00153 |
| 5 | – | 4 | paired | +0.00876 | +0.01044 |
| 6 | backward_elimination | 1 | paired | +0.00082 | +0.00153 |
| 6 | best_party | 1 | paired | +0.00082 | +0.00153 |
| 6 | cost_aware | 1 | paired | +0.00082 | +0.00153 |
| 6 | diversity_selection | 1 | paired | +0.00082 | +0.00153 |
| 6 | dynamic_selection | 1 | paired | -0.00209 | -0.00127 |
| 6 | equal_weights | 1 | paired | -0.01141 | -0.00883 |
| 6 | exhaustive_selection | 1 | paired | +0.00082 | +0.00153 |
| 6 | forward_selection | 1 | paired | +0.00082 | +0.00153 |
| 6 | learned_weights | 1 | paired | +0.00092 | +0.00163 |
| 6 | stacking | 1 | paired | +0.00220 | +0.00287 |
| 6 | threshold | 1 | paired | +0.00082 | +0.00153 |
| 6 | top_k | 1 | paired | +0.00082 | +0.00153 |
| 7 | – | 8 | paired | -0.03746 | -0.03449 |
| 9 | backward_elimination | 4 | paired | +0.00876 | +0.01044 |
| 9 | best_party | 4 | paired | +0.00876 | +0.01044 |
| 9 | cost_aware | 4 | paired | +0.00876 | +0.01044 |
| 9 | diversity_selection | 4 | paired | +0.00694 | +0.00896 |
| 9 | dynamic_selection | 4 | paired | +0.00526 | +0.00732 |
| 9 | equal_weights | 4 | paired | -0.01062 | -0.00810 |
| 9 | exhaustive_selection | 4 | paired | +0.00876 | +0.01044 |
| 9 | forward_selection | 4 | paired | +0.00876 | +0.01044 |
| 9 | learned_weights | 4 | paired | +0.00877 | +0.01045 |
| 9 | stacking | 4 | paired | +0.00887 | +0.01043 |
| 9 | threshold | 4 | paired | +0.00876 | +0.01044 |
| 9 | top_k | 4 | paired | +0.00876 | +0.01044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00062 | +0.00171 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00929 | -0.00751 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00891 | -0.00689 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00102 | +0.00226 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00162 | +0.00275 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00162 | +0.00275 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00162 | +0.00275 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00062 | +0.00171 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00929 | -0.00751 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00354 | -0.00233 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00259 | +0.00358 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00776 | -0.00579 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00162 | +0.00275 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.7155 | 0.5083 | – | – | – |
| 2 | – | – | 2.9197 | – | backward_elimination 0.9258, best_party 0.3493, cost_aware 0.6274, diversity_selection 0.7776, dynamic_selection 0.8262, equal_weights 0.7853, exhaustive_selection 0.9047, forward_selection 0.8371, learned_weights 0.8363, stacking 0.8234, threshold 0.5514, top_k 0.8530 | – | – |
| 3 | – | – | 0.0096 | 0.3731 | – | – | – |
| 4 | – | – | 7.5130 | 0.5925 | – | – | – |
| 5 | – | – | 0.0115 | 0.3685 | – | – | – |
| 6 | – | – | 8.8811 | – | backward_elimination 0.3628, best_party 0.3034, cost_aware 0.2884, diversity_selection 0.2820, dynamic_selection 0.8356, equal_weights 0.7679, exhaustive_selection 0.2803, forward_selection 0.2633, learned_weights 0.7934, stacking 0.7574, threshold 0.2517, top_k 0.2627 | – | – |
| 7 | – | – | 0.0115 | 0.4205 | – | – | – |
| 8 | – | – | 19.4193 | 0.5069 | – | – | – |
| 9 | – | – | 3.3977 | – | backward_elimination 0.2614, best_party 0.2946, cost_aware 0.2539, diversity_selection 0.5141, dynamic_selection 0.8657, equal_weights 0.8563, exhaustive_selection 0.2537, forward_selection 0.2822, learned_weights 0.8147, stacking 0.8201, threshold 0.3117, top_k 0.3007 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
