# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39568 | 0.70159 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.34545 | 0.68429 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51448 | 0.71082 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 4 | forest-cover-type | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46854 | 0.69614 |
| 5 | forest-cover-type | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.43569 | 0.70144 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38867 | 0.68979 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44116 | 0.68695 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49901 | 0.71056 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 6 | forest-cover-type | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44076 | 0.68668 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40139 | 0.70818 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31245 | 0.68201 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40574 | 0.70465 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50957 | 0.71607 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 8 | forest-cover-type | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40580 | 0.70441 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02858 | -0.01808 |
| 3 | – | 9 | paired | -0.08894 | -0.01051 |
| 4 | backward_elimination | 2 | paired | -0.02858 | -0.01808 |
| 4 | best_party | 2 | paired | -0.02858 | -0.01808 |
| 4 | cost_aware | 2 | paired | -0.02858 | -0.01808 |
| 4 | diversity_selection | 2 | paired | -0.02858 | -0.01808 |
| 4 | dynamic_selection | 2 | paired | -0.10144 | -0.01262 |
| 4 | equal_weights | 2 | paired | -0.15168 | -0.02992 |
| 4 | exhaustive_selection | 2 | paired | -0.02858 | -0.01808 |
| 4 | forward_selection | 2 | paired | -0.02858 | -0.01808 |
| 4 | learned_weights | 2 | paired | -0.02858 | -0.01808 |
| 4 | stacking | 2 | paired | +0.01736 | -0.00340 |
| 4 | threshold | 2 | paired | -0.02858 | -0.01808 |
| 4 | top_k | 2 | paired | -0.02858 | -0.01808 |
| 5 | – | 7 | paired | -0.06026 | -0.02548 |
| 6 | backward_elimination | 7 | paired | -0.06026 | -0.02548 |
| 6 | best_party | 7 | paired | -0.06026 | -0.02548 |
| 6 | cost_aware | 7 | paired | -0.06026 | -0.02548 |
| 6 | diversity_selection | 7 | paired | -0.06026 | -0.02548 |
| 6 | dynamic_selection | 7 | paired | -0.06533 | -0.01072 |
| 6 | equal_weights | 7 | paired | -0.11236 | -0.02237 |
| 6 | exhaustive_selection | 7 | paired | -0.06026 | -0.02548 |
| 6 | forward_selection | 7 | paired | -0.06026 | -0.02548 |
| 6 | learned_weights | 7 | paired | -0.05986 | -0.02521 |
| 6 | stacking | 7 | paired | -0.00201 | -0.00160 |
| 6 | threshold | 7 | paired | -0.06026 | -0.02548 |
| 6 | top_k | 7 | paired | -0.06026 | -0.02548 |
| 8 | backward_elimination | 9 | paired | -0.08894 | -0.01051 |
| 8 | best_party | 9 | paired | -0.08894 | -0.01051 |
| 8 | cost_aware | 9 | paired | -0.08894 | -0.01051 |
| 8 | diversity_selection | 9 | paired | -0.08894 | -0.01051 |
| 8 | dynamic_selection | 9 | paired | -0.09335 | -0.00673 |
| 8 | equal_weights | 9 | paired | -0.18229 | -0.03290 |
| 8 | exhaustive_selection | 9 | paired | -0.08894 | -0.01051 |
| 8 | forward_selection | 9 | paired | -0.08894 | -0.01051 |
| 8 | learned_weights | 9 | paired | -0.08901 | -0.01026 |
| 8 | stacking | 9 | paired | +0.01482 | +0.00115 |
| 8 | threshold | 9 | paired | -0.08894 | -0.01051 |
| 8 | top_k | 9 | paired | -0.08894 | -0.01051 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.14877 | -0.02840 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08671 | -0.01003 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05915 | -0.01785 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05926 | -0.01802 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01006 | -0.00128 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0267 | 0.1618 | – | – | – |
| 2 | – | – | 100.0109 | 0.1897 | – | – | – |
| 3 | – | – | 0.0265 | 0.1591 | – | – | – |
| 4 | – | – | 53.8044 | – | backward_elimination 0.1057, best_party 0.0943, cost_aware 0.0912, diversity_selection 0.0897, dynamic_selection 0.1747, equal_weights 0.1650, exhaustive_selection 0.0879, forward_selection 0.0983, learned_weights 0.1629, stacking 0.1724, threshold 0.0999, top_k 0.0904 | – | – |
| 5 | – | – | 0.0264 | 0.1668 | – | – | – |
| 6 | – | – | 51.8976 | – | backward_elimination 0.0956, best_party 0.0905, cost_aware 0.0929, diversity_selection 0.0997, dynamic_selection 0.1779, equal_weights 0.1764, exhaustive_selection 0.0973, forward_selection 0.1102, learned_weights 0.1836, stacking 0.1866, threshold 0.0910, top_k 0.0974 | – | – |
| 7 | – | – | 100.3045 | 0.1891 | – | – | – |
| 8 | – | – | 54.1496 | – | backward_elimination 0.1024, best_party 0.0953, cost_aware 0.0995, diversity_selection 0.0860, dynamic_selection 0.1922, equal_weights 0.1905, exhaustive_selection 0.0986, forward_selection 0.0858, learned_weights 0.1817, stacking 0.1852, threshold 0.0869, top_k 0.0918 | – | – |
| 9 | – | – | 103.6954 | 0.1827 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
