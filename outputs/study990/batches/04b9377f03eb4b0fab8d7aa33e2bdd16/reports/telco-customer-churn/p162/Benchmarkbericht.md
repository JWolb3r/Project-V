# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.76011 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.76011 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.76011 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.76011 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.76011 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65246 | 0.75869 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65246 | 0.75869 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.76011 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.66563 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71052 | 0.79276 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68578 | 0.76579 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68578 | 0.76579 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71052 | 0.79276 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.67686 | 0.79418 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70219 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71052 | 0.79276 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71052 | 0.79276 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71356 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.72274 | 0.80341 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70219 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71052 | 0.79276 |
| 3 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 4 | telco-customer-churn | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.68578 | 0.76579 |
| 6 | telco-customer-churn | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71549 | 0.79418 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71549 | 0.79418 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71549 | 0.79418 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71549 | 0.79418 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.55249 | 0.76153 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61892 | 0.77928 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71549 | 0.79418 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71549 | 0.79418 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70759 | 0.79560 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69673 | 0.79134 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71549 | 0.79418 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.31781 | -0.07523 |
| 1 | best_party | 8 | paired | -0.07567 | -0.04968 |
| 1 | cost_aware | 8 | paired | -0.07567 | -0.04968 |
| 1 | diversity_selection | 8 | paired | -0.07567 | -0.04968 |
| 1 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 8 | paired | -0.31781 | -0.07523 |
| 1 | exhaustive_selection | 8 | paired | -0.07567 | -0.04968 |
| 1 | forward_selection | 8 | paired | -0.07567 | -0.04968 |
| 1 | learned_weights | 8 | paired | -0.08884 | -0.05110 |
| 1 | stacking | 8 | paired | -0.08884 | -0.05110 |
| 1 | threshold | 8 | paired | -0.07567 | -0.04968 |
| 1 | top_k | 8 | paired | -0.07567 | -0.04968 |
| 2 | backward_elimination | 9 | paired | +0.03293 | +0.02910 |
| 2 | best_party | 9 | paired | +0.00819 | +0.00213 |
| 2 | cost_aware | 9 | paired | +0.00819 | +0.00213 |
| 2 | diversity_selection | 9 | paired | +0.03293 | +0.02910 |
| 2 | dynamic_selection | 9 | paired | -0.00074 | +0.03052 |
| 2 | equal_weights | 9 | paired | +0.02460 | +0.03478 |
| 2 | exhaustive_selection | 9 | paired | +0.03293 | +0.02910 |
| 2 | forward_selection | 9 | paired | +0.03293 | +0.02910 |
| 2 | learned_weights | 9 | paired | +0.03597 | +0.03478 |
| 2 | stacking | 9 | paired | +0.04515 | +0.03974 |
| 2 | threshold | 9 | paired | +0.02460 | +0.03478 |
| 2 | top_k | 9 | paired | +0.03293 | +0.02910 |
| 4 | – | 8 | paired | -0.31781 | -0.07523 |
| 5 | – | 9 | paired | +0.00819 | +0.00213 |
| 6 | – | 3 | paired | +0.02313 | +0.04897 |
| 7 | backward_elimination | 3 | paired | +0.02313 | +0.04897 |
| 7 | best_party | 3 | paired | +0.02313 | +0.04897 |
| 7 | cost_aware | 3 | paired | +0.02313 | +0.04897 |
| 7 | diversity_selection | 3 | paired | +0.00430 | +0.04826 |
| 7 | dynamic_selection | 3 | paired | -0.13987 | +0.01632 |
| 7 | equal_weights | 3 | paired | -0.07344 | +0.03407 |
| 7 | exhaustive_selection | 3 | paired | +0.02313 | +0.04897 |
| 7 | forward_selection | 3 | paired | +0.02313 | +0.04897 |
| 7 | learned_weights | 3 | paired | +0.01523 | +0.05039 |
| 7 | stacking | 3 | paired | +0.00437 | +0.04613 |
| 7 | threshold | 3 | paired | +0.00430 | +0.04826 |
| 7 | top_k | 3 | paired | +0.02313 | +0.04897 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01282 | +0.00923 |
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01478 | +0.00047 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00654 | +0.00946 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01559 | +0.01112 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01311 | +0.01159 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00654 | +0.00946 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08725 | +0.00095 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01478 | +0.00047 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01255 | +0.01136 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12222 | -0.00213 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09550 | -0.00804 |
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00654 | +0.00946 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15281 | -0.00946 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.5702 | – | backward_elimination 0.0263, best_party 0.0121, cost_aware 0.0203, diversity_selection 0.0144, dynamic_selection 0.0356, equal_weights 0.0574, exhaustive_selection 0.0137, forward_selection 0.0134, learned_weights 0.0359, stacking 0.0366, threshold 0.0121, top_k 0.0142 | 4562944 | – |
| 2 | – | – | 13.4045 | – | backward_elimination 0.0243, best_party 0.0123, cost_aware 0.0152, diversity_selection 0.0213, dynamic_selection 0.0838, equal_weights 0.0555, exhaustive_selection 0.0420, forward_selection 0.0359, learned_weights 0.0651, stacking 0.0838, threshold 0.0709, top_k 0.0360 | 4923392 | – |
| 3 | – | – | 5.1854 | 0.0733 | – | – | – |
| 4 | – | – | 0.0172 | 0.0185 | – | 20480 | – |
| 5 | – | – | 0.0183 | 0.0309 | – | 32768 | – |
| 6 | – | – | 0.0180 | 0.0175 | – | 49152 | – |
| 7 | – | – | 10.6792 | – | backward_elimination 0.0188, best_party 0.0174, cost_aware 0.0171, diversity_selection 0.0360, dynamic_selection 0.0487, equal_weights 0.0475, exhaustive_selection 0.0160, forward_selection 0.0129, learned_weights 0.0406, stacking 0.0532, threshold 0.0363, top_k 0.0191 | 6443008 | – |
| 8 | – | – | 5.3893 | 0.0748 | – | – | – |
| 9 | – | – | 5.3969 | 0.0717 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
