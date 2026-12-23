# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48615 | 0.91940 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51155 | 0.91830 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 2 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48810 | 0.91940 |
| 3 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48718 | 0.91955 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51296 | 0.91861 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 5 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 6 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48854 | 0.91955 |
| 7 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48157 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50219 | 0.91799 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48351 | 0.91914 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00217 | -0.00010 |
| 1 | best_party | 9 | paired | -0.00217 | -0.00010 |
| 1 | cost_aware | 9 | paired | -0.00217 | -0.00010 |
| 1 | diversity_selection | 9 | paired | -0.00217 | -0.00010 |
| 1 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 1 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | exhaustive_selection | 9 | paired | -0.00217 | -0.00010 |
| 1 | forward_selection | 9 | paired | -0.00217 | -0.00010 |
| 1 | learned_weights | 9 | paired | -0.00411 | -0.00010 |
| 1 | stacking | 9 | paired | +0.02128 | -0.00120 |
| 1 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 1 | top_k | 9 | paired | -0.00217 | -0.00010 |
| 2 | – | 9 | paired | -0.00217 | -0.00010 |
| 3 | – | 7 | paired | -0.00368 | +0.00010 |
| 4 | backward_elimination | 5 | paired | -0.00072 | +0.00013 |
| 4 | best_party | 5 | paired | -0.00072 | +0.00013 |
| 4 | cost_aware | 5 | paired | -0.00072 | +0.00013 |
| 4 | diversity_selection | 5 | paired | -0.00072 | +0.00013 |
| 4 | dynamic_selection | 5 | paired | -0.01030 | -0.00015 |
| 4 | equal_weights | 5 | paired | -0.01030 | -0.00015 |
| 4 | exhaustive_selection | 5 | paired | -0.00072 | +0.00013 |
| 4 | forward_selection | 5 | paired | -0.00072 | +0.00013 |
| 4 | learned_weights | 5 | paired | -0.00209 | +0.00013 |
| 4 | stacking | 5 | paired | +0.02369 | -0.00081 |
| 4 | threshold | 5 | paired | -0.01030 | -0.00015 |
| 4 | top_k | 5 | paired | -0.00072 | +0.00013 |
| 6 | – | 5 | paired | -0.00072 | +0.00013 |
| 8 | backward_elimination | 7 | paired | -0.00368 | +0.00010 |
| 8 | best_party | 7 | paired | -0.00368 | +0.00010 |
| 8 | cost_aware | 7 | paired | -0.00368 | +0.00010 |
| 8 | diversity_selection | 7 | paired | -0.00368 | +0.00010 |
| 8 | dynamic_selection | 7 | paired | -0.00822 | +0.00023 |
| 8 | equal_weights | 7 | paired | -0.00822 | +0.00023 |
| 8 | exhaustive_selection | 7 | paired | -0.00368 | +0.00010 |
| 8 | forward_selection | 7 | paired | -0.00368 | +0.00010 |
| 8 | learned_weights | 7 | paired | -0.00562 | +0.00023 |
| 8 | stacking | 7 | paired | +0.01500 | -0.00106 |
| 8 | threshold | 7 | paired | -0.00822 | +0.00023 |
| 8 | top_k | 7 | paired | -0.00368 | +0.00010 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00394 | +0.00009 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01999 | -0.00102 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | +0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.7532 | – | backward_elimination 0.1261, best_party 0.1075, cost_aware 0.0984, diversity_selection 0.1021, dynamic_selection 0.5835, equal_weights 0.5407, exhaustive_selection 0.1189, forward_selection 0.1074, learned_weights 0.5906, stacking 0.5520, threshold 0.5401, top_k 0.0996 | – | – |
| 2 | – | – | 0.0155 | 0.1711 | – | – | – |
| 3 | – | – | 0.0175 | 0.1599 | – | – | – |
| 4 | – | – | 22.2861 | – | backward_elimination 0.0956, best_party 0.0945, cost_aware 0.0946, diversity_selection 0.0942, dynamic_selection 0.5097, equal_weights 0.5102, exhaustive_selection 0.0973, forward_selection 0.1160, learned_weights 0.5416, stacking 0.5317, threshold 0.5185, top_k 0.1049 | – | – |
| 5 | – | – | 68.9510 | 0.3759 | – | – | – |
| 6 | – | – | 0.0176 | 0.1957 | – | – | – |
| 7 | – | – | 78.9114 | 0.4658 | – | – | – |
| 8 | – | – | 17.7041 | – | backward_elimination 0.0718, best_party 0.0781, cost_aware 0.0799, diversity_selection 0.0812, dynamic_selection 0.5837, equal_weights 0.5693, exhaustive_selection 0.0815, forward_selection 0.0956, learned_weights 0.5969, stacking 0.5054, threshold 0.5819, top_k 0.0808 | – | – |
| 9 | – | – | 80.6011 | 0.3685 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
