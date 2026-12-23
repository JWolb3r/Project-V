# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59746 | 0.73368 |
| 1 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58294 | 0.70750 |
| 1 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58294 | 0.70750 |
| 1 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59746 | 0.73368 |
| 1 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59180 | 0.73206 |
| 1 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59746 | 0.73368 |
| 1 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59746 | 0.73368 |
| 1 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59746 | 0.73368 |
| 1 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58545 | 0.71251 |
| 1 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67061 | 0.75299 |
| 1 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58294 | 0.70750 |
| 1 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59746 | 0.73368 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57520 | 0.70580 |
| 4 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 5 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59780 | 0.73392 |
| 5 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57520 | 0.70580 |
| 5 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57520 | 0.70580 |
| 5 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59780 | 0.73392 |
| 5 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59677 | 0.73142 |
| 5 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59780 | 0.73392 |
| 5 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59780 | 0.73392 |
| 5 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59780 | 0.73392 |
| 5 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57802 | 0.70976 |
| 5 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66734 | 0.75331 |
| 5 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57520 | 0.70580 |
| 5 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59780 | 0.73392 |
| 6 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57338 | 0.70265 |
| 7 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58294 | 0.70750 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59514 | 0.73239 |
| 9 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57338 | 0.70265 |
| 9 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57338 | 0.70265 |
| 9 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59514 | 0.73239 |
| 9 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59107 | 0.72964 |
| 9 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59514 | 0.73239 |
| 9 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59514 | 0.73239 |
| 9 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59514 | 0.73239 |
| 9 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58036 | 0.70976 |
| 9 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66082 | 0.74992 |
| 9 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57338 | 0.70265 |
| 9 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59514 | 0.73239 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.07340 | -0.02384 |
| 1 | best_party | 4 | paired | -0.08791 | -0.05002 |
| 1 | cost_aware | 4 | paired | -0.08791 | -0.05002 |
| 1 | diversity_selection | 4 | paired | -0.07340 | -0.02384 |
| 1 | dynamic_selection | 4 | paired | -0.07905 | -0.02545 |
| 1 | equal_weights | 4 | paired | -0.07340 | -0.02384 |
| 1 | exhaustive_selection | 4 | paired | -0.07340 | -0.02384 |
| 1 | forward_selection | 4 | paired | -0.07340 | -0.02384 |
| 1 | learned_weights | 4 | paired | -0.08540 | -0.04501 |
| 1 | stacking | 4 | paired | -0.00024 | -0.00452 |
| 1 | threshold | 4 | paired | -0.08791 | -0.05002 |
| 1 | top_k | 4 | paired | -0.07340 | -0.02384 |
| 3 | – | 8 | paired | -0.08711 | -0.04888 |
| 5 | backward_elimination | 8 | paired | -0.06452 | -0.02077 |
| 5 | best_party | 8 | paired | -0.08711 | -0.04888 |
| 5 | cost_aware | 8 | paired | -0.08711 | -0.04888 |
| 5 | diversity_selection | 8 | paired | -0.06452 | -0.02077 |
| 5 | dynamic_selection | 8 | paired | -0.06555 | -0.02327 |
| 5 | equal_weights | 8 | paired | -0.06452 | -0.02077 |
| 5 | exhaustive_selection | 8 | paired | -0.06452 | -0.02077 |
| 5 | forward_selection | 8 | paired | -0.06452 | -0.02077 |
| 5 | learned_weights | 8 | paired | -0.08430 | -0.04493 |
| 5 | stacking | 8 | paired | +0.00502 | -0.00137 |
| 5 | threshold | 8 | paired | -0.08711 | -0.04888 |
| 5 | top_k | 8 | paired | -0.06452 | -0.02077 |
| 6 | – | 2 | paired | -0.09090 | -0.04953 |
| 7 | – | 4 | paired | -0.08791 | -0.05002 |
| 9 | backward_elimination | 2 | paired | -0.06914 | -0.01980 |
| 9 | best_party | 2 | paired | -0.09090 | -0.04953 |
| 9 | cost_aware | 2 | paired | -0.09090 | -0.04953 |
| 9 | diversity_selection | 2 | paired | -0.06914 | -0.01980 |
| 9 | dynamic_selection | 2 | paired | -0.07321 | -0.02254 |
| 9 | equal_weights | 2 | paired | -0.06914 | -0.01980 |
| 9 | exhaustive_selection | 2 | paired | -0.06914 | -0.01980 |
| 9 | forward_selection | 2 | paired | -0.06914 | -0.01980 |
| 9 | learned_weights | 2 | paired | -0.08392 | -0.04242 |
| 9 | stacking | 2 | paired | -0.00346 | -0.00226 |
| 9 | threshold | 2 | paired | -0.09090 | -0.04953 |
| 9 | top_k | 2 | paired | -0.06914 | -0.01980 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00044 | -0.00272 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08454 | -0.04412 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.07260 | -0.02376 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08864 | -0.04948 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06902 | -0.02147 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.5669 | – | backward_elimination 0.0402, best_party 0.0230, cost_aware 0.0210, diversity_selection 0.0394, dynamic_selection 0.0406, equal_weights 0.0395, exhaustive_selection 0.0550, forward_selection 0.0418, learned_weights 0.0415, stacking 0.0881, threshold 0.0252, top_k 0.0455 | – | – |
| 2 | – | – | 12.5333 | 0.0403 | – | – | – |
| 3 | – | – | 0.0073 | 0.0296 | – | – | – |
| 4 | – | – | 13.0445 | 0.0507 | – | – | – |
| 5 | – | – | 10.5475 | – | backward_elimination 0.0526, best_party 0.0274, cost_aware 0.0265, diversity_selection 0.0706, dynamic_selection 0.0686, equal_weights 0.0507, exhaustive_selection 0.0550, forward_selection 0.0488, learned_weights 0.0485, stacking 0.0435, threshold 0.0221, top_k 0.0587 | – | – |
| 6 | – | – | 0.0065 | 0.0306 | – | – | – |
| 7 | – | – | 0.0070 | 0.0323 | – | – | – |
| 8 | – | – | 15.2717 | 0.0456 | – | – | – |
| 9 | – | – | 9.5565 | – | backward_elimination 0.0432, best_party 0.0230, cost_aware 0.0248, diversity_selection 0.0461, dynamic_selection 0.0767, equal_weights 0.0519, exhaustive_selection 0.0648, forward_selection 0.0489, learned_weights 0.0525, stacking 0.0499, threshold 0.0261, top_k 0.0560 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
