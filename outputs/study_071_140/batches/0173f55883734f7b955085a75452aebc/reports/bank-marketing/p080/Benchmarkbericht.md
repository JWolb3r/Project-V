# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47084 | 0.88311 |
| 3 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47726 | 0.88300 |
| 3 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59177 | 0.89130 |
| 3 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60710 | 0.88975 |
| 3 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 3 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60881 | 0.89074 |
| 4 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 5 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47278 | 0.88334 |
| 5 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48031 | 0.88389 |
| 5 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59865 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63269 | 0.89240 |
| 5 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 5 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 6 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 7 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62830 | 0.89229 |
| 8 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 8 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 8 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 8 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 8 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49337 | 0.88533 |
| 8 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50749 | 0.88632 |
| 8 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 8 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 8 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58550 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61612 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 8 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61029 | 0.89196 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00092 | -0.00144 |
| 3 | backward_elimination | 1 | paired | +0.00092 | -0.00144 |
| 3 | best_party | 1 | paired | +0.00092 | -0.00144 |
| 3 | cost_aware | 1 | paired | +0.00092 | -0.00144 |
| 3 | diversity_selection | 1 | paired | +0.00092 | -0.00144 |
| 3 | dynamic_selection | 1 | paired | -0.13705 | -0.00907 |
| 3 | equal_weights | 1 | paired | -0.13063 | -0.00918 |
| 3 | exhaustive_selection | 1 | paired | +0.00092 | -0.00144 |
| 3 | forward_selection | 1 | paired | +0.00092 | -0.00144 |
| 3 | learned_weights | 1 | paired | -0.01612 | -0.00088 |
| 3 | stacking | 1 | paired | -0.00079 | -0.00243 |
| 3 | threshold | 1 | paired | +0.00092 | -0.00144 |
| 3 | top_k | 1 | paired | +0.00092 | -0.00144 |
| 5 | backward_elimination | 9 | paired | +0.00844 | -0.00232 |
| 5 | best_party | 9 | paired | +0.00844 | -0.00232 |
| 5 | cost_aware | 9 | paired | +0.00844 | -0.00232 |
| 5 | diversity_selection | 9 | paired | +0.00844 | -0.00232 |
| 5 | dynamic_selection | 9 | paired | -0.14708 | -0.01128 |
| 5 | equal_weights | 9 | paired | -0.13955 | -0.01073 |
| 5 | exhaustive_selection | 9 | paired | +0.00844 | -0.00232 |
| 5 | forward_selection | 9 | paired | +0.00844 | -0.00232 |
| 5 | learned_weights | 9 | paired | -0.02121 | -0.00232 |
| 5 | stacking | 9 | paired | +0.01283 | -0.00221 |
| 5 | threshold | 9 | paired | +0.00844 | -0.00232 |
| 5 | top_k | 9 | paired | +0.00844 | -0.00232 |
| 6 | – | 4 | paired | +0.00980 | +0.00144 |
| 7 | – | 9 | paired | +0.00844 | -0.00232 |
| 8 | backward_elimination | 4 | paired | +0.00980 | +0.00144 |
| 8 | best_party | 4 | paired | +0.00980 | +0.00144 |
| 8 | cost_aware | 4 | paired | +0.00980 | +0.00144 |
| 8 | diversity_selection | 4 | paired | +0.00980 | +0.00144 |
| 8 | dynamic_selection | 4 | paired | -0.10712 | -0.00520 |
| 8 | equal_weights | 4 | paired | -0.09300 | -0.00420 |
| 8 | exhaustive_selection | 4 | paired | +0.00980 | +0.00144 |
| 8 | forward_selection | 4 | paired | +0.00980 | +0.00144 |
| 8 | learned_weights | 4 | paired | -0.01499 | -0.00011 |
| 8 | stacking | 4 | paired | +0.01564 | -0.00011 |
| 8 | threshold | 4 | paired | +0.00980 | +0.00144 |
| 8 | top_k | 4 | paired | +0.00980 | +0.00144 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.13042 | -0.00851 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12106 | -0.00804 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00923 | -0.00159 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00639 | -0.00077 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01744 | -0.00111 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9916 | 0.0609 | – | – | – |
| 2 | – | – | 0.0155 | 0.0459 | – | – | – |
| 3 | – | – | 1.9162 | – | backward_elimination 0.0440, best_party 0.0438, cost_aware 0.0425, diversity_selection 0.0420, dynamic_selection 0.1531, equal_weights 0.1531, exhaustive_selection 0.0445, forward_selection 0.0437, learned_weights 0.1559, stacking 0.1554, threshold 0.0433, top_k 0.0427 | – | – |
| 4 | – | – | 1.0274 | 0.0643 | – | – | – |
| 5 | – | – | 2.0769 | – | backward_elimination 0.0382, best_party 0.0381, cost_aware 0.0372, diversity_selection 0.0375, dynamic_selection 0.1510, equal_weights 0.1513, exhaustive_selection 0.0378, forward_selection 0.0382, learned_weights 0.1633, stacking 0.1504, threshold 0.0382, top_k 0.0371 | – | – |
| 6 | – | – | 0.0163 | 0.0496 | – | – | – |
| 7 | – | – | 0.0155 | 0.0410 | – | – | – |
| 8 | – | – | 2.0567 | – | backward_elimination 0.0457, best_party 0.0458, cost_aware 0.0451, diversity_selection 0.0448, dynamic_selection 0.1424, equal_weights 0.1426, exhaustive_selection 0.0459, forward_selection 0.0453, learned_weights 0.1430, stacking 0.1437, threshold 0.0473, top_k 0.0474 | – | – |
| 9 | – | – | 1.0545 | 0.0618 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
