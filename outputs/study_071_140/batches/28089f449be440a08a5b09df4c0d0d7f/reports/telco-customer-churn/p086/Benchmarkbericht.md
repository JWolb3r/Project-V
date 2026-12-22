# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70484 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69762 | 0.77857 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70484 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70484 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61889 | 0.77786 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67108 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70484 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70484 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70360 | 0.79631 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70820 | 0.79489 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69268 | 0.79702 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70484 | 0.79276 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70015 | 0.79063 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70015 | 0.79063 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70015 | 0.79063 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69608 | 0.78708 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57688 | 0.76721 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62829 | 0.77928 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70015 | 0.79063 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70015 | 0.79063 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68521 | 0.79418 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69880 | 0.79063 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.68256 | 0.78566 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70015 | 0.79063 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 6 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.63858 | 0.73243 |
| 7 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.65529 | 0.75089 |
| 8 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.55047 | 0.74379 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69253 | 0.78992 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70681 | 0.78637 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70681 | 0.78637 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69253 | 0.78992 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59555 | 0.77289 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66313 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70681 | 0.78637 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70681 | 0.78637 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70915 | 0.80128 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70824 | 0.79560 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69253 | 0.78992 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.70681 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.01390 | -0.00781 |
| 2 | best_party | 5 | paired | -0.02111 | -0.02200 |
| 2 | cost_aware | 5 | paired | -0.01390 | -0.00781 |
| 2 | diversity_selection | 5 | paired | -0.01390 | -0.00781 |
| 2 | dynamic_selection | 5 | paired | -0.09985 | -0.02271 |
| 2 | equal_weights | 5 | paired | -0.04766 | -0.00781 |
| 2 | exhaustive_selection | 5 | paired | -0.01390 | -0.00781 |
| 2 | forward_selection | 5 | paired | -0.01390 | -0.00781 |
| 2 | learned_weights | 5 | paired | -0.01513 | -0.00426 |
| 2 | stacking | 5 | paired | -0.01054 | -0.00568 |
| 2 | threshold | 5 | paired | -0.02606 | -0.00355 |
| 2 | top_k | 5 | paired | -0.01390 | -0.00781 |
| 3 | backward_elimination | 4 | paired | -0.00989 | -0.00355 |
| 3 | best_party | 4 | paired | -0.00989 | -0.00355 |
| 3 | cost_aware | 4 | paired | -0.00989 | -0.00355 |
| 3 | diversity_selection | 4 | paired | -0.01396 | -0.00710 |
| 3 | dynamic_selection | 4 | paired | -0.13316 | -0.02697 |
| 3 | equal_weights | 4 | paired | -0.08175 | -0.01490 |
| 3 | exhaustive_selection | 4 | paired | -0.00989 | -0.00355 |
| 3 | forward_selection | 4 | paired | -0.00989 | -0.00355 |
| 3 | learned_weights | 4 | paired | -0.02483 | +0.00000 |
| 3 | stacking | 4 | paired | -0.01124 | -0.00355 |
| 3 | threshold | 4 | paired | -0.02748 | -0.00852 |
| 3 | top_k | 4 | paired | -0.00989 | -0.00355 |
| 6 | – | 4 | paired | -0.07146 | -0.06175 |
| 7 | – | 5 | paired | -0.06345 | -0.04968 |
| 8 | – | 1 | paired | -0.15937 | -0.04826 |
| 9 | backward_elimination | 1 | paired | -0.01731 | -0.00213 |
| 9 | best_party | 1 | paired | -0.00303 | -0.00568 |
| 9 | cost_aware | 1 | paired | -0.00303 | -0.00568 |
| 9 | diversity_selection | 1 | paired | -0.01731 | -0.00213 |
| 9 | dynamic_selection | 1 | paired | -0.11429 | -0.01916 |
| 9 | equal_weights | 1 | paired | -0.04671 | -0.00284 |
| 9 | exhaustive_selection | 1 | paired | -0.00303 | -0.00568 |
| 9 | forward_selection | 1 | paired | -0.00303 | -0.00568 |
| 9 | learned_weights | 1 | paired | -0.00069 | +0.00923 |
| 9 | stacking | 1 | paired | -0.00160 | +0.00355 |
| 9 | threshold | 1 | paired | -0.01731 | -0.00213 |
| 9 | top_k | 1 | paired | -0.00303 | -0.00568 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00894 | -0.00568 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00779 | -0.00189 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01370 | -0.00449 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00894 | -0.00568 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02362 | -0.00473 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01135 | -0.01041 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00894 | -0.00568 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01355 | +0.00166 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01505 | -0.00568 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09809 | -0.05323 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00894 | -0.00568 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11577 | -0.02295 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05871 | -0.00852 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2941 | 0.0291 | – | – | – |
| 2 | – | – | 1.1241 | – | backward_elimination 0.0329, best_party 0.0164, cost_aware 0.0305, diversity_selection 0.0299, dynamic_selection 0.0643, equal_weights 0.0639, exhaustive_selection 0.0291, forward_selection 0.0292, learned_weights 0.0605, stacking 0.0634, threshold 0.0512, top_k 0.0298 | – | – |
| 3 | – | – | 0.8435 | – | backward_elimination 0.0139, best_party 0.0138, cost_aware 0.0138, diversity_selection 0.0282, dynamic_selection 0.0801, equal_weights 0.0730, exhaustive_selection 0.0155, forward_selection 0.0168, learned_weights 0.0691, stacking 0.0689, threshold 0.0473, top_k 0.0152 | – | – |
| 4 | – | – | 0.2595 | 0.0246 | – | – | – |
| 5 | – | – | 0.3922 | 0.0913 | – | – | – |
| 6 | – | – | 0.0202 | 0.0192 | – | – | – |
| 7 | – | – | 0.0237 | 0.0207 | – | – | – |
| 8 | – | – | 0.0083 | 0.0118 | – | – | – |
| 9 | – | – | 0.8517 | – | backward_elimination 0.0496, best_party 0.0166, cost_aware 0.0168, diversity_selection 0.0474, dynamic_selection 0.0695, equal_weights 0.0641, exhaustive_selection 0.0284, forward_selection 0.0197, learned_weights 0.0832, stacking 0.0894, threshold 0.0582, top_k 0.0174 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
