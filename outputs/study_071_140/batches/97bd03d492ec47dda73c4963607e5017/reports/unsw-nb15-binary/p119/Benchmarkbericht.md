# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85454 | 0.86434 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86552 | 0.87602 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84240 | 0.85325 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86406 | 0.87417 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87226 | 0.88271 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 3 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86194 | 0.87227 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86779 | 0.87887 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86779 | 0.87887 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86194 | 0.87227 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85424 | 0.86532 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82178 | 0.83194 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86194 | 0.87227 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86194 | 0.87227 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86785 | 0.87890 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86393 | 0.87468 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84840 | 0.85857 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86779 | 0.87887 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87406 |
| 8 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86779 | 0.87887 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83851 | 0.84843 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84421 | 0.85600 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78819 | 0.79943 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87328 | 0.88457 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86661 | 0.87740 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87331 | 0.88460 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00222 | -0.00133 |
| 2 | best_party | 1 | paired | -0.00222 | -0.00133 |
| 2 | cost_aware | 1 | paired | -0.00222 | -0.00133 |
| 2 | diversity_selection | 1 | paired | -0.01163 | -0.01105 |
| 2 | dynamic_selection | 1 | paired | -0.00066 | +0.00063 |
| 2 | equal_weights | 1 | paired | -0.02378 | -0.02215 |
| 2 | exhaustive_selection | 1 | paired | -0.00222 | -0.00133 |
| 2 | forward_selection | 1 | paired | -0.00222 | -0.00133 |
| 2 | learned_weights | 1 | paired | -0.00212 | -0.00123 |
| 2 | stacking | 1 | paired | +0.00608 | +0.00732 |
| 2 | threshold | 1 | paired | -0.00222 | -0.00133 |
| 2 | top_k | 1 | paired | -0.00222 | -0.00133 |
| 3 | – | 4 | paired | +0.00730 | +0.00941 |
| 5 | backward_elimination | 6 | paired | -0.00390 | -0.00287 |
| 5 | best_party | 6 | paired | +0.00195 | +0.00373 |
| 5 | cost_aware | 6 | paired | +0.00195 | +0.00373 |
| 5 | diversity_selection | 6 | paired | -0.00390 | -0.00287 |
| 5 | dynamic_selection | 6 | paired | -0.01160 | -0.00982 |
| 5 | equal_weights | 6 | paired | -0.04406 | -0.04320 |
| 5 | exhaustive_selection | 6 | paired | -0.00390 | -0.00287 |
| 5 | forward_selection | 6 | paired | -0.00390 | -0.00287 |
| 5 | learned_weights | 6 | paired | +0.00201 | +0.00376 |
| 5 | stacking | 6 | paired | -0.00191 | -0.00046 |
| 5 | threshold | 6 | paired | -0.01744 | -0.01657 |
| 5 | top_k | 6 | paired | +0.00195 | +0.00373 |
| 7 | – | 1 | paired | -0.00222 | -0.00133 |
| 8 | – | 6 | paired | +0.00195 | +0.00373 |
| 9 | backward_elimination | 4 | paired | +0.00730 | +0.00941 |
| 9 | best_party | 4 | paired | +0.00730 | +0.00941 |
| 9 | cost_aware | 4 | paired | +0.00730 | +0.00941 |
| 9 | diversity_selection | 4 | paired | -0.02750 | -0.02676 |
| 9 | dynamic_selection | 4 | paired | -0.02180 | -0.01919 |
| 9 | equal_weights | 4 | paired | -0.07782 | -0.07577 |
| 9 | exhaustive_selection | 4 | paired | +0.00730 | +0.00941 |
| 9 | forward_selection | 4 | paired | +0.00730 | +0.00941 |
| 9 | learned_weights | 4 | paired | +0.00727 | +0.00938 |
| 9 | stacking | 4 | paired | +0.00060 | +0.00221 |
| 9 | threshold | 4 | paired | +0.00730 | +0.00941 |
| 9 | top_k | 4 | paired | +0.00730 | +0.00941 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00159 | +0.00302 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00283 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00039 | +0.00174 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00234 | +0.00394 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00039 | +0.00174 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00234 | +0.00394 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00039 | +0.00174 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00239 | +0.00397 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01135 | -0.00946 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01434 | -0.01356 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00234 | +0.00394 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00234 | +0.00394 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04855 | -0.04704 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.0666 | 0.5270 | – | – | – |
| 2 | – | – | 2.6584 | – | backward_elimination 0.2760, best_party 0.2607, cost_aware 0.2678, diversity_selection 0.4498, dynamic_selection 1.1050, equal_weights 1.0839, exhaustive_selection 0.2415, forward_selection 0.2551, learned_weights 1.2450, stacking 1.1343, threshold 0.2557, top_k 0.2566 | – | – |
| 3 | – | – | 0.0119 | 0.3478 | – | – | – |
| 4 | – | – | 4.9956 | 0.4784 | – | – | – |
| 5 | – | – | 3.3313 | – | backward_elimination 0.4466, best_party 0.2375, cost_aware 0.2327, diversity_selection 0.4553, dynamic_selection 1.1388, equal_weights 1.2155, exhaustive_selection 0.4776, forward_selection 0.4347, learned_weights 1.1704, stacking 1.1627, threshold 0.4606, top_k 0.2489 | – | – |
| 6 | – | – | 14.4069 | 0.4537 | – | – | – |
| 7 | – | – | 0.0098 | 0.3578 | – | – | – |
| 8 | – | – | 0.0117 | 0.3943 | – | – | – |
| 9 | – | – | 3.7465 | – | backward_elimination 0.2723, best_party 0.2735, cost_aware 0.2850, diversity_selection 0.4297, dynamic_selection 1.1360, equal_weights 1.2122, exhaustive_selection 0.2438, forward_selection 0.2648, learned_weights 1.1555, stacking 1.0777, threshold 0.2512, top_k 0.2553 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
