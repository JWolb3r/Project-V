# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62103 | 0.77360 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68332 | 0.78566 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69676 | 0.78921 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69050 | 0.78779 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 1 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 2 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69697 | 0.76508 |
| 3 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.63368 | 0.77431 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70493 | 0.79489 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70264 | 0.78779 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68697 | 0.78637 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69743 | 0.77644 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67699 | 0.77573 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64984 | 0.77999 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69335 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68641 | 0.78424 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70284 | 0.79205 |
| 9 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70083 | 0.78070 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00943 | -0.01774 |
| 1 | best_party | 4 | paired | -0.00943 | -0.01774 |
| 1 | cost_aware | 4 | paired | -0.00943 | -0.01774 |
| 1 | diversity_selection | 4 | paired | -0.00943 | -0.01774 |
| 1 | dynamic_selection | 4 | paired | -0.08583 | -0.02058 |
| 1 | equal_weights | 4 | paired | -0.02354 | -0.00852 |
| 1 | exhaustive_selection | 4 | paired | -0.00943 | -0.01774 |
| 1 | forward_selection | 4 | paired | -0.00943 | -0.01774 |
| 1 | learned_weights | 4 | paired | -0.01010 | -0.00497 |
| 1 | stacking | 4 | paired | -0.01637 | -0.00639 |
| 1 | threshold | 4 | paired | -0.00943 | -0.01774 |
| 1 | top_k | 4 | paired | -0.00943 | -0.01774 |
| 2 | – | 3 | paired | -0.01416 | -0.02768 |
| 5 | backward_elimination | 6 | paired | -0.01730 | -0.01987 |
| 5 | best_party | 6 | paired | -0.01730 | -0.01987 |
| 5 | cost_aware | 6 | paired | -0.01730 | -0.01987 |
| 5 | diversity_selection | 6 | paired | -0.01730 | -0.01987 |
| 5 | dynamic_selection | 6 | paired | -0.08444 | -0.02626 |
| 5 | equal_weights | 6 | paired | -0.01320 | -0.00568 |
| 5 | exhaustive_selection | 6 | paired | -0.01730 | -0.01987 |
| 5 | forward_selection | 6 | paired | -0.01730 | -0.01987 |
| 5 | learned_weights | 6 | paired | -0.01549 | -0.01278 |
| 5 | stacking | 6 | paired | -0.03116 | -0.01419 |
| 5 | threshold | 6 | paired | -0.01730 | -0.01987 |
| 5 | top_k | 6 | paired | -0.01730 | -0.01987 |
| 7 | – | 4 | paired | -0.00943 | -0.01774 |
| 8 | backward_elimination | 3 | paired | -0.00829 | -0.00071 |
| 8 | best_party | 3 | paired | -0.03414 | -0.01703 |
| 8 | cost_aware | 3 | paired | -0.00829 | -0.00071 |
| 8 | diversity_selection | 3 | paired | -0.00829 | -0.00071 |
| 8 | dynamic_selection | 3 | paired | -0.06129 | -0.01278 |
| 8 | equal_weights | 3 | paired | -0.00829 | -0.00071 |
| 8 | exhaustive_selection | 3 | paired | -0.00829 | -0.00071 |
| 8 | forward_selection | 3 | paired | -0.00829 | -0.00071 |
| 8 | learned_weights | 3 | paired | -0.01778 | -0.00568 |
| 8 | stacking | 3 | paired | -0.02472 | -0.00852 |
| 8 | threshold | 3 | paired | -0.00829 | -0.00071 |
| 8 | top_k | 3 | paired | -0.00829 | -0.00071 |
| 9 | – | 6 | paired | -0.01730 | -0.01987 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01501 | -0.00497 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01167 | -0.01278 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.07719 | -0.01987 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02029 | -0.01822 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01167 | -0.01278 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01167 | -0.01278 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01363 | -0.02176 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01167 | -0.01278 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01446 | -0.00781 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02408 | -0.00970 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01167 | -0.01278 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01167 | -0.01278 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01167 | -0.01278 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1428 | – | backward_elimination 0.0438, best_party 0.0437, cost_aware 0.0403, diversity_selection 0.0426, dynamic_selection 0.0807, equal_weights 0.0764, exhaustive_selection 0.0422, forward_selection 0.0405, learned_weights 0.0895, stacking 0.0903, threshold 0.0430, top_k 0.0387 | 4939776 | – |
| 2 | – | – | 0.0665 | 0.0416 | – | 32768 | – |
| 3 | – | – | 0.5161 | 0.0621 | – | – | – |
| 4 | – | – | 0.5800 | 0.1092 | – | – | – |
| 5 | – | – | 1.1133 | – | backward_elimination 0.0389, best_party 0.0329, cost_aware 0.0337, diversity_selection 0.0382, dynamic_selection 0.0773, equal_weights 0.0752, exhaustive_selection 0.0531, forward_selection 0.0447, learned_weights 0.0855, stacking 0.0947, threshold 0.0679, top_k 0.0399 | 4673536 | – |
| 6 | – | – | 0.7144 | 0.0739 | – | – | – |
| 7 | – | – | 0.1367 | 0.0550 | – | 217088 | – |
| 8 | – | – | 1.0772 | – | backward_elimination 0.0726, best_party 0.0369, cost_aware 0.0828, diversity_selection 0.0760, dynamic_selection 0.0828, equal_weights 0.0770, exhaustive_selection 0.0661, forward_selection 0.0628, learned_weights 0.0626, stacking 0.0536, threshold 0.0566, top_k 0.0550 | 5320704 | – |
| 9 | – | – | 0.0971 | 0.0476 | – | 98304 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
