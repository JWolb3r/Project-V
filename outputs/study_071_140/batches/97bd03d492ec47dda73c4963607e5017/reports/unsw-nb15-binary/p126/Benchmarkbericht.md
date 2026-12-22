# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89627 | 0.90437 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89724 | 0.90535 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89627 | 0.90437 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89633 | 0.90439 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89627 | 0.90437 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89183 | 0.89985 |
| 4 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89155 | 0.89960 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90286 | 0.91130 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89446 | 0.90264 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89446 | 0.90264 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89446 | 0.90264 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.90790 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90085 | 0.90890 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.90790 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89446 | 0.90264 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89446 | 0.90264 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89469 | 0.90286 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.90080 | 0.90889 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.90790 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89446 | 0.90264 |
| 8 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89705 | 0.90502 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89155 | 0.89960 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89155 | 0.89960 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89705 | 0.90502 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89829 | 0.90627 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89705 | 0.90502 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89705 | 0.90502 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89705 | 0.90502 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89155 | 0.89960 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89912 | 0.90711 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89705 | 0.90502 |
| 9 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.89705 | 0.90502 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.00188 | +0.00168 |
| 3 | backward_elimination | 8 | paired | +0.00188 | +0.00168 |
| 3 | best_party | 8 | paired | +0.00188 | +0.00168 |
| 3 | cost_aware | 8 | paired | +0.00188 | +0.00168 |
| 3 | diversity_selection | 8 | paired | +0.00633 | +0.00621 |
| 3 | dynamic_selection | 8 | paired | +0.00730 | +0.00719 |
| 3 | equal_weights | 8 | paired | +0.00633 | +0.00621 |
| 3 | exhaustive_selection | 8 | paired | +0.00188 | +0.00168 |
| 3 | forward_selection | 8 | paired | +0.00188 | +0.00168 |
| 3 | learned_weights | 8 | paired | +0.00188 | +0.00168 |
| 3 | stacking | 8 | paired | +0.00638 | +0.00622 |
| 3 | threshold | 8 | paired | +0.00633 | +0.00621 |
| 3 | top_k | 8 | paired | +0.00188 | +0.00168 |
| 4 | – | 2 | paired | +0.00073 | +0.00063 |
| 6 | – | 5 | paired | +0.01257 | +0.01280 |
| 7 | backward_elimination | 5 | paired | +0.00418 | +0.00414 |
| 7 | best_party | 5 | paired | +0.00418 | +0.00414 |
| 7 | cost_aware | 5 | paired | +0.00418 | +0.00414 |
| 7 | diversity_selection | 5 | paired | +0.00959 | +0.00940 |
| 7 | dynamic_selection | 5 | paired | +0.01056 | +0.01040 |
| 7 | equal_weights | 5 | paired | +0.00959 | +0.00940 |
| 7 | exhaustive_selection | 5 | paired | +0.00418 | +0.00414 |
| 7 | forward_selection | 5 | paired | +0.00418 | +0.00414 |
| 7 | learned_weights | 5 | paired | +0.00441 | +0.00437 |
| 7 | stacking | 5 | paired | +0.01051 | +0.01040 |
| 7 | threshold | 5 | paired | +0.00959 | +0.00940 |
| 7 | top_k | 5 | paired | +0.00418 | +0.00414 |
| 9 | backward_elimination | 2 | paired | +0.00623 | +0.00606 |
| 9 | best_party | 2 | paired | +0.00073 | +0.00063 |
| 9 | cost_aware | 2 | paired | +0.00073 | +0.00063 |
| 9 | diversity_selection | 2 | paired | +0.00623 | +0.00606 |
| 9 | dynamic_selection | 2 | paired | +0.00747 | +0.00731 |
| 9 | equal_weights | 2 | paired | +0.00623 | +0.00606 |
| 9 | exhaustive_selection | 2 | paired | +0.00623 | +0.00606 |
| 9 | forward_selection | 2 | paired | +0.00623 | +0.00606 |
| 9 | learned_weights | 2 | paired | +0.00073 | +0.00063 |
| 9 | stacking | 2 | paired | +0.00830 | +0.00815 |
| 9 | threshold | 2 | paired | +0.00623 | +0.00606 |
| 9 | top_k | 2 | paired | +0.00623 | +0.00606 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00738 | +0.00722 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00840 | +0.00826 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00410 | +0.00396 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00844 | +0.00830 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00234 | +0.00223 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00410 | +0.00396 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00506 | +0.00504 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00738 | +0.00722 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00226 | +0.00215 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00410 | +0.00396 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00738 | +0.00722 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00226 | +0.00215 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00410 | +0.00396 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0099 | 0.4309 | – | – | – |
| 2 | – | – | 2.2638 | 0.5236 | – | – | – |
| 3 | – | – | 2.2332 | – | backward_elimination 0.4313, best_party 0.3953, cost_aware 0.3956, diversity_selection 0.6883, dynamic_selection 0.6916, equal_weights 0.6912, exhaustive_selection 0.3878, forward_selection 0.3769, learned_weights 0.6833, stacking 0.6992, threshold 0.7208, top_k 0.3936 | – | – |
| 4 | – | – | 0.0088 | 0.4276 | – | – | – |
| 5 | – | – | 2.2527 | 0.5204 | – | – | – |
| 6 | – | – | 0.0101 | 0.4285 | – | – | – |
| 7 | – | – | 2.1977 | – | backward_elimination 0.3131, best_party 0.2941, cost_aware 0.3051, diversity_selection 0.7179, dynamic_selection 0.7021, equal_weights 0.6987, exhaustive_selection 0.2792, forward_selection 0.3053, learned_weights 0.6848, stacking 0.7038, threshold 0.6718, top_k 0.2974 | – | – |
| 8 | – | – | 2.3135 | 0.5681 | – | – | – |
| 9 | – | – | 2.2091 | – | backward_elimination 0.6968, best_party 0.3975, cost_aware 0.4023, diversity_selection 0.6786, dynamic_selection 0.6914, equal_weights 0.6761, exhaustive_selection 0.6685, forward_selection 0.6770, learned_weights 0.6744, stacking 0.6846, threshold 0.6641, top_k 0.6766 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
