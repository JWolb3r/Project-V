# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70567 | 0.73385 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64906 | 0.68630 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69830 | 0.73101 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70160 | 0.73031 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70272 | 0.73385 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70272 | 0.73385 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.76295 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69939 | 0.72818 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70272 | 0.73385 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70272 | 0.73385 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70656 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71323 | 0.79063 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69727 | 0.72747 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70272 | 0.73385 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70282 | 0.73101 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65619 | 0.68630 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72000 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72000 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73602 | 0.78566 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70011 | 0.72676 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72000 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72000 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70311 | 0.73101 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72809 | 0.80128 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70011 | 0.72676 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70011 | 0.72676 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71857 | 0.74805 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70567 | 0.73385 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70447 | 0.72889 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71857 | 0.74805 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74506 | 0.79347 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72282 | 0.74876 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71857 | 0.74805 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71857 | 0.74805 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73957 | 0.77573 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72432 | 0.79631 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71607 | 0.74166 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73267 | 0.76153 |
| 9 | telco-customer-churn | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63635 | 0.66075 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.01696 | +0.02626 |
| 3 | – | 5 | paired | -0.04082 | -0.02697 |
| 4 | backward_elimination | 5 | paired | +0.00842 | +0.01774 |
| 4 | best_party | 5 | paired | +0.01173 | +0.01703 |
| 4 | cost_aware | 5 | paired | +0.01284 | +0.02058 |
| 4 | diversity_selection | 5 | paired | +0.01284 | +0.02058 |
| 4 | dynamic_selection | 5 | paired | +0.00824 | +0.04968 |
| 4 | equal_weights | 5 | paired | +0.00952 | +0.01490 |
| 4 | exhaustive_selection | 5 | paired | +0.01284 | +0.02058 |
| 4 | forward_selection | 5 | paired | +0.01284 | +0.02058 |
| 4 | learned_weights | 5 | paired | +0.01669 | +0.02484 |
| 4 | stacking | 5 | paired | +0.02336 | +0.07736 |
| 4 | threshold | 5 | paired | +0.00739 | +0.01419 |
| 4 | top_k | 5 | paired | +0.01284 | +0.02058 |
| 6 | backward_elimination | 2 | paired | +0.01385 | +0.02129 |
| 6 | best_party | 2 | paired | -0.03278 | -0.02342 |
| 6 | cost_aware | 2 | paired | +0.03103 | +0.04116 |
| 6 | diversity_selection | 2 | paired | +0.03103 | +0.04116 |
| 6 | dynamic_selection | 2 | paired | +0.04706 | +0.07594 |
| 6 | equal_weights | 2 | paired | +0.01115 | +0.01703 |
| 6 | exhaustive_selection | 2 | paired | +0.03103 | +0.04116 |
| 6 | forward_selection | 2 | paired | +0.03103 | +0.04116 |
| 6 | learned_weights | 2 | paired | +0.01414 | +0.02129 |
| 6 | stacking | 2 | paired | +0.03912 | +0.09155 |
| 6 | threshold | 2 | paired | +0.01115 | +0.01703 |
| 6 | top_k | 2 | paired | +0.01115 | +0.01703 |
| 8 | backward_elimination | 7 | paired | +0.02986 | +0.04045 |
| 8 | best_party | 7 | paired | +0.01696 | +0.02626 |
| 8 | cost_aware | 7 | paired | +0.01575 | +0.02129 |
| 8 | diversity_selection | 7 | paired | +0.02986 | +0.04045 |
| 8 | dynamic_selection | 7 | paired | +0.05634 | +0.08588 |
| 8 | equal_weights | 7 | paired | +0.03411 | +0.04116 |
| 8 | exhaustive_selection | 7 | paired | +0.02986 | +0.04045 |
| 8 | forward_selection | 7 | paired | +0.02986 | +0.04045 |
| 8 | learned_weights | 7 | paired | +0.05086 | +0.06813 |
| 8 | stacking | 7 | paired | +0.03561 | +0.08872 |
| 8 | threshold | 7 | paired | +0.02736 | +0.03407 |
| 8 | top_k | 7 | paired | +0.04395 | +0.05394 |
| 9 | – | 2 | paired | -0.05262 | -0.04897 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02723 | +0.03809 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01826 | +0.02437 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01738 | +0.02650 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03721 | +0.07050 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02265 | +0.03052 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01988 | +0.02768 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02549 | -0.01656 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00136 | +0.00662 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02458 | +0.03407 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02458 | +0.03407 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03270 | +0.08588 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02458 | +0.03407 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01530 | +0.02176 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0227 | 0.0241 | – | 135168 | – |
| 2 | – | – | 0.1503 | 0.1270 | – | – | – |
| 3 | – | – | 0.0178 | 0.0236 | – | 151552 | – |
| 4 | – | – | 0.3835 | – | backward_elimination 0.0837, best_party 0.0154, cost_aware 0.0360, diversity_selection 0.0518, dynamic_selection 0.0570, equal_weights 0.0699, exhaustive_selection 0.0323, forward_selection 0.0253, learned_weights 0.0544, stacking 0.2113, threshold 0.0689, top_k 0.0377 | 6356992 | – |
| 5 | – | – | 0.2405 | 0.0484 | – | – | – |
| 6 | – | – | 0.3124 | – | backward_elimination 0.0512, best_party 0.0389, cost_aware 0.0294, diversity_selection 0.0237, dynamic_selection 0.0695, equal_weights 0.1005, exhaustive_selection 0.0424, forward_selection 0.0425, learned_weights 0.1878, stacking 0.0504, threshold 0.0504, top_k 0.0430 | 6537216 | – |
| 7 | – | – | 0.2578 | 0.0865 | – | – | – |
| 8 | – | – | 0.3069 | – | backward_elimination 0.0388, best_party 0.0097, cost_aware 0.0291, diversity_selection 0.0393, dynamic_selection 0.0716, equal_weights 0.0728, exhaustive_selection 0.0623, forward_selection 0.0645, learned_weights 0.0748, stacking 0.0858, threshold 0.0979, top_k 0.0401 | 5701632 | – |
| 9 | – | – | 0.0179 | 0.0217 | – | 249856 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
