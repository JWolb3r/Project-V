# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69975 | 0.99900 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52565 | 0.99872 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77864 | 0.99919 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 1 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77618 | 0.99903 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53815 | 0.99874 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68453 | 0.99898 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71851 | 0.99905 |
| 3 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77618 | 0.99903 |
| 4 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.64101 | 0.99884 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57377 | 0.99879 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60685 | 0.99884 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81801 | 0.99930 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81801 | 0.99930 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81232 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79342 | 0.99909 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.17512 | -0.00047 |
| 1 | best_party | 5 | paired | -0.08145 | -0.00039 |
| 1 | cost_aware | 5 | paired | -0.08145 | -0.00039 |
| 1 | diversity_selection | 5 | paired | -0.08145 | -0.00039 |
| 1 | dynamic_selection | 5 | paired | -0.37520 | -0.00079 |
| 1 | equal_weights | 5 | paired | -0.34921 | -0.00075 |
| 1 | exhaustive_selection | 5 | paired | -0.08145 | -0.00039 |
| 1 | forward_selection | 5 | paired | -0.08145 | -0.00039 |
| 1 | learned_weights | 5 | paired | -0.09622 | -0.00028 |
| 1 | stacking | 5 | paired | -0.04170 | -0.00014 |
| 1 | threshold | 5 | paired | -0.10323 | -0.00030 |
| 1 | top_k | 5 | paired | -0.08145 | -0.00039 |
| 3 | backward_elimination | 2 | paired | -0.06950 | -0.00021 |
| 3 | best_party | 2 | paired | -0.09869 | -0.00044 |
| 3 | cost_aware | 2 | paired | -0.06950 | -0.00021 |
| 3 | diversity_selection | 2 | paired | -0.06950 | -0.00021 |
| 3 | dynamic_selection | 2 | paired | -0.33672 | -0.00074 |
| 3 | equal_weights | 2 | paired | -0.19034 | -0.00049 |
| 3 | exhaustive_selection | 2 | paired | -0.06950 | -0.00021 |
| 3 | forward_selection | 2 | paired | -0.06950 | -0.00021 |
| 3 | learned_weights | 2 | paired | -0.11037 | -0.00032 |
| 3 | stacking | 2 | paired | -0.06596 | -0.00021 |
| 3 | threshold | 2 | paired | -0.15636 | -0.00042 |
| 3 | top_k | 2 | paired | -0.09869 | -0.00044 |
| 4 | – | 9 | paired | -0.06255 | -0.00021 |
| 6 | – | 2 | paired | -0.23385 | -0.00063 |
| 7 | backward_elimination | 9 | paired | -0.06255 | -0.00021 |
| 7 | best_party | 9 | paired | -0.06255 | -0.00021 |
| 7 | cost_aware | 9 | paired | -0.06255 | -0.00021 |
| 7 | diversity_selection | 9 | paired | -0.06255 | -0.00021 |
| 7 | dynamic_selection | 9 | paired | -0.30110 | -0.00068 |
| 7 | equal_weights | 9 | paired | -0.26802 | -0.00063 |
| 7 | exhaustive_selection | 9 | paired | -0.06255 | -0.00021 |
| 7 | forward_selection | 9 | paired | -0.06255 | -0.00021 |
| 7 | learned_weights | 9 | paired | -0.05686 | -0.00018 |
| 7 | stacking | 9 | paired | -0.05686 | -0.00018 |
| 7 | threshold | 9 | paired | -0.06950 | -0.00021 |
| 7 | top_k | 9 | paired | -0.06255 | -0.00021 |
| 8 | – | 5 | paired | -0.08145 | -0.00039 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26919 | -0.00063 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33767 | -0.00074 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12595 | -0.00041 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10969 | -0.00031 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08090 | -0.00035 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05484 | -0.00018 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08782 | -0.00026 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07117 | -0.00027 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08090 | -0.00035 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10239 | -0.00030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3275 | – | backward_elimination 0.0339, best_party 0.0316, cost_aware 0.0304, diversity_selection 0.0317, dynamic_selection 0.1790, equal_weights 0.1504, exhaustive_selection 0.0302, forward_selection 0.0297, learned_weights 0.1439, stacking 0.1451, threshold 0.0857, top_k 0.0301 | – | – |
| 2 | – | – | 1.1941 | 0.0919 | – | – | – |
| 3 | – | – | 3.2978 | – | backward_elimination 0.0661, best_party 0.0301, cost_aware 0.0607, diversity_selection 0.0615, dynamic_selection 0.1631, equal_weights 0.1476, exhaustive_selection 0.0560, forward_selection 0.0623, learned_weights 0.1524, stacking 0.1524, threshold 0.0629, top_k 0.0320 | – | – |
| 4 | – | – | 0.0128 | 0.0755 | – | – | – |
| 5 | – | – | 1.2331 | 0.0946 | – | – | – |
| 6 | – | – | 0.0115 | 0.0766 | – | – | – |
| 7 | – | – | 3.2841 | – | backward_elimination 0.0341, best_party 0.0311, cost_aware 0.0305, diversity_selection 0.0317, dynamic_selection 0.1679, equal_weights 0.1461, exhaustive_selection 0.0364, forward_selection 0.0301, learned_weights 0.1433, stacking 0.1450, threshold 0.0605, top_k 0.0297 | – | – |
| 8 | – | – | 0.0112 | 0.0779 | – | – | – |
| 9 | – | – | 1.2093 | 0.0900 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
