# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59362 | 0.83014 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 5 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50888 | 0.85934 |
| 6 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55305 | 0.81477 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66725 | 0.87272 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65891 | 0.87991 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65891 | 0.87991 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66725 | 0.87272 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47274 | 0.88322 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53890 | 0.88433 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66725 | 0.87272 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66725 | 0.87272 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58180 | 0.88477 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55524 | 0.88444 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65891 | 0.87991 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66725 | 0.87272 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65164 | 0.87272 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58366 | 0.87449 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65164 | 0.87272 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65164 | 0.87272 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.88378 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56333 | 0.88555 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65164 | 0.87272 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65164 | 0.87272 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56711 | 0.87869 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55179 | 0.88499 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.58104 | 0.88024 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.65164 | 0.87272 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64331 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59330 | 0.83567 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64331 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64331 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47801 | 0.88256 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56611 | 0.88389 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64331 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64331 | 0.87239 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56207 | 0.88488 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56863 | 0.88522 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59079 | 0.88234 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64331 | 0.87239 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.06331 | -0.01415 |
| 5 | – | 3 | paired | -0.13947 | +0.02145 |
| 6 | – | 4 | paired | -0.10973 | -0.03351 |
| 7 | backward_elimination | 4 | paired | +0.00447 | +0.02444 |
| 7 | best_party | 4 | paired | -0.00387 | +0.03163 |
| 7 | cost_aware | 4 | paired | -0.00387 | +0.03163 |
| 7 | diversity_selection | 4 | paired | +0.00447 | +0.02444 |
| 7 | dynamic_selection | 4 | paired | -0.19004 | +0.03494 |
| 7 | equal_weights | 4 | paired | -0.12388 | +0.03605 |
| 7 | exhaustive_selection | 4 | paired | +0.00447 | +0.02444 |
| 7 | forward_selection | 4 | paired | +0.00447 | +0.02444 |
| 7 | learned_weights | 4 | paired | -0.08098 | +0.03649 |
| 7 | stacking | 4 | paired | -0.10754 | +0.03616 |
| 7 | threshold | 4 | paired | -0.00387 | +0.03163 |
| 7 | top_k | 4 | paired | +0.00447 | +0.02444 |
| 8 | backward_elimination | 1 | paired | -0.00529 | +0.02842 |
| 8 | best_party | 1 | paired | -0.07327 | +0.03019 |
| 8 | cost_aware | 1 | paired | -0.00529 | +0.02842 |
| 8 | diversity_selection | 1 | paired | -0.00529 | +0.02842 |
| 8 | dynamic_selection | 1 | paired | -0.17756 | +0.03948 |
| 8 | equal_weights | 1 | paired | -0.09359 | +0.04125 |
| 8 | exhaustive_selection | 1 | paired | -0.00529 | +0.02842 |
| 8 | forward_selection | 1 | paired | -0.00529 | +0.02842 |
| 8 | learned_weights | 1 | paired | -0.08982 | +0.03439 |
| 8 | stacking | 1 | paired | -0.10514 | +0.04069 |
| 8 | threshold | 1 | paired | -0.07589 | +0.03594 |
| 8 | top_k | 1 | paired | -0.00529 | +0.02842 |
| 9 | backward_elimination | 3 | paired | -0.00504 | +0.03450 |
| 9 | best_party | 3 | paired | -0.05505 | -0.00221 |
| 9 | cost_aware | 3 | paired | -0.00504 | +0.03450 |
| 9 | diversity_selection | 3 | paired | -0.00504 | +0.03450 |
| 9 | dynamic_selection | 3 | paired | -0.17034 | +0.04468 |
| 9 | equal_weights | 3 | paired | -0.08224 | +0.04600 |
| 9 | exhaustive_selection | 3 | paired | -0.00504 | +0.03450 |
| 9 | forward_selection | 3 | paired | -0.00504 | +0.03450 |
| 9 | learned_weights | 3 | paired | -0.08628 | +0.04700 |
| 9 | stacking | 3 | paired | -0.07972 | +0.04733 |
| 9 | threshold | 3 | paired | -0.05756 | +0.04445 |
| 9 | top_k | 3 | paired | -0.00504 | +0.03450 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00195 | +0.02912 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04577 | +0.03734 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10417 | -0.00874 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17931 | +0.03970 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08569 | +0.03929 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09991 | +0.04110 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04406 | +0.01987 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00195 | +0.02912 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09747 | +0.04139 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00195 | +0.02912 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00473 | +0.03152 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00195 | +0.02912 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00195 | +0.02912 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2688 | 0.0916 | – | – | – |
| 2 | – | – | 0.0281 | 0.0287 | – | 331776 | – |
| 3 | – | – | 0.2159 | 0.1191 | – | – | – |
| 4 | – | – | 0.3012 | 0.0924 | – | – | – |
| 5 | – | – | 0.1226 | 0.0281 | – | 1650688 | – |
| 6 | – | – | 0.0396 | 0.0379 | – | 110592 | – |
| 7 | – | – | 0.5418 | – | backward_elimination 0.1331, best_party 0.0477, cost_aware 0.0617, diversity_selection 0.1037, dynamic_selection 0.1681, equal_weights 0.1172, exhaustive_selection 0.0663, forward_selection 0.0653, learned_weights 0.2188, stacking 0.1253, threshold 0.0337, top_k 0.0874 | 4984832 | – |
| 8 | – | – | 0.4962 | – | backward_elimination 0.0461, best_party 0.0340, cost_aware 0.0410, diversity_selection 0.0763, dynamic_selection 0.1680, equal_weights 0.1436, exhaustive_selection 0.0548, forward_selection 0.0776, learned_weights 0.1296, stacking 0.1783, threshold 0.0806, top_k 0.0523 | 6270976 | – |
| 9 | – | – | 0.4244 | – | backward_elimination 0.0755, best_party 0.0361, cost_aware 0.0573, diversity_selection 0.0566, dynamic_selection 0.1263, equal_weights 0.1550, exhaustive_selection 0.0488, forward_selection 0.0578, learned_weights 0.1028, stacking 0.1423, threshold 0.0679, top_k 0.0647 | 5529600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
