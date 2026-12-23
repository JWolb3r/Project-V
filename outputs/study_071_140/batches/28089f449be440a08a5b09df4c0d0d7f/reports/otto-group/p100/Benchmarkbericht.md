# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57520 | 0.70580 |
| 2 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59514 | 0.73239 |
| 2 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57338 | 0.70265 |
| 2 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57338 | 0.70265 |
| 2 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59514 | 0.73239 |
| 2 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59107 | 0.72964 |
| 2 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59514 | 0.73239 |
| 2 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59514 | 0.73239 |
| 2 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59514 | 0.73239 |
| 2 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58036 | 0.70976 |
| 2 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66082 | 0.74992 |
| 2 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57338 | 0.70265 |
| 2 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59514 | 0.73239 |
| 3 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 4 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59780 | 0.73392 |
| 4 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57520 | 0.70580 |
| 4 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57520 | 0.70580 |
| 4 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59780 | 0.73392 |
| 4 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59677 | 0.73142 |
| 4 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59780 | 0.73392 |
| 4 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59780 | 0.73392 |
| 4 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59780 | 0.73392 |
| 4 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57802 | 0.70976 |
| 4 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66734 | 0.75331 |
| 4 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57520 | 0.70580 |
| 4 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59780 | 0.73392 |
| 5 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59746 | 0.73368 |
| 5 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58294 | 0.70750 |
| 5 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58294 | 0.70750 |
| 5 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59746 | 0.73368 |
| 5 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59180 | 0.73206 |
| 5 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59746 | 0.73368 |
| 5 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59746 | 0.73368 |
| 5 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59746 | 0.73368 |
| 5 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58545 | 0.71251 |
| 5 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67061 | 0.75299 |
| 5 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58294 | 0.70750 |
| 5 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59746 | 0.73368 |
| 6 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57338 | 0.70265 |
| 7 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58294 | 0.70750 |
| 8 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.08711 | -0.04888 |
| 2 | backward_elimination | 3 | paired | -0.06914 | -0.01980 |
| 2 | best_party | 3 | paired | -0.09090 | -0.04953 |
| 2 | cost_aware | 3 | paired | -0.09090 | -0.04953 |
| 2 | diversity_selection | 3 | paired | -0.06914 | -0.01980 |
| 2 | dynamic_selection | 3 | paired | -0.07321 | -0.02254 |
| 2 | equal_weights | 3 | paired | -0.06914 | -0.01980 |
| 2 | exhaustive_selection | 3 | paired | -0.06914 | -0.01980 |
| 2 | forward_selection | 3 | paired | -0.06914 | -0.01980 |
| 2 | learned_weights | 3 | paired | -0.08392 | -0.04242 |
| 2 | stacking | 3 | paired | -0.00346 | -0.00226 |
| 2 | threshold | 3 | paired | -0.09090 | -0.04953 |
| 2 | top_k | 3 | paired | -0.06914 | -0.01980 |
| 4 | backward_elimination | 9 | paired | -0.06452 | -0.02077 |
| 4 | best_party | 9 | paired | -0.08711 | -0.04888 |
| 4 | cost_aware | 9 | paired | -0.08711 | -0.04888 |
| 4 | diversity_selection | 9 | paired | -0.06452 | -0.02077 |
| 4 | dynamic_selection | 9 | paired | -0.06555 | -0.02327 |
| 4 | equal_weights | 9 | paired | -0.06452 | -0.02077 |
| 4 | exhaustive_selection | 9 | paired | -0.06452 | -0.02077 |
| 4 | forward_selection | 9 | paired | -0.06452 | -0.02077 |
| 4 | learned_weights | 9 | paired | -0.08430 | -0.04493 |
| 4 | stacking | 9 | paired | +0.00502 | -0.00137 |
| 4 | threshold | 9 | paired | -0.08711 | -0.04888 |
| 4 | top_k | 9 | paired | -0.06452 | -0.02077 |
| 5 | backward_elimination | 8 | paired | -0.07340 | -0.02384 |
| 5 | best_party | 8 | paired | -0.08791 | -0.05002 |
| 5 | cost_aware | 8 | paired | -0.08791 | -0.05002 |
| 5 | diversity_selection | 8 | paired | -0.07340 | -0.02384 |
| 5 | dynamic_selection | 8 | paired | -0.07905 | -0.02545 |
| 5 | equal_weights | 8 | paired | -0.07340 | -0.02384 |
| 5 | exhaustive_selection | 8 | paired | -0.07340 | -0.02384 |
| 5 | forward_selection | 8 | paired | -0.07340 | -0.02384 |
| 5 | learned_weights | 8 | paired | -0.08540 | -0.04501 |
| 5 | stacking | 8 | paired | -0.00024 | -0.00452 |
| 5 | threshold | 8 | paired | -0.08791 | -0.05002 |
| 5 | top_k | 8 | paired | -0.07340 | -0.02384 |
| 6 | – | 3 | paired | -0.09090 | -0.04953 |
| 7 | – | 8 | paired | -0.08791 | -0.05002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08454 | -0.04412 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.07260 | -0.02376 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00044 | -0.00272 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0102 | 0.0408 | – | – | – |
| 2 | – | – | 9.2650 | – | backward_elimination 0.0526, best_party 0.0255, cost_aware 0.0231, diversity_selection 0.0432, dynamic_selection 0.0441, equal_weights 0.0596, exhaustive_selection 0.0477, forward_selection 0.0505, learned_weights 0.0442, stacking 0.0577, threshold 0.0266, top_k 0.0497 | – | – |
| 3 | – | – | 12.4565 | 0.0422 | – | – | – |
| 4 | – | – | 10.3589 | – | backward_elimination 0.0499, best_party 0.0234, cost_aware 0.0240, diversity_selection 0.0500, dynamic_selection 0.0444, equal_weights 0.0425, exhaustive_selection 0.0440, forward_selection 0.0433, learned_weights 0.0428, stacking 0.0456, threshold 0.0230, top_k 0.0755 | – | – |
| 5 | – | – | 9.8771 | – | backward_elimination 0.0592, best_party 0.0263, cost_aware 0.0264, diversity_selection 0.0496, dynamic_selection 0.0514, equal_weights 0.0475, exhaustive_selection 0.0497, forward_selection 0.0759, learned_weights 0.0879, stacking 0.0717, threshold 0.0290, top_k 0.0577 | – | – |
| 6 | – | – | 0.0082 | 0.0405 | – | – | – |
| 7 | – | – | 0.0063 | 0.0298 | – | – | – |
| 8 | – | – | 13.4578 | 0.0594 | – | – | – |
| 9 | – | – | 15.0753 | 0.0455 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
