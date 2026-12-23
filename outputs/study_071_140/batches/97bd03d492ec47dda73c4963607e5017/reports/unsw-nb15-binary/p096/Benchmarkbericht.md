# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82227 | 0.83216 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87821 | 0.88869 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87821 | 0.88869 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87821 | 0.88869 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87478 | 0.88517 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87924 | 0.88981 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87478 | 0.88517 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87821 | 0.88869 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87821 | 0.88869 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87985 | 0.89019 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87724 | 0.88752 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87478 | 0.88517 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87821 | 0.88869 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82516 | 0.83553 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82909 | 0.84027 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86957 | 0.87997 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87839 | 0.88968 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87839 | 0.88968 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86957 | 0.87997 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87443 | 0.88506 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86957 | 0.87997 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86957 | 0.87997 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86957 | 0.87997 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87567 | 0.88647 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87189 | 0.88233 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86957 | 0.87997 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86957 | 0.87997 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87162 | 0.88202 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87638 | 0.88772 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87638 | 0.88772 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87162 | 0.88202 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87611 | 0.88678 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87162 | 0.88202 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87162 | 0.88202 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87162 | 0.88202 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87616 | 0.88694 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87343 | 0.88391 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87162 | 0.88202 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87162 | 0.88202 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.04357 | -0.04298 |
| 3 | backward_elimination | 4 | paired | +0.01220 | +0.01349 |
| 3 | best_party | 4 | paired | +0.01220 | +0.01349 |
| 3 | cost_aware | 4 | paired | +0.01220 | +0.01349 |
| 3 | diversity_selection | 4 | paired | +0.00877 | +0.00998 |
| 3 | dynamic_selection | 4 | paired | +0.01323 | +0.01462 |
| 3 | equal_weights | 4 | paired | +0.00877 | +0.00998 |
| 3 | exhaustive_selection | 4 | paired | +0.01220 | +0.01349 |
| 3 | forward_selection | 4 | paired | +0.01220 | +0.01349 |
| 3 | learned_weights | 4 | paired | +0.01384 | +0.01499 |
| 3 | stacking | 4 | paired | +0.01123 | +0.01233 |
| 3 | threshold | 4 | paired | +0.00877 | +0.00998 |
| 3 | top_k | 4 | paired | +0.01220 | +0.01349 |
| 5 | – | 2 | paired | -0.04102 | -0.03987 |
| 7 | – | 4 | paired | -0.03692 | -0.03493 |
| 8 | backward_elimination | 2 | paired | +0.00339 | +0.00457 |
| 8 | best_party | 2 | paired | +0.01221 | +0.01429 |
| 8 | cost_aware | 2 | paired | +0.01221 | +0.01429 |
| 8 | diversity_selection | 2 | paired | +0.00339 | +0.00457 |
| 8 | dynamic_selection | 2 | paired | +0.00825 | +0.00967 |
| 8 | equal_weights | 2 | paired | +0.00339 | +0.00457 |
| 8 | exhaustive_selection | 2 | paired | +0.00339 | +0.00457 |
| 8 | forward_selection | 2 | paired | +0.00339 | +0.00457 |
| 8 | learned_weights | 2 | paired | +0.00949 | +0.01108 |
| 8 | stacking | 2 | paired | +0.00571 | +0.00694 |
| 8 | threshold | 2 | paired | +0.00339 | +0.00457 |
| 8 | top_k | 2 | paired | +0.00339 | +0.00457 |
| 9 | backward_elimination | 6 | paired | +0.00578 | +0.00688 |
| 9 | best_party | 6 | paired | +0.01054 | +0.01258 |
| 9 | cost_aware | 6 | paired | +0.01054 | +0.01258 |
| 9 | diversity_selection | 6 | paired | +0.00578 | +0.00688 |
| 9 | dynamic_selection | 6 | paired | +0.01027 | +0.01164 |
| 9 | equal_weights | 6 | paired | +0.00578 | +0.00688 |
| 9 | exhaustive_selection | 6 | paired | +0.00578 | +0.00688 |
| 9 | forward_selection | 6 | paired | +0.00578 | +0.00688 |
| 9 | learned_weights | 6 | paired | +0.01032 | +0.01180 |
| 9 | stacking | 6 | paired | +0.00759 | +0.00877 |
| 9 | threshold | 6 | paired | +0.00578 | +0.00688 |
| 9 | top_k | 6 | paired | +0.00578 | +0.00688 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01165 | +0.01345 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00712 | +0.00832 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00598 | +0.00714 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00712 | +0.00832 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00598 | +0.00714 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04050 | -0.03926 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00712 | +0.00832 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00712 | +0.00832 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00598 | +0.00714 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01058 | +0.01198 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00818 | +0.00935 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01122 | +0.01262 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01165 | +0.01345 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0082 | 0.3003 | – | – | – |
| 2 | – | – | 6.9886 | 0.3617 | – | – | – |
| 3 | – | – | 3.8389 | – | backward_elimination 0.1750, best_party 0.1550, cost_aware 0.1521, diversity_selection 0.3932, dynamic_selection 0.3848, equal_weights 0.3907, exhaustive_selection 0.1746, forward_selection 0.2083, learned_weights 0.4487, stacking 0.4299, threshold 0.3986, top_k 0.1667 | – | – |
| 4 | – | – | 4.5712 | 0.4167 | – | – | – |
| 5 | – | – | 0.0100 | 0.3209 | – | – | – |
| 6 | – | – | 10.9273 | 0.3738 | – | – | – |
| 7 | – | – | 0.0074 | 0.2717 | – | – | – |
| 8 | – | – | 2.8859 | – | backward_elimination 0.4217, best_party 0.1714, cost_aware 0.1629, diversity_selection 0.3972, dynamic_selection 0.4345, equal_weights 0.4913, exhaustive_selection 0.4579, forward_selection 0.4447, learned_weights 0.4842, stacking 0.4330, threshold 0.4012, top_k 0.4186 | – | – |
| 9 | – | – | 2.2184 | – | backward_elimination 0.5189, best_party 0.1487, cost_aware 0.1564, diversity_selection 0.4048, dynamic_selection 0.4147, equal_weights 0.4296, exhaustive_selection 0.4101, forward_selection 0.4055, learned_weights 0.4063, stacking 0.4713, threshold 0.4078, top_k 0.3667 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
