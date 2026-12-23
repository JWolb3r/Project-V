# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66759 | 0.71114 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69878 | 0.74237 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68098 | 0.70334 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70649 | 0.73669 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70649 | 0.73669 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70007 | 0.76508 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70988 | 0.73882 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69878 | 0.74237 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70649 | 0.73669 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69724 | 0.73385 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71234 | 0.79276 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70988 | 0.73882 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70916 | 0.74166 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72065 | 0.75160 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69435 | 0.71682 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70396 | 0.73456 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72065 | 0.75160 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.73398 | 0.78921 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70638 | 0.73527 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72065 | 0.75160 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72065 | 0.75160 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71551 | 0.74663 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70824 | 0.79560 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70638 | 0.73527 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70396 | 0.73456 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71117 | 0.74024 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69600 | 0.71753 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71195 | 0.73953 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71511 | 0.74521 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.74108 | 0.78850 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72022 | 0.74592 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71511 | 0.74521 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71511 | 0.74521 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71327 | 0.74450 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.72014 | 0.78921 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71999 | 0.74805 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71195 | 0.73953 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62298 | 0.64088 |
| 9 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68098 | 0.70334 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02137 | +0.00142 |
| 3 | backward_elimination | 6 | paired | +0.00890 | +0.02910 |
| 3 | best_party | 6 | paired | -0.00890 | -0.00994 |
| 3 | cost_aware | 6 | paired | +0.01661 | +0.02342 |
| 3 | diversity_selection | 6 | paired | +0.01661 | +0.02342 |
| 3 | dynamic_selection | 6 | paired | +0.01019 | +0.05181 |
| 3 | equal_weights | 6 | paired | +0.02001 | +0.02555 |
| 3 | exhaustive_selection | 6 | paired | +0.00890 | +0.02910 |
| 3 | forward_selection | 6 | paired | +0.01661 | +0.02342 |
| 3 | learned_weights | 6 | paired | +0.00736 | +0.02058 |
| 3 | stacking | 6 | paired | +0.02246 | +0.07949 |
| 3 | threshold | 6 | paired | +0.02001 | +0.02555 |
| 3 | top_k | 6 | paired | +0.01929 | +0.02839 |
| 4 | backward_elimination | 1 | paired | +0.03168 | +0.04187 |
| 4 | best_party | 1 | paired | +0.00539 | +0.00710 |
| 4 | cost_aware | 1 | paired | +0.01500 | +0.02484 |
| 4 | diversity_selection | 1 | paired | +0.03168 | +0.04187 |
| 4 | dynamic_selection | 1 | paired | +0.04502 | +0.07949 |
| 4 | equal_weights | 1 | paired | +0.01741 | +0.02555 |
| 4 | exhaustive_selection | 1 | paired | +0.03168 | +0.04187 |
| 4 | forward_selection | 1 | paired | +0.03168 | +0.04187 |
| 4 | learned_weights | 1 | paired | +0.02655 | +0.03691 |
| 4 | stacking | 1 | paired | +0.01927 | +0.08588 |
| 4 | threshold | 1 | paired | +0.01741 | +0.02555 |
| 4 | top_k | 1 | paired | +0.01500 | +0.02484 |
| 5 | backward_elimination | 7 | paired | +0.02246 | +0.03265 |
| 5 | best_party | 7 | paired | +0.00728 | +0.00994 |
| 5 | cost_aware | 7 | paired | +0.02324 | +0.03194 |
| 5 | diversity_selection | 7 | paired | +0.02639 | +0.03762 |
| 5 | dynamic_selection | 7 | paired | +0.05237 | +0.08091 |
| 5 | equal_weights | 7 | paired | +0.03151 | +0.03833 |
| 5 | exhaustive_selection | 7 | paired | +0.02639 | +0.03762 |
| 5 | forward_selection | 7 | paired | +0.02639 | +0.03762 |
| 5 | learned_weights | 7 | paired | +0.02456 | +0.03691 |
| 5 | stacking | 7 | paired | +0.03142 | +0.08162 |
| 5 | threshold | 7 | paired | +0.03128 | +0.04045 |
| 5 | top_k | 7 | paired | +0.02324 | +0.03194 |
| 8 | – | 7 | paired | -0.06573 | -0.06671 |
| 9 | – | 6 | paired | -0.00890 | -0.00994 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02298 | +0.02981 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03200 | -0.02508 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01917 | +0.02839 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02233 | +0.03620 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02490 | +0.03430 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03586 | +0.07074 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02101 | +0.03454 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02439 | +0.08233 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01949 | +0.03146 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02290 | +0.03052 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01828 | +0.02673 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00126 | +0.00237 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02490 | +0.03430 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2229 | 0.1600 | – | – | – |
| 2 | – | – | 0.0183 | 0.0179 | – | 69632 | – |
| 3 | – | – | 0.2488 | – | backward_elimination 0.0338, best_party 0.0145, cost_aware 0.0263, diversity_selection 0.0265, dynamic_selection 0.0684, equal_weights 0.0616, exhaustive_selection 0.0298, forward_selection 0.0245, learned_weights 0.0645, stacking 0.0694, threshold 0.0641, top_k 0.0538 | 6742016 | – |
| 4 | – | – | 0.2608 | – | backward_elimination 0.0481, best_party 0.0157, cost_aware 0.0485, diversity_selection 0.0467, dynamic_selection 0.0470, equal_weights 0.0752, exhaustive_selection 0.0458, forward_selection 0.0493, learned_weights 0.0653, stacking 0.0621, threshold 0.0467, top_k 0.0153 | 5492736 | – |
| 5 | – | – | 0.3054 | – | backward_elimination 0.0524, best_party 0.0152, cost_aware 0.0237, diversity_selection 0.0385, dynamic_selection 0.0599, equal_weights 0.0681, exhaustive_selection 0.0237, forward_selection 0.0444, learned_weights 0.0728, stacking 0.0470, threshold 0.0513, top_k 0.0220 | 4845568 | – |
| 6 | – | – | 0.2487 | 0.0459 | – | – | – |
| 7 | – | – | 0.2049 | 0.0453 | – | – | – |
| 8 | – | – | 0.0181 | 0.0177 | – | 0 | – |
| 9 | – | – | 0.0188 | 0.0208 | – | 184320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
