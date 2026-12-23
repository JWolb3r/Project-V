# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36038 | 0.69139 |
| 3 | unsw-nb15-multiclass | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38080 | 0.70353 |
| 4 | unsw-nb15-multiclass | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30211 | 0.66290 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38065 | 0.71242 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38080 | 0.70353 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38080 | 0.70353 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38065 | 0.71242 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34298 | 0.70290 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38259 | 0.72287 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38065 | 0.71242 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38065 | 0.71242 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38659 | 0.71949 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39308 | 0.73570 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38065 | 0.71242 |
| 5 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38065 | 0.71242 |
| 6 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.37923 | 0.71287 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39363 | 0.72250 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40584 | 0.72301 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40472 | 0.73708 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 7 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.40421 | 0.71651 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38791 | 0.72311 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38316 | 0.71369 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38316 | 0.71369 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38791 | 0.72311 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34046 | 0.69830 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.36708 | 0.71679 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38791 | 0.72311 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38791 | 0.72311 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38227 | 0.72545 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39221 | 0.73784 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38791 | 0.72311 |
| 8 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38791 | 0.72311 |
| 9 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.03091 | -0.02741 |
| 3 | – | 6 | paired | -0.00587 | -0.01530 |
| 4 | – | 9 | paired | -0.08244 | -0.05537 |
| 5 | backward_elimination | 6 | paired | -0.00603 | -0.00642 |
| 5 | best_party | 6 | paired | -0.00587 | -0.01530 |
| 5 | cost_aware | 6 | paired | -0.00587 | -0.01530 |
| 5 | diversity_selection | 6 | paired | -0.00603 | -0.00642 |
| 5 | dynamic_selection | 6 | paired | -0.04369 | -0.01593 |
| 5 | equal_weights | 6 | paired | -0.00408 | +0.00404 |
| 5 | exhaustive_selection | 6 | paired | -0.00603 | -0.00642 |
| 5 | forward_selection | 6 | paired | -0.00603 | -0.00642 |
| 5 | learned_weights | 6 | paired | -0.00008 | +0.00066 |
| 5 | stacking | 6 | paired | +0.00641 | +0.01687 |
| 5 | threshold | 6 | paired | -0.00603 | -0.00642 |
| 5 | top_k | 6 | paired | -0.00603 | -0.00642 |
| 7 | backward_elimination | 1 | paired | +0.01291 | -0.00229 |
| 7 | best_party | 1 | paired | +0.01291 | -0.00229 |
| 7 | cost_aware | 1 | paired | +0.01291 | -0.00229 |
| 7 | diversity_selection | 1 | paired | +0.01291 | -0.00229 |
| 7 | dynamic_selection | 1 | paired | -0.01206 | -0.00593 |
| 7 | equal_weights | 1 | paired | +0.00234 | +0.00370 |
| 7 | exhaustive_selection | 1 | paired | +0.01291 | -0.00229 |
| 7 | forward_selection | 1 | paired | +0.01291 | -0.00229 |
| 7 | learned_weights | 1 | paired | +0.01455 | +0.00421 |
| 7 | stacking | 1 | paired | +0.01343 | +0.01828 |
| 7 | threshold | 1 | paired | +0.01291 | -0.00229 |
| 7 | top_k | 1 | paired | +0.01291 | -0.00229 |
| 8 | backward_elimination | 9 | paired | +0.00336 | +0.00485 |
| 8 | best_party | 9 | paired | -0.00139 | -0.00457 |
| 8 | cost_aware | 9 | paired | -0.00139 | -0.00457 |
| 8 | diversity_selection | 9 | paired | +0.00336 | +0.00485 |
| 8 | dynamic_selection | 9 | paired | -0.04409 | -0.01997 |
| 8 | equal_weights | 9 | paired | -0.01747 | -0.00148 |
| 8 | exhaustive_selection | 9 | paired | +0.00336 | +0.00485 |
| 8 | forward_selection | 9 | paired | +0.00336 | +0.00485 |
| 8 | learned_weights | 9 | paired | -0.00228 | +0.00719 |
| 8 | stacking | 9 | paired | +0.00766 | +0.01957 |
| 8 | threshold | 9 | paired | +0.00336 | +0.00485 |
| 8 | top_k | 9 | paired | +0.00336 | +0.00485 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00342 | -0.00129 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03328 | -0.01394 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00188 | -0.00739 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00188 | -0.00739 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00342 | -0.00129 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00342 | -0.00129 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00342 | -0.00129 |
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00406 | +0.00402 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00342 | -0.00129 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00342 | -0.00129 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03974 | -0.03269 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00917 | +0.01824 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00640 | +0.00209 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7178 | 212.7241 | – | – | – |
| 2 | – | – | 0.0965 | 52.4907 | – | 2662400 | – |
| 3 | – | – | 0.2057 | 13.5212 | – | 3612672 | – |
| 4 | – | – | 0.1711 | 25.9991 | – | 4009984 | – |
| 5 | – | – | 2.0588 | – | backward_elimination 69.9123, best_party 12.9796, cost_aware 10.6479, diversity_selection 75.3503, dynamic_selection 235.4220, equal_weights 239.6638, exhaustive_selection 80.5680, forward_selection 68.6213, learned_weights 244.8406, stacking 237.7864, threshold 70.8346, top_k 66.2191 | 26238976 | – |
| 6 | – | – | 0.7120 | 223.0927 | – | – | – |
| 7 | – | – | 1.8685 | – | backward_elimination 32.0432, best_party 32.5417, cost_aware 32.4161, diversity_selection 31.4573, dynamic_selection 252.7179, equal_weights 212.8768, exhaustive_selection 22.1063, forward_selection 21.9570, learned_weights 208.1744, stacking 250.8166, threshold 30.5087, top_k 29.6218 | 25362432 | – |
| 8 | – | – | 1.8148 | – | backward_elimination 215.6670, best_party 62.1124, cost_aware 63.0380, diversity_selection 221.1978, dynamic_selection 233.7063, equal_weights 237.4796, exhaustive_selection 211.8849, forward_selection 224.6473, learned_weights 233.8838, stacking 243.3669, threshold 210.7154, top_k 178.2570 | 24895488 | – |
| 9 | – | – | 0.6426 | 213.4761 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
