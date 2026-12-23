# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68764 | 0.76082 |
| 2 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70211 | 0.78992 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68764 | 0.76082 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68764 | 0.76082 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70211 | 0.78992 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64887 | 0.77999 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69185 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70211 | 0.78992 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70211 | 0.78992 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69744 | 0.78850 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68977 | 0.78779 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69185 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70211 | 0.78992 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70291 | 0.79560 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68073 | 0.77289 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68073 | 0.77289 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70291 | 0.79560 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68164 | 0.79560 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70361 | 0.79702 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70291 | 0.79560 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70291 | 0.79560 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69946 | 0.79418 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70429 | 0.79631 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70291 | 0.79560 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70291 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69365 | 0.76437 |
| 6 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72425 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70259 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69365 | 0.76437 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69365 | 0.76437 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70259 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64916 | 0.78353 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68087 | 0.79134 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70259 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70259 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68593 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69880 | 0.79063 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70259 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70259 | 0.78708 |
| 9 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02220 | -0.03123 |
| 3 | backward_elimination | 2 | paired | -0.00773 | -0.00213 |
| 3 | best_party | 2 | paired | -0.02220 | -0.03123 |
| 3 | cost_aware | 2 | paired | -0.02220 | -0.03123 |
| 3 | diversity_selection | 2 | paired | -0.00773 | -0.00213 |
| 3 | dynamic_selection | 2 | paired | -0.06097 | -0.01207 |
| 3 | equal_weights | 2 | paired | -0.01799 | -0.00284 |
| 3 | exhaustive_selection | 2 | paired | -0.00773 | -0.00213 |
| 3 | forward_selection | 2 | paired | -0.00773 | -0.00213 |
| 3 | learned_weights | 2 | paired | -0.01240 | -0.00355 |
| 3 | stacking | 2 | paired | -0.02006 | -0.00426 |
| 3 | threshold | 2 | paired | -0.01799 | -0.00284 |
| 3 | top_k | 2 | paired | -0.00773 | -0.00213 |
| 4 | backward_elimination | 9 | paired | -0.01582 | -0.00497 |
| 4 | best_party | 9 | paired | -0.03800 | -0.02768 |
| 4 | cost_aware | 9 | paired | -0.03800 | -0.02768 |
| 4 | diversity_selection | 9 | paired | -0.01582 | -0.00497 |
| 4 | dynamic_selection | 9 | paired | -0.03710 | -0.00497 |
| 4 | equal_weights | 9 | paired | -0.01513 | -0.00355 |
| 4 | exhaustive_selection | 9 | paired | -0.01582 | -0.00497 |
| 4 | forward_selection | 9 | paired | -0.01582 | -0.00497 |
| 4 | learned_weights | 9 | paired | -0.01927 | -0.00639 |
| 4 | stacking | 9 | paired | -0.01445 | -0.00426 |
| 4 | threshold | 9 | paired | -0.01582 | -0.00497 |
| 4 | top_k | 9 | paired | -0.01582 | -0.00497 |
| 5 | – | 7 | paired | -0.01640 | -0.02981 |
| 6 | – | 9 | paired | +0.00551 | -0.00923 |
| 8 | backward_elimination | 7 | paired | -0.00745 | -0.00710 |
| 8 | best_party | 7 | paired | -0.01640 | -0.02981 |
| 8 | cost_aware | 7 | paired | -0.01640 | -0.02981 |
| 8 | diversity_selection | 7 | paired | -0.00745 | -0.00710 |
| 8 | dynamic_selection | 7 | paired | -0.06088 | -0.01065 |
| 8 | equal_weights | 7 | paired | -0.02917 | -0.00284 |
| 8 | exhaustive_selection | 7 | paired | -0.00745 | -0.00710 |
| 8 | forward_selection | 7 | paired | -0.00745 | -0.00710 |
| 8 | learned_weights | 7 | paired | -0.02411 | -0.00497 |
| 8 | stacking | 7 | paired | -0.01124 | -0.00355 |
| 8 | threshold | 7 | paired | -0.00745 | -0.00710 |
| 8 | top_k | 7 | paired | -0.00745 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01103 | -0.02342 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02553 | -0.02957 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01860 | -0.00497 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01033 | -0.00473 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02076 | -0.00308 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02553 | -0.02957 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01033 | -0.00473 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01033 | -0.00473 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01375 | -0.00497 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01525 | -0.00402 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05298 | -0.00923 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01033 | -0.00473 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01033 | -0.00473 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0186 | 0.0171 | – | – | – |
| 2 | – | – | 0.2326 | 0.0222 | – | – | – |
| 3 | – | – | 0.6372 | – | backward_elimination 0.0330, best_party 0.0158, cost_aware 0.0158, diversity_selection 0.0316, dynamic_selection 0.0472, equal_weights 0.0467, exhaustive_selection 0.0313, forward_selection 0.0312, learned_weights 0.0467, stacking 0.0465, threshold 0.0468, top_k 0.0314 | – | – |
| 4 | – | – | 0.6444 | – | backward_elimination 0.0314, best_party 0.0156, cost_aware 0.0156, diversity_selection 0.0298, dynamic_selection 0.0451, equal_weights 0.0456, exhaustive_selection 0.0305, forward_selection 0.0308, learned_weights 0.0454, stacking 0.0450, threshold 0.0296, top_k 0.0296 | – | – |
| 5 | – | – | 0.0206 | 0.0181 | – | – | – |
| 6 | – | – | 0.0158 | 0.0165 | – | – | – |
| 7 | – | – | 0.2329 | 0.0243 | – | – | – |
| 8 | – | – | 0.5535 | – | backward_elimination 0.0312, best_party 0.0161, cost_aware 0.0161, diversity_selection 0.0310, dynamic_selection 0.0427, equal_weights 0.0422, exhaustive_selection 0.0309, forward_selection 0.0308, learned_weights 0.0423, stacking 0.0422, threshold 0.0322, top_k 0.0327 | – | – |
| 9 | – | – | 0.2269 | 0.0217 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
