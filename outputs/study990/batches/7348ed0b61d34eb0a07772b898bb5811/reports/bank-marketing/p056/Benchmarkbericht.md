# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62711 | 0.85536 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58873 | 0.87548 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65183 | 0.87482 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65183 | 0.87482 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48391 | 0.88389 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57184 | 0.88477 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65183 | 0.87482 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65183 | 0.87482 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53925 | 0.88389 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56302 | 0.88389 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58018 | 0.87725 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65183 | 0.87482 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62132 | 0.88256 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61384 | 0.86929 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64581 | 0.87593 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64581 | 0.87593 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.88378 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56448 | 0.88477 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64581 | 0.87593 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64581 | 0.87593 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56291 | 0.88577 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57637 | 0.88687 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64581 | 0.87593 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.64581 | 0.87593 |
| 8 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.55900 | 0.81278 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62611 | 0.85536 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61187 | 0.86266 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66418 | 0.88555 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66418 | 0.88555 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48751 | 0.88400 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57966 | 0.88831 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66418 | 0.88555 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66418 | 0.88555 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56481 | 0.88577 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57005 | 0.88853 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59197 | 0.88245 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66418 | 0.88555 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.18799 | +0.03870 |
| 3 | backward_elimination | 1 | paired | -0.02982 | +0.01106 |
| 3 | best_party | 1 | paired | -0.06820 | +0.03118 |
| 3 | cost_aware | 1 | paired | -0.00509 | +0.03052 |
| 3 | diversity_selection | 1 | paired | -0.00509 | +0.03052 |
| 3 | dynamic_selection | 1 | paired | -0.17302 | +0.03959 |
| 3 | equal_weights | 1 | paired | -0.08509 | +0.04047 |
| 3 | exhaustive_selection | 1 | paired | -0.00509 | +0.03052 |
| 3 | forward_selection | 1 | paired | -0.00509 | +0.03052 |
| 3 | learned_weights | 1 | paired | -0.11768 | +0.03959 |
| 3 | stacking | 1 | paired | -0.09391 | +0.03959 |
| 3 | threshold | 1 | paired | -0.07675 | +0.03295 |
| 3 | top_k | 1 | paired | -0.00509 | +0.03052 |
| 6 | – | 4 | paired | -0.17942 | +0.04512 |
| 7 | backward_elimination | 4 | paired | -0.02703 | +0.04468 |
| 7 | best_party | 4 | paired | -0.03451 | +0.03141 |
| 7 | cost_aware | 4 | paired | -0.00254 | +0.03804 |
| 7 | diversity_selection | 4 | paired | -0.00254 | +0.03804 |
| 7 | dynamic_selection | 4 | paired | -0.16899 | +0.04589 |
| 7 | equal_weights | 4 | paired | -0.08387 | +0.04689 |
| 7 | exhaustive_selection | 4 | paired | -0.00254 | +0.03804 |
| 7 | forward_selection | 4 | paired | -0.00254 | +0.03804 |
| 7 | learned_weights | 4 | paired | -0.08544 | +0.04788 |
| 7 | stacking | 4 | paired | -0.07198 | +0.04899 |
| 7 | threshold | 4 | paired | -0.00254 | +0.03804 |
| 7 | top_k | 4 | paired | -0.00254 | +0.03804 |
| 8 | – | 5 | paired | -0.10378 | -0.03550 |
| 9 | backward_elimination | 5 | paired | -0.03667 | +0.00708 |
| 9 | best_party | 5 | paired | -0.05091 | +0.01438 |
| 9 | cost_aware | 5 | paired | +0.00140 | +0.03727 |
| 9 | diversity_selection | 5 | paired | +0.00140 | +0.03727 |
| 9 | dynamic_selection | 5 | paired | -0.17527 | +0.03572 |
| 9 | equal_weights | 5 | paired | -0.08312 | +0.04003 |
| 9 | exhaustive_selection | 5 | paired | +0.00140 | +0.03727 |
| 9 | forward_selection | 5 | paired | +0.00140 | +0.03727 |
| 9 | learned_weights | 5 | paired | -0.09797 | +0.03749 |
| 9 | stacking | 5 | paired | -0.09273 | +0.04025 |
| 9 | threshold | 5 | paired | -0.07081 | +0.03417 |
| 9 | top_k | 5 | paired | +0.00140 | +0.03727 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00208 | +0.03528 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15706 | +0.01611 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08621 | +0.04294 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00208 | +0.03528 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03118 | +0.02094 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10036 | +0.04165 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00208 | +0.03528 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08403 | +0.04246 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05121 | +0.02566 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00208 | +0.03528 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17243 | +0.04040 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00208 | +0.03528 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05003 | +0.03505 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7417 | 0.3371 | – | – | – |
| 2 | – | – | 0.0247 | 0.0284 | – | 167936 | – |
| 3 | – | – | 0.7495 | – | backward_elimination 0.0459, best_party 0.0525, cost_aware 0.0653, diversity_selection 0.0821, dynamic_selection 0.2014, equal_weights 0.1324, exhaustive_selection 0.0591, forward_selection 0.0600, learned_weights 0.1377, stacking 0.1321, threshold 0.0807, top_k 0.0566 | 6873088 | – |
| 4 | – | – | 0.3411 | 0.1276 | – | – | – |
| 5 | – | – | 0.3754 | 0.1393 | – | – | – |
| 6 | – | – | 0.0207 | 0.0648 | – | 110592 | – |
| 7 | – | – | 0.4382 | – | backward_elimination 0.0967, best_party 0.0336, cost_aware 0.0589, diversity_selection 0.0559, dynamic_selection 0.1307, equal_weights 0.1449, exhaustive_selection 0.0741, forward_selection 0.0589, learned_weights 0.1100, stacking 0.1304, threshold 0.0456, top_k 0.0652 | 5402624 | – |
| 8 | – | – | 0.0916 | 0.0867 | – | 1536000 | – |
| 9 | – | – | 0.6358 | – | backward_elimination 0.0576, best_party 0.0256, cost_aware 0.0406, diversity_selection 0.0568, dynamic_selection 0.1399, equal_weights 0.1186, exhaustive_selection 0.0480, forward_selection 0.0372, learned_weights 0.1238, stacking 0.1001, threshold 0.0614, top_k 0.0648 | 5353472 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
