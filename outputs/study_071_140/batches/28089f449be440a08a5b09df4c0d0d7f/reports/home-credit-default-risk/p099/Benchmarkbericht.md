# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47938 | 0.91929 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47938 | 0.91929 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47938 | 0.91929 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50366 | 0.91805 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47938 | 0.91929 |
| 3 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48278 | 0.91932 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51216 | 0.91844 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48609 | 0.91924 |
| 6 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48194 | 0.91919 |
| 7 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48291 | 0.91911 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51063 | 0.91796 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48633 | 0.91883 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00318 | -0.00018 |
| 2 | – | 7 | paired | -0.00085 | -0.00021 |
| 3 | backward_elimination | 9 | paired | -0.00832 | -0.00031 |
| 3 | best_party | 9 | paired | -0.00832 | -0.00031 |
| 3 | cost_aware | 9 | paired | -0.00832 | -0.00031 |
| 3 | diversity_selection | 9 | paired | -0.00832 | -0.00031 |
| 3 | dynamic_selection | 9 | paired | -0.01089 | -0.00021 |
| 3 | equal_weights | 9 | paired | -0.01089 | -0.00021 |
| 3 | exhaustive_selection | 9 | paired | -0.00832 | -0.00031 |
| 3 | forward_selection | 9 | paired | -0.00832 | -0.00031 |
| 3 | learned_weights | 9 | paired | -0.01089 | -0.00021 |
| 3 | stacking | 9 | paired | +0.01339 | -0.00145 |
| 3 | threshold | 9 | paired | -0.01089 | -0.00021 |
| 3 | top_k | 9 | paired | -0.00832 | -0.00031 |
| 5 | backward_elimination | 4 | paired | -0.00318 | -0.00018 |
| 5 | best_party | 4 | paired | -0.00318 | -0.00018 |
| 5 | cost_aware | 4 | paired | -0.00318 | -0.00018 |
| 5 | diversity_selection | 4 | paired | -0.00318 | -0.00018 |
| 5 | dynamic_selection | 4 | paired | -0.01030 | -0.00015 |
| 5 | equal_weights | 4 | paired | -0.01030 | -0.00015 |
| 5 | exhaustive_selection | 4 | paired | -0.00318 | -0.00018 |
| 5 | forward_selection | 4 | paired | -0.00318 | -0.00018 |
| 5 | learned_weights | 4 | paired | -0.00649 | -0.00010 |
| 5 | stacking | 4 | paired | +0.02289 | -0.00098 |
| 5 | threshold | 4 | paired | -0.01030 | -0.00015 |
| 5 | top_k | 4 | paired | -0.00318 | -0.00018 |
| 6 | – | 9 | paired | -0.00832 | -0.00031 |
| 8 | backward_elimination | 7 | paired | -0.00085 | -0.00021 |
| 8 | best_party | 7 | paired | -0.00085 | -0.00021 |
| 8 | cost_aware | 7 | paired | -0.00085 | -0.00021 |
| 8 | diversity_selection | 7 | paired | -0.00085 | -0.00021 |
| 8 | dynamic_selection | 7 | paired | -0.00822 | +0.00023 |
| 8 | equal_weights | 7 | paired | -0.00801 | +0.00024 |
| 8 | exhaustive_selection | 7 | paired | -0.00085 | -0.00021 |
| 8 | forward_selection | 7 | paired | -0.00085 | -0.00021 |
| 8 | learned_weights | 7 | paired | -0.00428 | +0.00007 |
| 8 | stacking | 7 | paired | +0.02345 | -0.00109 |
| 8 | threshold | 7 | paired | -0.00801 | +0.00024 |
| 8 | top_k | 7 | paired | -0.00085 | -0.00021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00973 | -0.00004 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01991 | -0.00117 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | -0.00008 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00973 | -0.00004 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00980 | -0.00004 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00412 | -0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0281 | 0.2835 | – | – | – |
| 2 | – | – | 0.0578 | 0.2801 | – | – | – |
| 3 | – | – | 55.5454 | – | backward_elimination 0.2161, best_party 0.2111, cost_aware 0.2077, diversity_selection 0.2323, dynamic_selection 0.4057, equal_weights 0.3889, exhaustive_selection 0.2041, forward_selection 0.2096, learned_weights 0.3891, stacking 0.3898, threshold 0.4028, top_k 0.2064 | – | – |
| 4 | – | – | 70.1270 | 0.2850 | – | – | – |
| 5 | – | – | 54.8436 | – | backward_elimination 0.2080, best_party 0.2231, cost_aware 0.1944, diversity_selection 0.1985, dynamic_selection 0.3888, equal_weights 0.3771, exhaustive_selection 0.1881, forward_selection 0.1950, learned_weights 0.3899, stacking 0.3980, threshold 0.3856, top_k 0.1966 | – | – |
| 6 | – | – | 0.0301 | 0.3067 | – | – | – |
| 7 | – | – | 78.7591 | 0.3356 | – | – | – |
| 8 | – | – | 47.7918 | – | backward_elimination 0.1994, best_party 0.1934, cost_aware 0.1984, diversity_selection 0.1960, dynamic_selection 0.3811, equal_weights 0.3796, exhaustive_selection 0.1945, forward_selection 0.1950, learned_weights 0.3858, stacking 0.3726, threshold 0.3799, top_k 0.2271 | – | – |
| 9 | – | – | 80.7507 | 0.3643 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
