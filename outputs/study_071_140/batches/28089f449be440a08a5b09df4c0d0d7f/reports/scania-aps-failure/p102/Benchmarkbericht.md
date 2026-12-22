# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81303 | 0.98638 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80977 | 0.98600 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80977 | 0.98600 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81303 | 0.98638 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80321 | 0.98606 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81706 | 0.98662 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81303 | 0.98638 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81303 | 0.98638 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81535 | 0.98650 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82564 | 0.98694 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81706 | 0.98662 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81303 | 0.98638 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81809 | 0.98687 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83516 | 0.98775 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84059 | 0.98800 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84752 | 0.98838 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83516 | 0.98775 |
| 2 | scania-aps-failure | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 3 | scania-aps-failure | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84999 | 0.98844 |
| 4 | scania-aps-failure | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82787 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 6 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 7 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82787 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82787 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82787 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83565 | 0.98769 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81091 | 0.98656 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81641 | 0.98669 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82787 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82787 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82901 | 0.98738 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83119 | 0.98731 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81641 | 0.98669 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82787 | 0.98719 |
| 9 | scania-aps-failure | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81535 | 0.98650 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.02776 | -0.00181 |
| 1 | best_party | 7 | paired | -0.03103 | -0.00219 |
| 1 | cost_aware | 7 | paired | -0.03103 | -0.00219 |
| 1 | diversity_selection | 7 | paired | -0.02776 | -0.00181 |
| 1 | dynamic_selection | 7 | paired | -0.03758 | -0.00213 |
| 1 | equal_weights | 7 | paired | -0.02373 | -0.00156 |
| 1 | exhaustive_selection | 7 | paired | -0.02776 | -0.00181 |
| 1 | forward_selection | 7 | paired | -0.02776 | -0.00181 |
| 1 | learned_weights | 7 | paired | -0.02544 | -0.00169 |
| 1 | stacking | 7 | paired | -0.01515 | -0.00125 |
| 1 | threshold | 7 | paired | -0.02373 | -0.00156 |
| 1 | top_k | 7 | paired | -0.02776 | -0.00181 |
| 2 | backward_elimination | 6 | paired | +0.00442 | +0.00006 |
| 2 | best_party | 6 | paired | +0.00442 | +0.00006 |
| 2 | cost_aware | 6 | paired | +0.00442 | +0.00006 |
| 2 | diversity_selection | 6 | paired | +0.00442 | +0.00006 |
| 2 | dynamic_selection | 6 | paired | -0.02749 | -0.00150 |
| 2 | equal_weights | 6 | paired | -0.01041 | -0.00062 |
| 2 | exhaustive_selection | 6 | paired | +0.00442 | +0.00006 |
| 2 | forward_selection | 6 | paired | +0.00442 | +0.00006 |
| 2 | learned_weights | 6 | paired | -0.00498 | -0.00038 |
| 2 | stacking | 6 | paired | +0.00195 | +0.00000 |
| 2 | threshold | 6 | paired | -0.01041 | -0.00062 |
| 2 | top_k | 6 | paired | +0.00442 | +0.00006 |
| 3 | – | 6 | paired | +0.00442 | +0.00006 |
| 4 | – | 5 | paired | -0.02016 | -0.00156 |
| 8 | backward_elimination | 5 | paired | -0.02015 | -0.00150 |
| 8 | best_party | 5 | paired | -0.02015 | -0.00150 |
| 8 | cost_aware | 5 | paired | -0.02015 | -0.00150 |
| 8 | diversity_selection | 5 | paired | -0.01237 | -0.00100 |
| 8 | dynamic_selection | 5 | paired | -0.03711 | -0.00213 |
| 8 | equal_weights | 5 | paired | -0.03162 | -0.00200 |
| 8 | exhaustive_selection | 5 | paired | -0.02015 | -0.00150 |
| 8 | forward_selection | 5 | paired | -0.02015 | -0.00150 |
| 8 | learned_weights | 5 | paired | -0.01901 | -0.00131 |
| 8 | stacking | 5 | paired | -0.01684 | -0.00138 |
| 8 | threshold | 5 | paired | -0.03162 | -0.00200 |
| 8 | top_k | 5 | paired | -0.02015 | -0.00150 |
| 9 | – | 7 | paired | -0.02544 | -0.00169 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02192 | -0.00140 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02192 | -0.00140 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01648 | -0.00113 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01450 | -0.00108 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01001 | -0.00087 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01450 | -0.00108 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01190 | -0.00092 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01559 | -0.00121 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01372 | -0.00106 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03406 | -0.00192 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01450 | -0.00108 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01559 | -0.00121 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01450 | -0.00108 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.0112 | – | backward_elimination 0.0454, best_party 0.0224, cost_aware 0.0234, diversity_selection 0.0824, dynamic_selection 0.0792, equal_weights 0.0699, exhaustive_selection 0.0455, forward_selection 0.0498, learned_weights 0.0694, stacking 0.0688, threshold 0.0694, top_k 0.0459 | – | – |
| 2 | – | – | 3.6655 | – | backward_elimination 0.0242, best_party 0.0238, cost_aware 0.0235, diversity_selection 0.0230, dynamic_selection 0.0702, equal_weights 0.0669, exhaustive_selection 0.0227, forward_selection 0.0216, learned_weights 0.0652, stacking 0.0697, threshold 0.0675, top_k 0.0225 | – | – |
| 3 | – | – | 0.0089 | 0.0372 | – | – | – |
| 4 | – | – | 0.0079 | 0.0352 | – | – | – |
| 5 | – | – | 46.9016 | 0.0746 | – | – | – |
| 6 | – | – | 44.7146 | 0.0748 | – | – | – |
| 7 | – | – | 44.0028 | 0.0710 | – | – | – |
| 8 | – | – | 2.9396 | – | backward_elimination 0.0239, best_party 0.0229, cost_aware 0.0231, diversity_selection 0.0449, dynamic_selection 0.0686, equal_weights 0.0678, exhaustive_selection 0.0237, forward_selection 0.0229, learned_weights 0.0674, stacking 0.0844, threshold 0.0714, top_k 0.0238 | – | – |
| 9 | – | – | 0.0081 | 0.0332 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
