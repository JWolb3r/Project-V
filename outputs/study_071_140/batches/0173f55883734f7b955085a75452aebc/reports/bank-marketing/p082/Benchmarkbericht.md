# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.54076 | 0.88234 |
| 2 | bank-marketing | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60789 | 0.89085 |
| 2 | bank-marketing | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60789 | 0.89085 |
| 2 | bank-marketing | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60789 | 0.89085 |
| 2 | bank-marketing | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60789 | 0.89085 |
| 2 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46984 | 0.88289 |
| 2 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60789 | 0.89085 |
| 2 | bank-marketing | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60789 | 0.89085 |
| 2 | bank-marketing | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49597 | 0.88533 |
| 2 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61681 | 0.89097 |
| 2 | bank-marketing | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57835 | 0.89229 |
| 2 | bank-marketing | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60789 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 4 | bank-marketing | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 5 | bank-marketing | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 5 | bank-marketing | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 5 | bank-marketing | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 5 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47470 | 0.88356 |
| 5 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 5 | bank-marketing | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 5 | bank-marketing | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52339 | 0.88732 |
| 5 | bank-marketing | random_forest | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61183 | 0.89108 |
| 5 | bank-marketing | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56260 | 0.89019 |
| 5 | bank-marketing | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 6 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 7 | bank-marketing | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51491 | 0.88278 |
| 8 | bank-marketing | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46991 | 0.88311 |
| 8 | bank-marketing | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47662 | 0.88378 |
| 8 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57869 | 0.89085 |
| 8 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61841 | 0.89185 |
| 8 | bank-marketing | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.06713 | -0.00984 |
| 2 | backward_elimination | 6 | paired | +0.00740 | +0.00033 |
| 2 | best_party | 6 | paired | +0.00740 | +0.00033 |
| 2 | cost_aware | 6 | paired | +0.00740 | +0.00033 |
| 2 | diversity_selection | 6 | paired | +0.00740 | +0.00033 |
| 2 | dynamic_selection | 6 | paired | -0.13156 | -0.00752 |
| 2 | equal_weights | 6 | paired | -0.13065 | -0.00763 |
| 2 | exhaustive_selection | 6 | paired | +0.00740 | +0.00033 |
| 2 | forward_selection | 6 | paired | +0.00740 | +0.00033 |
| 2 | learned_weights | 6 | paired | -0.10452 | -0.00520 |
| 2 | stacking | 6 | paired | +0.01632 | +0.00044 |
| 2 | threshold | 6 | paired | -0.02214 | +0.00177 |
| 2 | top_k | 6 | paired | +0.00740 | +0.00033 |
| 4 | – | 6 | paired | -0.13156 | -0.00752 |
| 5 | backward_elimination | 3 | paired | -0.00902 | -0.00066 |
| 5 | best_party | 3 | paired | -0.00902 | -0.00066 |
| 5 | cost_aware | 3 | paired | -0.00902 | -0.00066 |
| 5 | diversity_selection | 3 | paired | -0.00902 | -0.00066 |
| 5 | dynamic_selection | 3 | paired | -0.13896 | -0.00918 |
| 5 | equal_weights | 3 | paired | -0.13319 | -0.00863 |
| 5 | exhaustive_selection | 3 | paired | -0.00902 | -0.00066 |
| 5 | forward_selection | 3 | paired | -0.00902 | -0.00066 |
| 5 | learned_weights | 3 | paired | -0.08450 | -0.00487 |
| 5 | stacking | 3 | paired | +0.00394 | -0.00111 |
| 5 | threshold | 3 | paired | -0.04529 | -0.00199 |
| 5 | top_k | 3 | paired | -0.00902 | -0.00066 |
| 7 | – | 9 | paired | -0.10495 | -0.01183 |
| 8 | backward_elimination | 9 | paired | -0.00022 | -0.00299 |
| 8 | best_party | 9 | paired | -0.00022 | -0.00299 |
| 8 | cost_aware | 9 | paired | -0.00022 | -0.00299 |
| 8 | diversity_selection | 9 | paired | -0.00022 | -0.00299 |
| 8 | dynamic_selection | 9 | paired | -0.14995 | -0.01150 |
| 8 | equal_weights | 9 | paired | -0.14324 | -0.01084 |
| 8 | exhaustive_selection | 9 | paired | -0.00022 | -0.00299 |
| 8 | forward_selection | 9 | paired | -0.00022 | -0.00299 |
| 8 | learned_weights | 9 | paired | -0.04117 | -0.00376 |
| 8 | stacking | 9 | paired | -0.00145 | -0.00276 |
| 8 | threshold | 9 | paired | -0.00022 | -0.00299 |
| 8 | top_k | 9 | paired | -0.00022 | -0.00299 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00061 | -0.00111 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02255 | -0.00107 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00061 | -0.00111 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13569 | -0.00903 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07673 | -0.00461 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00061 | -0.00111 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00061 | -0.00111 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10121 | -0.00973 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00061 | -0.00111 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00627 | -0.00114 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00061 | -0.00111 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14016 | -0.00940 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00061 | -0.00111 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0162 | 0.0476 | – | – | – |
| 2 | – | – | 2.4144 | – | backward_elimination 0.0218, best_party 0.0208, cost_aware 0.0214, diversity_selection 0.0206, dynamic_selection 0.1999, equal_weights 0.1946, exhaustive_selection 0.0209, forward_selection 0.0205, learned_weights 0.1987, stacking 0.1956, threshold 0.0720, top_k 0.0211 | – | – |
| 3 | – | – | 1.0127 | 0.0604 | – | – | – |
| 4 | – | – | 0.0116 | 0.0423 | – | – | – |
| 5 | – | – | 2.9385 | – | backward_elimination 0.0401, best_party 0.0388, cost_aware 0.0394, diversity_selection 0.0409, dynamic_selection 0.2254, equal_weights 0.2390, exhaustive_selection 0.0383, forward_selection 0.0383, learned_weights 0.2301, stacking 0.2268, threshold 0.0767, top_k 0.0389 | – | – |
| 6 | – | – | 1.0465 | 0.0655 | – | – | – |
| 7 | – | – | 0.0234 | 0.0571 | – | – | – |
| 8 | – | – | 2.6503 | – | backward_elimination 0.0417, best_party 0.0425, cost_aware 0.0409, diversity_selection 0.0406, dynamic_selection 0.2050, equal_weights 0.2053, exhaustive_selection 0.0414, forward_selection 0.0418, learned_weights 0.2208, stacking 0.1976, threshold 0.0423, top_k 0.0410 | – | – |
| 9 | – | – | 0.9985 | 0.0597 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
