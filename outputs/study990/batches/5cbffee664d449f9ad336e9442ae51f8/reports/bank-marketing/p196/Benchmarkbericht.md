# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59744 | 0.88455 |
| 2 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59744 | 0.88455 |
| 2 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59744 | 0.88455 |
| 2 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59744 | 0.88455 |
| 2 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50847 | 0.88522 |
| 2 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55291 | 0.88776 |
| 2 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59744 | 0.88455 |
| 2 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59744 | 0.88455 |
| 2 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55212 | 0.88765 |
| 2 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56568 | 0.88798 |
| 2 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55291 | 0.88776 |
| 2 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59744 | 0.88455 |
| 3 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 3 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 3 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 3 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 3 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51279 | 0.88566 |
| 3 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56251 | 0.88942 |
| 3 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 3 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 3 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56251 | 0.88942 |
| 3 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56980 | 0.89019 |
| 3 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56251 | 0.88942 |
| 3 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 4 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 5 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58928 | 0.88444 |
| 6 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 7 | bank-marketing | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59819 | 0.88289 |
| 7 | bank-marketing | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58138 | 0.87582 |
| 7 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58138 | 0.87582 |
| 7 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58138 | 0.87582 |
| 7 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52726 | 0.88732 |
| 7 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56482 | 0.88842 |
| 7 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58138 | 0.87582 |
| 7 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58138 | 0.87582 |
| 7 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56482 | 0.88842 |
| 7 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56814 | 0.88853 |
| 7 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56482 | 0.88842 |
| 7 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58138 | 0.87582 |
| 8 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58177 | 0.87725 |
| 9 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57564 | 0.87537 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01739 | -0.00033 |
| 2 | best_party | 1 | paired | -0.01739 | -0.00033 |
| 2 | cost_aware | 1 | paired | -0.01739 | -0.00033 |
| 2 | diversity_selection | 1 | paired | -0.01739 | -0.00033 |
| 2 | dynamic_selection | 1 | paired | -0.10636 | +0.00033 |
| 2 | equal_weights | 1 | paired | -0.06193 | +0.00288 |
| 2 | exhaustive_selection | 1 | paired | -0.01739 | -0.00033 |
| 2 | forward_selection | 1 | paired | -0.01739 | -0.00033 |
| 2 | learned_weights | 1 | paired | -0.06271 | +0.00276 |
| 2 | stacking | 1 | paired | -0.04915 | +0.00310 |
| 2 | threshold | 1 | paired | -0.06193 | +0.00288 |
| 2 | top_k | 1 | paired | -0.01739 | -0.00033 |
| 3 | backward_elimination | 6 | paired | -0.02463 | -0.00210 |
| 3 | best_party | 6 | paired | -0.02463 | -0.00210 |
| 3 | cost_aware | 6 | paired | -0.02463 | -0.00210 |
| 3 | diversity_selection | 6 | paired | -0.02463 | -0.00210 |
| 3 | dynamic_selection | 6 | paired | -0.10112 | -0.00088 |
| 3 | equal_weights | 6 | paired | -0.05140 | +0.00288 |
| 3 | exhaustive_selection | 6 | paired | -0.02463 | -0.00210 |
| 3 | forward_selection | 6 | paired | -0.02463 | -0.00210 |
| 3 | learned_weights | 6 | paired | -0.05140 | +0.00288 |
| 3 | stacking | 6 | paired | -0.04411 | +0.00365 |
| 3 | threshold | 6 | paired | -0.05140 | +0.00288 |
| 3 | top_k | 6 | paired | -0.02463 | -0.00210 |
| 5 | – | 6 | paired | -0.02463 | -0.00210 |
| 7 | backward_elimination | 4 | paired | -0.02821 | -0.00420 |
| 7 | best_party | 4 | paired | -0.04502 | -0.01128 |
| 7 | cost_aware | 4 | paired | -0.04502 | -0.01128 |
| 7 | diversity_selection | 4 | paired | -0.04502 | -0.01128 |
| 7 | dynamic_selection | 4 | paired | -0.09914 | +0.00022 |
| 7 | equal_weights | 4 | paired | -0.06157 | +0.00133 |
| 7 | exhaustive_selection | 4 | paired | -0.04502 | -0.01128 |
| 7 | forward_selection | 4 | paired | -0.04502 | -0.01128 |
| 7 | learned_weights | 4 | paired | -0.06157 | +0.00133 |
| 7 | stacking | 4 | paired | -0.05825 | +0.00144 |
| 7 | threshold | 4 | paired | -0.06157 | +0.00133 |
| 7 | top_k | 4 | paired | -0.04502 | -0.01128 |
| 8 | – | 4 | paired | -0.04462 | -0.00984 |
| 9 | – | 1 | paired | -0.03920 | -0.00951 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02901 | -0.00457 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02901 | -0.00457 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05830 | +0.00236 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03615 | -0.00715 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02901 | -0.00457 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02901 | -0.00457 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10220 | -0.00011 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05830 | +0.00236 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02901 | -0.00457 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02341 | -0.00221 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05856 | +0.00232 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02901 | -0.00457 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05050 | +0.00273 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2036 | 1.6437 | – | – | – |
| 2 | – | – | 0.3093 | – | backward_elimination 0.2369, best_party 0.2842, cost_aware 0.2879, diversity_selection 0.3100, dynamic_selection 2.3262, equal_weights 2.1009, exhaustive_selection 0.2684, forward_selection 0.2834, learned_weights 2.2285, stacking 2.0502, threshold 2.0782, top_k 0.2838 | 5500928 | – |
| 3 | – | – | 0.2497 | – | backward_elimination 0.9295, best_party 0.9697, cost_aware 0.7734, diversity_selection 0.9589, dynamic_selection 2.5046, equal_weights 2.4624, exhaustive_selection 0.8985, forward_selection 0.8375, learned_weights 2.6656, stacking 2.4056, threshold 2.6646, top_k 0.9863 | 5500928 | – |
| 4 | – | – | 0.1461 | 1.3944 | – | – | – |
| 5 | – | – | 0.0257 | 0.8780 | – | 581632 | – |
| 6 | – | – | 0.1349 | 1.2515 | – | – | – |
| 7 | – | – | 0.3234 | – | backward_elimination 0.1655, best_party 1.1028, cost_aware 0.8408, diversity_selection 0.7414, dynamic_selection 2.3354, equal_weights 1.8361, exhaustive_selection 0.8110, forward_selection 0.8168, learned_weights 2.3547, stacking 2.0618, threshold 1.9957, top_k 1.0995 | 6074368 | – |
| 8 | – | – | 0.0345 | 1.0933 | – | 32768 | – |
| 9 | – | – | 0.0278 | 0.9823 | – | 417792 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
