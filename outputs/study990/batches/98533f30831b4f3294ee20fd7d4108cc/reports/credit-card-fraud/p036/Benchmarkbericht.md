# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54116 | 0.97939 |
| 2 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56976 | 0.99063 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55067 | 0.98532 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 4 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57100 | 0.99061 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54702 | 0.98199 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56377 | 0.98643 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54702 | 0.98199 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54162 | 0.98425 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54162 | 0.98425 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55429 | 0.98806 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54361 | 0.98431 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 7 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54612 | 0.98481 |
| 8 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56401 | 0.98648 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00068 | +0.00030 |
| 3 | backward_elimination | 2 | paired | +0.00564 | +0.00572 |
| 3 | best_party | 2 | paired | +0.00564 | +0.00572 |
| 3 | cost_aware | 2 | paired | +0.00564 | +0.00572 |
| 3 | diversity_selection | 2 | paired | +0.00564 | +0.00572 |
| 3 | dynamic_selection | 2 | paired | +0.02928 | +0.01153 |
| 3 | equal_weights | 2 | paired | +0.00625 | +0.00279 |
| 3 | exhaustive_selection | 2 | paired | +0.00564 | +0.00572 |
| 3 | forward_selection | 2 | paired | +0.00564 | +0.00572 |
| 3 | learned_weights | 2 | paired | +0.01019 | +0.00623 |
| 3 | stacking | 2 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 2 | paired | +0.00625 | +0.00279 |
| 3 | top_k | 2 | paired | +0.00564 | +0.00572 |
| 5 | backward_elimination | 9 | paired | +0.02353 | +0.00739 |
| 5 | best_party | 9 | paired | +0.02353 | +0.00739 |
| 5 | cost_aware | 9 | paired | +0.02353 | +0.00739 |
| 5 | diversity_selection | 9 | paired | +0.02353 | +0.00739 |
| 5 | dynamic_selection | 9 | paired | +0.03053 | +0.01152 |
| 5 | equal_weights | 9 | paired | +0.00655 | +0.00290 |
| 5 | exhaustive_selection | 9 | paired | +0.02353 | +0.00739 |
| 5 | forward_selection | 9 | paired | +0.02353 | +0.00739 |
| 5 | learned_weights | 9 | paired | +0.02329 | +0.00734 |
| 5 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 9 | paired | +0.00655 | +0.00290 |
| 5 | top_k | 9 | paired | +0.02353 | +0.00739 |
| 6 | backward_elimination | 4 | paired | +0.00625 | +0.00279 |
| 6 | best_party | 4 | paired | +0.00114 | +0.00516 |
| 6 | cost_aware | 4 | paired | +0.00114 | +0.00516 |
| 6 | diversity_selection | 4 | paired | +0.00625 | +0.00279 |
| 6 | dynamic_selection | 4 | paired | +0.01381 | +0.00897 |
| 6 | equal_weights | 4 | paired | +0.00625 | +0.00279 |
| 6 | exhaustive_selection | 4 | paired | +0.00625 | +0.00279 |
| 6 | forward_selection | 4 | paired | +0.00625 | +0.00279 |
| 6 | learned_weights | 4 | paired | +0.00313 | +0.00521 |
| 6 | stacking | 4 | paired | -0.04081 | +0.01959 |
| 6 | threshold | 4 | paired | +0.00625 | +0.00279 |
| 6 | top_k | 4 | paired | +0.00625 | +0.00279 |
| 7 | – | 2 | paired | +0.00564 | +0.00572 |
| 8 | – | 9 | paired | +0.02353 | +0.00739 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01221 | +0.00626 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02454 | +0.01067 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01010 | +0.00609 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00635 | +0.00283 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00995 | +0.00447 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01181 | +0.00530 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00635 | +0.00283 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01181 | +0.00530 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01181 | +0.00530 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01181 | +0.00530 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01181 | +0.00530 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01010 | +0.00609 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0465 | 0.2066 | – | 10350592 | – |
| 2 | – | – | 0.7629 | 0.3295 | – | – | – |
| 3 | – | – | 0.6641 | – | backward_elimination 0.1480, best_party 0.1115, cost_aware 0.1327, diversity_selection 0.1189, dynamic_selection 0.2580, equal_weights 0.2380, exhaustive_selection 0.1338, forward_selection 0.1186, learned_weights 0.2342, stacking 0.2557, threshold 0.3193, top_k 0.1474 | 10874880 | – |
| 4 | – | – | 0.6872 | 0.2812 | – | – | – |
| 5 | – | – | 0.6850 | – | backward_elimination 0.1247, best_party 0.1247, cost_aware 0.1167, diversity_selection 0.1236, dynamic_selection 0.2392, equal_weights 0.2736, exhaustive_selection 0.1387, forward_selection 0.1503, learned_weights 0.2149, stacking 0.2682, threshold 0.3121, top_k 0.1174 | 11448320 | – |
| 6 | – | – | 0.6926 | – | backward_elimination 0.2349, best_party 0.1310, cost_aware 0.1155, diversity_selection 0.2183, dynamic_selection 0.2269, equal_weights 0.2176, exhaustive_selection 0.2755, forward_selection 0.2320, learned_weights 0.2605, stacking 0.2195, threshold 0.2064, top_k 0.2036 | 10354688 | – |
| 7 | – | – | 0.0435 | 0.2011 | – | 7983104 | – |
| 8 | – | – | 0.0454 | 0.2390 | – | 8126464 | – |
| 9 | – | – | 0.7111 | 0.2917 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
