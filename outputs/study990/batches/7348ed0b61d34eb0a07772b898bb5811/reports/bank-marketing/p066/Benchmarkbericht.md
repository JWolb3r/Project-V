# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57822 | 0.88522 |
| 3 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 4 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 6 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52416 | 0.88621 |
| 6 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57460 | 0.89052 |
| 6 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57161 | 0.89008 |
| 6 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62282 | 0.89218 |
| 6 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59754 | 0.89085 |
| 7 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |
| 8 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 8 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 8 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 8 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 8 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.53758 | 0.88897 |
| 8 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57984 | 0.89251 |
| 8 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 8 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 8 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57835 | 0.89229 |
| 8 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62190 | 0.89185 |
| 8 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57984 | 0.89251 |
| 8 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.89097 |
| 9 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |
| 9 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |
| 9 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |
| 9 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |
| 9 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52742 | 0.88754 |
| 9 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57901 | 0.89174 |
| 9 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |
| 9 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |
| 9 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57827 | 0.89163 |
| 9 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62231 | 0.89296 |
| 9 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57901 | 0.89174 |
| 9 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89207 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.04295 | -0.00962 |
| 4 | – | 7 | paired | -0.00550 | -0.00044 |
| 5 | – | 3 | paired | -0.01070 | -0.00111 |
| 6 | backward_elimination | 7 | paired | -0.00550 | -0.00044 |
| 6 | best_party | 7 | paired | -0.00550 | -0.00044 |
| 6 | cost_aware | 7 | paired | -0.00550 | -0.00044 |
| 6 | diversity_selection | 7 | paired | -0.00550 | -0.00044 |
| 6 | dynamic_selection | 7 | paired | -0.07888 | -0.00509 |
| 6 | equal_weights | 7 | paired | -0.02844 | -0.00077 |
| 6 | exhaustive_selection | 7 | paired | -0.00550 | -0.00044 |
| 6 | forward_selection | 7 | paired | -0.00550 | -0.00044 |
| 6 | learned_weights | 7 | paired | -0.03143 | -0.00122 |
| 6 | stacking | 7 | paired | +0.01978 | +0.00088 |
| 6 | threshold | 7 | paired | -0.00550 | -0.00044 |
| 6 | top_k | 7 | paired | -0.00550 | -0.00044 |
| 8 | backward_elimination | 3 | paired | -0.01070 | -0.00111 |
| 8 | best_party | 3 | paired | -0.01070 | -0.00111 |
| 8 | cost_aware | 3 | paired | -0.01070 | -0.00111 |
| 8 | diversity_selection | 3 | paired | -0.01070 | -0.00111 |
| 8 | dynamic_selection | 3 | paired | -0.06910 | -0.00310 |
| 8 | equal_weights | 3 | paired | -0.02684 | +0.00044 |
| 8 | exhaustive_selection | 3 | paired | -0.01070 | -0.00111 |
| 8 | forward_selection | 3 | paired | -0.01070 | -0.00111 |
| 8 | learned_weights | 3 | paired | -0.02833 | +0.00022 |
| 8 | stacking | 3 | paired | +0.01522 | -0.00022 |
| 8 | threshold | 3 | paired | -0.02684 | +0.00044 |
| 8 | top_k | 3 | paired | -0.01070 | -0.00111 |
| 9 | backward_elimination | 1 | paired | -0.01288 | -0.00276 |
| 9 | best_party | 1 | paired | -0.01288 | -0.00276 |
| 9 | cost_aware | 1 | paired | -0.01288 | -0.00276 |
| 9 | diversity_selection | 1 | paired | -0.01288 | -0.00276 |
| 9 | dynamic_selection | 1 | paired | -0.09375 | -0.00730 |
| 9 | equal_weights | 1 | paired | -0.04216 | -0.00310 |
| 9 | exhaustive_selection | 1 | paired | -0.01288 | -0.00276 |
| 9 | forward_selection | 1 | paired | -0.01288 | -0.00276 |
| 9 | learned_weights | 1 | paired | -0.04290 | -0.00321 |
| 9 | stacking | 1 | paired | +0.00114 | -0.00188 |
| 9 | threshold | 1 | paired | -0.04216 | -0.00310 |
| 9 | top_k | 1 | paired | -0.01288 | -0.00276 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00144 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01205 | -0.00041 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01972 | -0.00372 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02483 | -0.00103 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00144 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00144 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08058 | -0.00516 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00144 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03248 | -0.00114 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00144 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00144 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00969 | -0.00144 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03422 | -0.00140 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2926 | 0.1722 | – | – | – |
| 2 | – | – | 0.1031 | 0.1396 | – | 995328 | – |
| 3 | – | – | 2.3780 | 0.1710 | – | – | – |
| 4 | – | – | 0.1950 | 0.1657 | – | 790528 | – |
| 5 | – | – | 0.1084 | 0.1441 | – | 2129920 | – |
| 6 | – | – | 3.2950 | – | backward_elimination 0.1571, best_party 0.1611, cost_aware 0.1806, diversity_selection 0.1667, dynamic_selection 0.3175, equal_weights 0.2507, exhaustive_selection 0.1613, forward_selection 0.1763, learned_weights 0.2774, stacking 0.2702, threshold 0.1750, top_k 0.1641 | 5427200 | – |
| 7 | – | – | 2.2259 | 0.1693 | – | – | – |
| 8 | – | – | 3.8926 | – | backward_elimination 0.1199, best_party 0.1266, cost_aware 0.1190, diversity_selection 0.1200, dynamic_selection 0.3115, equal_weights 0.2602, exhaustive_selection 0.1268, forward_selection 0.1310, learned_weights 0.2285, stacking 0.2446, threshold 0.2354, top_k 0.1328 | 6021120 | – |
| 9 | – | – | 3.4670 | – | backward_elimination 0.1284, best_party 0.1166, cost_aware 0.1085, diversity_selection 0.1246, dynamic_selection 0.2406, equal_weights 0.2505, exhaustive_selection 0.1128, forward_selection 0.1083, learned_weights 0.2109, stacking 0.2131, threshold 0.2107, top_k 0.1114 | 6664192 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
