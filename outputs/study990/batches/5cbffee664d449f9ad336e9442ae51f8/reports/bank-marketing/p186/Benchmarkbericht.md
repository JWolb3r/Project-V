# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 3 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 3 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 3 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 3 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 3 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52431 | 0.88643 |
| 3 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55172 | 0.88643 |
| 3 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 3 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 3 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58497 | 0.88776 |
| 3 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57049 | 0.88709 |
| 3 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55172 | 0.88643 |
| 3 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60930 | 0.88345 |
| 4 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59426 | 0.88024 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59419 | 0.88400 |
| 6 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59419 | 0.88400 |
| 6 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59419 | 0.88400 |
| 6 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59419 | 0.88400 |
| 6 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52146 | 0.88566 |
| 6 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55916 | 0.88798 |
| 6 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59419 | 0.88400 |
| 6 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59419 | 0.88400 |
| 6 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58800 | 0.88842 |
| 6 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55916 | 0.88798 |
| 6 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55916 | 0.88798 |
| 6 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59419 | 0.88400 |
| 7 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |
| 9 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |
| 9 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |
| 9 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |
| 9 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.53105 | 0.88732 |
| 9 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56816 | 0.88920 |
| 9 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |
| 9 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |
| 9 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59210 | 0.88853 |
| 9 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56816 | 0.88920 |
| 9 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56816 | 0.88920 |
| 9 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58814 | 0.88035 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00554 | -0.00144 |
| 3 | backward_elimination | 1 | paired | -0.00554 | -0.00144 |
| 3 | best_party | 1 | paired | -0.00554 | -0.00144 |
| 3 | cost_aware | 1 | paired | -0.00554 | -0.00144 |
| 3 | diversity_selection | 1 | paired | -0.00554 | -0.00144 |
| 3 | dynamic_selection | 1 | paired | -0.09052 | +0.00155 |
| 3 | equal_weights | 1 | paired | -0.06311 | +0.00155 |
| 3 | exhaustive_selection | 1 | paired | -0.00554 | -0.00144 |
| 3 | forward_selection | 1 | paired | -0.00554 | -0.00144 |
| 3 | learned_weights | 1 | paired | -0.02986 | +0.00288 |
| 3 | stacking | 1 | paired | -0.04435 | +0.00221 |
| 3 | threshold | 1 | paired | -0.06311 | +0.00155 |
| 3 | top_k | 1 | paired | -0.00554 | -0.00144 |
| 4 | – | 5 | paired | -0.03214 | -0.00686 |
| 6 | backward_elimination | 5 | paired | -0.03220 | -0.00310 |
| 6 | best_party | 5 | paired | -0.03220 | -0.00310 |
| 6 | cost_aware | 5 | paired | -0.03220 | -0.00310 |
| 6 | diversity_selection | 5 | paired | -0.03220 | -0.00310 |
| 6 | dynamic_selection | 5 | paired | -0.10493 | -0.00144 |
| 6 | equal_weights | 5 | paired | -0.06723 | +0.00088 |
| 6 | exhaustive_selection | 5 | paired | -0.03220 | -0.00310 |
| 6 | forward_selection | 5 | paired | -0.03220 | -0.00310 |
| 6 | learned_weights | 5 | paired | -0.03839 | +0.00133 |
| 6 | stacking | 5 | paired | -0.06723 | +0.00088 |
| 6 | threshold | 5 | paired | -0.06723 | +0.00088 |
| 6 | top_k | 5 | paired | -0.03220 | -0.00310 |
| 7 | – | 8 | paired | -0.02577 | -0.00619 |
| 9 | backward_elimination | 8 | paired | -0.02577 | -0.00619 |
| 9 | best_party | 8 | paired | -0.02577 | -0.00619 |
| 9 | cost_aware | 8 | paired | -0.02577 | -0.00619 |
| 9 | diversity_selection | 8 | paired | -0.02577 | -0.00619 |
| 9 | dynamic_selection | 8 | paired | -0.08286 | +0.00077 |
| 9 | equal_weights | 8 | paired | -0.04575 | +0.00265 |
| 9 | exhaustive_selection | 8 | paired | -0.02577 | -0.00619 |
| 9 | forward_selection | 8 | paired | -0.02577 | -0.00619 |
| 9 | learned_weights | 8 | paired | -0.02181 | +0.00199 |
| 9 | stacking | 8 | paired | -0.04575 | +0.00265 |
| 9 | threshold | 8 | paired | -0.04575 | +0.00265 |
| 9 | top_k | 8 | paired | -0.02577 | -0.00619 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00358 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05870 | +0.00170 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05244 | +0.00192 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00358 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00358 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00358 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02115 | -0.00483 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00358 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00358 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09277 | +0.00029 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03002 | +0.00206 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02117 | -0.00358 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05870 | +0.00170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1448 | 1.4411 | – | – | – |
| 2 | – | – | 0.0282 | 0.9009 | – | 438272 | – |
| 3 | – | – | 0.1537 | – | backward_elimination 0.6804, best_party 0.6678, cost_aware 0.5880, diversity_selection 0.6152, dynamic_selection 1.3303, equal_weights 1.2651, exhaustive_selection 0.5750, forward_selection 0.5802, learned_weights 1.5757, stacking 1.9145, threshold 1.9227, top_k 0.8891 | 5242880 | – |
| 4 | – | – | 0.0293 | 0.9311 | – | 458752 | – |
| 5 | – | – | 0.1504 | 1.2394 | – | – | – |
| 6 | – | – | 0.1589 | – | backward_elimination 0.9386, best_party 0.9442, cost_aware 0.9465, diversity_selection 0.9475, dynamic_selection 1.9530, equal_weights 1.9688, exhaustive_selection 0.9714, forward_selection 0.9667, learned_weights 2.0025, stacking 2.0333, threshold 1.8856, top_k 0.9700 | 6275072 | – |
| 7 | – | – | 0.0320 | 1.0212 | – | 667648 | – |
| 8 | – | – | 0.1626 | 1.3311 | – | – | – |
| 9 | – | – | 0.1605 | – | backward_elimination 0.6474, best_party 0.6813, cost_aware 0.6328, diversity_selection 0.6664, dynamic_selection 2.1503, equal_weights 2.2532, exhaustive_selection 1.3113, forward_selection 0.9836, learned_weights 1.8403, stacking 2.3015, threshold 2.0807, top_k 1.0492 | 5656576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
