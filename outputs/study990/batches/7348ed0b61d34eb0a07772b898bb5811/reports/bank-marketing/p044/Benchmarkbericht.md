# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48789 | 0.87007 |
| 3 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63051 | 0.85337 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66538 | 0.86830 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65588 | 0.87029 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65588 | 0.87029 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66538 | 0.86830 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54523 | 0.88444 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.59889 | 0.88123 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66538 | 0.86830 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66538 | 0.86830 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66139 | 0.87814 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55269 | 0.88378 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65588 | 0.87029 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66538 | 0.86830 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66062 | 0.86409 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64289 | 0.86111 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64289 | 0.86111 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66062 | 0.86409 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54470 | 0.88300 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60150 | 0.87869 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66062 | 0.86409 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66062 | 0.86409 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65102 | 0.87029 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54103 | 0.88267 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64289 | 0.86111 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66062 | 0.86409 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49382 | 0.86387 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65431 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63051 | 0.85337 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63051 | 0.85337 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65431 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54627 | 0.88090 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.61168 | 0.87383 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65431 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65431 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64064 | 0.86542 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54693 | 0.88168 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.63051 | 0.85337 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65431 | 0.86531 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.17489 | +0.02178 |
| 3 | – | 4 | paired | -0.01784 | +0.01548 |
| 5 | backward_elimination | 6 | paired | +0.00260 | +0.02002 |
| 5 | best_party | 6 | paired | -0.00690 | +0.02201 |
| 5 | cost_aware | 6 | paired | -0.00690 | +0.02201 |
| 5 | diversity_selection | 6 | paired | +0.00260 | +0.02002 |
| 5 | dynamic_selection | 6 | paired | -0.11755 | +0.03616 |
| 5 | equal_weights | 6 | paired | -0.06389 | +0.03295 |
| 5 | exhaustive_selection | 6 | paired | +0.00260 | +0.02002 |
| 5 | forward_selection | 6 | paired | +0.00260 | +0.02002 |
| 5 | learned_weights | 6 | paired | -0.00139 | +0.02986 |
| 5 | stacking | 6 | paired | -0.11009 | +0.03550 |
| 5 | threshold | 6 | paired | -0.00690 | +0.02201 |
| 5 | top_k | 6 | paired | +0.00260 | +0.02002 |
| 7 | backward_elimination | 1 | paired | +0.00370 | +0.01979 |
| 7 | best_party | 1 | paired | -0.01404 | +0.01681 |
| 7 | cost_aware | 1 | paired | -0.01404 | +0.01681 |
| 7 | diversity_selection | 1 | paired | +0.00370 | +0.01979 |
| 7 | dynamic_selection | 1 | paired | -0.11222 | +0.03870 |
| 7 | equal_weights | 1 | paired | -0.05542 | +0.03439 |
| 7 | exhaustive_selection | 1 | paired | +0.00370 | +0.01979 |
| 7 | forward_selection | 1 | paired | +0.00370 | +0.01979 |
| 7 | learned_weights | 1 | paired | -0.00591 | +0.02599 |
| 7 | stacking | 1 | paired | -0.11590 | +0.03837 |
| 7 | threshold | 1 | paired | -0.01404 | +0.01681 |
| 7 | top_k | 1 | paired | +0.00370 | +0.01979 |
| 8 | – | 1 | paired | -0.16311 | +0.01957 |
| 9 | backward_elimination | 4 | paired | +0.00596 | +0.02742 |
| 9 | best_party | 4 | paired | -0.01784 | +0.01548 |
| 9 | cost_aware | 4 | paired | -0.01784 | +0.01548 |
| 9 | diversity_selection | 4 | paired | +0.00596 | +0.02742 |
| 9 | dynamic_selection | 4 | paired | -0.10208 | +0.04302 |
| 9 | equal_weights | 4 | paired | -0.03667 | +0.03594 |
| 9 | exhaustive_selection | 4 | paired | +0.00596 | +0.02742 |
| 9 | forward_selection | 4 | paired | +0.00596 | +0.02742 |
| 9 | learned_weights | 4 | paired | -0.00771 | +0.02754 |
| 9 | stacking | 4 | paired | -0.10142 | +0.04379 |
| 9 | threshold | 4 | paired | -0.01784 | +0.01548 |
| 9 | top_k | 4 | paired | +0.00596 | +0.02742 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01293 | +0.01810 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00408 | +0.02241 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00408 | +0.02241 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01293 | +0.01810 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10914 | +0.03922 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01293 | +0.01810 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00408 | +0.02241 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11062 | +0.03929 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00408 | +0.02241 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00408 | +0.02241 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05199 | +0.03443 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11861 | +0.01895 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00500 | +0.02779 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2499 | 0.0773 | – | – | – |
| 2 | – | – | 0.0196 | 0.0284 | – | 532480 | – |
| 3 | – | – | 0.0178 | 0.0386 | – | 1036288 | – |
| 4 | – | – | 0.1881 | 0.0839 | – | – | – |
| 5 | – | – | 0.2228 | – | backward_elimination 0.0781, best_party 0.0352, cost_aware 0.0317, diversity_selection 0.0613, dynamic_selection 0.0802, equal_weights 0.2116, exhaustive_selection 0.1554, forward_selection 0.0765, learned_weights 0.1234, stacking 0.1247, threshold 0.0386, top_k 0.1113 | 6410240 | – |
| 6 | – | – | 0.2191 | 0.0862 | – | – | – |
| 7 | – | – | 0.2058 | – | backward_elimination 0.0834, best_party 0.0459, cost_aware 0.0457, diversity_selection 0.0848, dynamic_selection 0.0985, equal_weights 0.0991, exhaustive_selection 0.0640, forward_selection 0.0886, learned_weights 0.0766, stacking 0.1071, threshold 0.0385, top_k 0.0765 | 5279744 | – |
| 8 | – | – | 0.0225 | 0.0279 | – | 147456 | – |
| 9 | – | – | 0.2429 | – | backward_elimination 0.0589, best_party 0.0282, cost_aware 0.0272, diversity_selection 0.0722, dynamic_selection 0.0870, equal_weights 0.0908, exhaustive_selection 0.0557, forward_selection 0.0951, learned_weights 0.0891, stacking 0.0705, threshold 0.0278, top_k 0.0609 | 5611520 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
