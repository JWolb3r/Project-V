# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80406 | 0.81330 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90064 | 0.91706 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83304 | 0.84478 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83304 | 0.84478 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79068 | 0.79905 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77957 | 0.78752 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83304 | 0.84478 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83304 | 0.84478 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76602 | 0.77348 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82074 | 0.83057 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80406 | 0.81330 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80406 | 0.81330 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80526 | 0.81573 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.73615 | 0.74109 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.73615 | 0.74109 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79405 | 0.80366 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78201 | 0.79120 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.75936 | 0.76610 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80526 | 0.81573 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79405 | 0.80366 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83796 | 0.85257 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83527 | 0.84773 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.75936 | 0.76610 |
| 3 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76375 | 0.77105 |
| 4 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66969 | 0.69493 |
| 5 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.74258 | 0.74810 |
| 8 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66684 | 0.68984 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81107 | 0.82209 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82424 | 0.84051 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83395 | 0.84855 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81107 | 0.82209 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79660 | 0.80639 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76817 | 0.77539 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81107 | 0.82209 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81107 | 0.82209 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82657 | 0.84268 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83271 | 0.84759 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78003 | 0.78824 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81107 | 0.82209 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.06178 | -0.06184 |
| 1 | best_party | 6 | paired | +0.03480 | +0.04192 |
| 1 | cost_aware | 6 | paired | -0.03280 | -0.03036 |
| 1 | diversity_selection | 6 | paired | -0.03280 | -0.03036 |
| 1 | dynamic_selection | 6 | paired | -0.07516 | -0.07609 |
| 1 | equal_weights | 6 | paired | -0.08627 | -0.08762 |
| 1 | exhaustive_selection | 6 | paired | -0.03280 | -0.03036 |
| 1 | forward_selection | 6 | paired | -0.03280 | -0.03036 |
| 1 | learned_weights | 6 | paired | -0.09982 | -0.10166 |
| 1 | stacking | 6 | paired | -0.04511 | -0.04457 |
| 1 | threshold | 6 | paired | -0.06178 | -0.06184 |
| 1 | top_k | 6 | paired | -0.06178 | -0.06184 |
| 3 | backward_elimination | 5 | paired | -0.06075 | -0.05946 |
| 3 | best_party | 5 | paired | -0.12986 | -0.13410 |
| 3 | cost_aware | 5 | paired | -0.12986 | -0.13410 |
| 3 | diversity_selection | 5 | paired | -0.07196 | -0.07153 |
| 3 | dynamic_selection | 5 | paired | -0.08400 | -0.08400 |
| 3 | equal_weights | 5 | paired | -0.10665 | -0.10909 |
| 3 | exhaustive_selection | 5 | paired | -0.06075 | -0.05946 |
| 3 | forward_selection | 5 | paired | -0.07196 | -0.07153 |
| 3 | learned_weights | 5 | paired | -0.02805 | -0.02262 |
| 3 | stacking | 5 | paired | -0.03074 | -0.02747 |
| 3 | threshold | 5 | paired | -0.10665 | -0.10909 |
| 3 | top_k | 5 | paired | -0.10226 | -0.10414 |
| 4 | – | 6 | paired | -0.19615 | -0.18021 |
| 7 | – | 2 | paired | -0.12360 | -0.12729 |
| 8 | – | 5 | paired | -0.19916 | -0.18535 |
| 9 | backward_elimination | 2 | paired | -0.05510 | -0.05330 |
| 9 | best_party | 2 | paired | -0.04194 | -0.03489 |
| 9 | cost_aware | 2 | paired | -0.03223 | -0.02684 |
| 9 | diversity_selection | 2 | paired | -0.05510 | -0.05330 |
| 9 | dynamic_selection | 2 | paired | -0.06958 | -0.06900 |
| 9 | equal_weights | 2 | paired | -0.09801 | -0.10001 |
| 9 | exhaustive_selection | 2 | paired | -0.05510 | -0.05330 |
| 9 | forward_selection | 2 | paired | -0.05510 | -0.05330 |
| 9 | learned_weights | 2 | paired | -0.03961 | -0.03271 |
| 9 | stacking | 2 | paired | -0.03347 | -0.02780 |
| 9 | threshold | 2 | paired | -0.08615 | -0.08715 |
| 9 | top_k | 2 | paired | -0.05510 | -0.05330 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05583 | -0.05233 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07305 | -0.07309 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17297 | -0.16428 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09698 | -0.09891 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03644 | -0.03328 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05329 | -0.05173 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05921 | -0.05820 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04955 | -0.04771 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08486 | -0.08603 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06496 | -0.06377 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07625 | -0.07636 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05329 | -0.05173 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04567 | -0.04236 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5941 | – | backward_elimination 0.6038, best_party 0.1250, cost_aware 0.2238, diversity_selection 0.2303, dynamic_selection 0.7275, equal_weights 0.6331, exhaustive_selection 0.2382, forward_selection 0.2491, learned_weights 0.5948, stacking 0.6243, threshold 0.5658, top_k 0.5662 | – | – |
| 2 | – | – | 7.5415 | 0.4572 | – | – | – |
| 3 | – | – | 2.6283 | – | backward_elimination 0.2395, best_party 0.1330, cost_aware 0.1324, diversity_selection 0.3230, dynamic_selection 0.6387, equal_weights 0.6358, exhaustive_selection 0.2189, forward_selection 0.3407, learned_weights 0.7289, stacking 0.6920, threshold 0.7017, top_k 0.6348 | – | – |
| 4 | – | – | 0.0111 | 0.1475 | – | – | – |
| 5 | – | – | 5.8670 | 0.4847 | – | – | – |
| 6 | – | – | 16.1306 | 0.5017 | – | – | – |
| 7 | – | – | 0.0071 | 0.1657 | – | – | – |
| 8 | – | – | 0.0086 | 0.1405 | – | – | – |
| 9 | – | – | 2.6755 | – | backward_elimination 0.4103, best_party 0.0912, cost_aware 0.2128, diversity_selection 0.3568, dynamic_selection 0.6929, equal_weights 0.6818, exhaustive_selection 0.3720, forward_selection 0.4087, learned_weights 0.8179, stacking 0.6680, threshold 0.5521, top_k 0.3268 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
