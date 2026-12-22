# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46991 | 0.88311 |
| 1 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47654 | 0.88356 |
| 1 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58407 | 0.89019 |
| 1 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61603 | 0.89074 |
| 1 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52026 | 0.88732 |
| 1 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46991 | 0.88311 |
| 4 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47651 | 0.88345 |
| 4 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59152 | 0.89108 |
| 4 | bank-marketing | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61217 | 0.89008 |
| 4 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 5 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61601 | 0.89196 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47367 | 0.88322 |
| 8 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48503 | 0.88444 |
| 8 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61348 | 0.89285 |
| 8 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61474 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 8 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61370 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00153 | +0.00044 |
| 1 | best_party | 7 | paired | -0.00153 | +0.00044 |
| 1 | cost_aware | 7 | paired | -0.00153 | +0.00044 |
| 1 | diversity_selection | 7 | paired | -0.00153 | +0.00044 |
| 1 | dynamic_selection | 7 | paired | -0.14347 | -0.00796 |
| 1 | equal_weights | 7 | paired | -0.13683 | -0.00752 |
| 1 | exhaustive_selection | 7 | paired | -0.00153 | +0.00044 |
| 1 | forward_selection | 7 | paired | -0.00153 | +0.00044 |
| 1 | learned_weights | 7 | paired | -0.02931 | -0.00088 |
| 1 | stacking | 7 | paired | +0.00265 | -0.00033 |
| 1 | threshold | 7 | paired | -0.09312 | -0.00376 |
| 1 | top_k | 7 | paired | -0.00153 | +0.00044 |
| 2 | – | 9 | paired | -0.00905 | +0.00122 |
| 4 | backward_elimination | 3 | paired | -0.00148 | +0.00044 |
| 4 | best_party | 3 | paired | -0.00148 | +0.00044 |
| 4 | cost_aware | 3 | paired | -0.00148 | +0.00044 |
| 4 | diversity_selection | 3 | paired | -0.00148 | +0.00044 |
| 4 | dynamic_selection | 3 | paired | -0.14759 | -0.00840 |
| 4 | equal_weights | 3 | paired | -0.14099 | -0.00807 |
| 4 | exhaustive_selection | 3 | paired | -0.00148 | +0.00044 |
| 4 | forward_selection | 3 | paired | -0.00148 | +0.00044 |
| 4 | learned_weights | 3 | paired | -0.02597 | -0.00044 |
| 4 | stacking | 3 | paired | -0.00532 | -0.00144 |
| 4 | threshold | 3 | paired | -0.00148 | +0.00044 |
| 4 | top_k | 3 | paired | -0.00148 | +0.00044 |
| 5 | – | 7 | paired | -0.00153 | +0.00044 |
| 6 | – | 3 | paired | -0.00148 | +0.00044 |
| 8 | backward_elimination | 9 | paired | -0.00905 | +0.00122 |
| 8 | best_party | 9 | paired | -0.00905 | +0.00122 |
| 8 | cost_aware | 9 | paired | -0.00905 | +0.00122 |
| 8 | diversity_selection | 9 | paired | -0.00905 | +0.00122 |
| 8 | dynamic_selection | 9 | paired | -0.14908 | -0.00774 |
| 8 | equal_weights | 9 | paired | -0.13772 | -0.00652 |
| 8 | exhaustive_selection | 9 | paired | -0.00905 | +0.00122 |
| 8 | forward_selection | 9 | paired | -0.00905 | +0.00122 |
| 8 | learned_weights | 9 | paired | -0.00927 | +0.00188 |
| 8 | stacking | 9 | paired | -0.00801 | +0.00122 |
| 8 | threshold | 9 | paired | -0.00905 | +0.00122 |
| 8 | top_k | 9 | paired | -0.00905 | +0.00122 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03455 | -0.00070 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00356 | -0.00018 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.14671 | -0.00804 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02152 | +0.00018 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.13851 | -0.00737 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00402 | +0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3623 | – | backward_elimination 0.0162, best_party 0.0148, cost_aware 0.0157, diversity_selection 0.0150, dynamic_selection 0.0408, equal_weights 0.0407, exhaustive_selection 0.0144, forward_selection 0.0143, learned_weights 0.0404, stacking 0.0405, threshold 0.0271, top_k 0.0149 | – | – |
| 2 | – | – | 0.0037 | 0.0193 | – | – | – |
| 3 | – | – | 0.2228 | 0.0220 | – | – | – |
| 4 | – | – | 0.3728 | – | backward_elimination 0.0155, best_party 0.0162, cost_aware 0.0154, diversity_selection 0.0152, dynamic_selection 0.0402, equal_weights 0.0384, exhaustive_selection 0.0153, forward_selection 0.0156, learned_weights 0.0377, stacking 0.0379, threshold 0.0152, top_k 0.0141 | – | – |
| 5 | – | – | 0.0039 | 0.0206 | – | – | – |
| 6 | – | – | 0.0038 | 0.0211 | – | – | – |
| 7 | – | – | 0.2194 | 0.0215 | – | – | – |
| 8 | – | – | 0.3514 | – | backward_elimination 0.0135, best_party 0.0127, cost_aware 0.0135, diversity_selection 0.0123, dynamic_selection 0.0359, equal_weights 0.0362, exhaustive_selection 0.0133, forward_selection 0.0134, learned_weights 0.0360, stacking 0.0359, threshold 0.0141, top_k 0.0133 | – | – |
| 9 | – | – | 0.2203 | 0.0222 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
