# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 4 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 5 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81500 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81500 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81500 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81500 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80496 | 0.98656 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81331 | 0.98669 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81500 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81500 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82846 | 0.98744 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83066 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81331 | 0.98669 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.81500 | 0.98687 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.80878 | 0.98669 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82959 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83402 | 0.98762 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83291 | 0.98756 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82959 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82895 | 0.98706 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.77827 | 0.98494 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82392 | 0.98706 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84942 | 0.98838 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.83727 | 0.98775 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82392 | 0.98706 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86039 | 0.98894 |
| 9 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.82562 | 0.98713 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.01907 | -0.00163 |
| 5 | – | 3 | paired | +0.01482 | +0.00056 |
| 6 | backward_elimination | 4 | paired | -0.02579 | -0.00131 |
| 6 | best_party | 4 | paired | -0.02579 | -0.00131 |
| 6 | cost_aware | 4 | paired | -0.02579 | -0.00131 |
| 6 | diversity_selection | 4 | paired | -0.02579 | -0.00131 |
| 6 | dynamic_selection | 4 | paired | -0.03583 | -0.00162 |
| 6 | equal_weights | 4 | paired | -0.02749 | -0.00150 |
| 6 | exhaustive_selection | 4 | paired | -0.02579 | -0.00131 |
| 6 | forward_selection | 4 | paired | -0.02579 | -0.00131 |
| 6 | learned_weights | 4 | paired | -0.01233 | -0.00075 |
| 6 | stacking | 4 | paired | -0.01013 | -0.00081 |
| 6 | threshold | 4 | paired | -0.02749 | -0.00150 |
| 6 | top_k | 4 | paired | -0.02579 | -0.00131 |
| 7 | backward_elimination | 2 | paired | -0.01907 | -0.00163 |
| 7 | best_party | 2 | paired | -0.01907 | -0.00163 |
| 7 | cost_aware | 2 | paired | -0.01907 | -0.00163 |
| 7 | diversity_selection | 2 | paired | -0.01907 | -0.00163 |
| 7 | dynamic_selection | 2 | paired | -0.03924 | -0.00200 |
| 7 | equal_weights | 2 | paired | -0.01843 | -0.00119 |
| 7 | exhaustive_selection | 2 | paired | -0.01907 | -0.00163 |
| 7 | forward_selection | 2 | paired | -0.01907 | -0.00163 |
| 7 | learned_weights | 2 | paired | -0.01401 | -0.00106 |
| 7 | stacking | 2 | paired | -0.01511 | -0.00113 |
| 7 | threshold | 2 | paired | -0.01843 | -0.00119 |
| 7 | top_k | 2 | paired | -0.01907 | -0.00163 |
| 8 | backward_elimination | 3 | paired | +0.01482 | +0.00056 |
| 8 | best_party | 3 | paired | +0.01482 | +0.00056 |
| 8 | cost_aware | 3 | paired | +0.01482 | +0.00056 |
| 8 | diversity_selection | 3 | paired | +0.01482 | +0.00056 |
| 8 | dynamic_selection | 3 | paired | -0.06731 | -0.00344 |
| 8 | equal_weights | 3 | paired | -0.02166 | -0.00131 |
| 8 | exhaustive_selection | 3 | paired | +0.01482 | +0.00056 |
| 8 | forward_selection | 3 | paired | +0.01482 | +0.00056 |
| 8 | learned_weights | 3 | paired | +0.00385 | +0.00000 |
| 8 | stacking | 3 | paired | -0.00830 | -0.00062 |
| 8 | threshold | 3 | paired | -0.02166 | -0.00131 |
| 8 | top_k | 3 | paired | +0.01482 | +0.00056 |
| 9 | – | 4 | paired | -0.01517 | -0.00106 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01001 | -0.00079 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01001 | -0.00079 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02252 | -0.00133 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00750 | -0.00060 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00647 | -0.00071 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02252 | -0.00133 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01001 | -0.00079 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01001 | -0.00079 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01001 | -0.00079 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04746 | -0.00235 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01001 | -0.00079 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01118 | -0.00085 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01001 | -0.00079 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0363 | 0.0553 | – | – | – |
| 2 | – | – | 39.0535 | 0.0618 | – | – | – |
| 3 | – | – | 42.0266 | 0.0678 | – | – | – |
| 4 | – | – | 40.0364 | 0.0660 | – | – | – |
| 5 | – | – | 0.0098 | 0.0404 | – | – | – |
| 6 | – | – | 5.7430 | – | backward_elimination 0.0475, best_party 0.0662, cost_aware 0.0412, diversity_selection 0.0373, dynamic_selection 0.0783, equal_weights 0.0830, exhaustive_selection 0.0378, forward_selection 0.0352, learned_weights 0.0641, stacking 0.0593, threshold 0.0564, top_k 0.0289 | – | – |
| 7 | – | – | 9.7533 | – | backward_elimination 0.0290, best_party 0.0283, cost_aware 0.0287, diversity_selection 0.0287, dynamic_selection 0.0566, equal_weights 0.0561, exhaustive_selection 0.0285, forward_selection 0.0309, learned_weights 0.0584, stacking 0.0570, threshold 0.0716, top_k 0.0286 | – | – |
| 8 | – | – | 24.0042 | – | backward_elimination 0.0295, best_party 0.0286, cost_aware 0.0299, diversity_selection 0.0298, dynamic_selection 0.0661, equal_weights 0.0626, exhaustive_selection 0.0300, forward_selection 0.0296, learned_weights 0.0732, stacking 0.0597, threshold 0.0616, top_k 0.0287 | – | – |
| 9 | – | – | 0.0108 | 0.0461 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
