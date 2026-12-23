# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68466 | 0.77786 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68466 | 0.77786 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52157 | 0.75444 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53378 | 0.75656 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68737 | 0.78992 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73798 | 0.80908 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69666 | 0.79347 |
| 2 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70500 | 0.79915 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43450 | 0.73669 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71170 | 0.79915 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72264 | 0.80270 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70816 | 0.78779 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.45335 | 0.74095 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68807 | 0.79631 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68945 | 0.79773 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69329 | 0.79844 |
| 7 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.04464 | -0.01632 |
| 1 | best_party | 8 | paired | -0.05665 | -0.03194 |
| 1 | cost_aware | 8 | paired | -0.05665 | -0.03194 |
| 1 | diversity_selection | 8 | paired | -0.04464 | -0.01632 |
| 1 | dynamic_selection | 8 | paired | -0.21973 | -0.05536 |
| 1 | equal_weights | 8 | paired | -0.20752 | -0.05323 |
| 1 | exhaustive_selection | 8 | paired | -0.04464 | -0.01632 |
| 1 | forward_selection | 8 | paired | -0.04464 | -0.01632 |
| 1 | learned_weights | 8 | paired | -0.05393 | -0.01987 |
| 1 | stacking | 8 | paired | -0.00332 | -0.00071 |
| 1 | threshold | 8 | paired | -0.04464 | -0.01632 |
| 1 | top_k | 8 | paired | -0.04464 | -0.01632 |
| 2 | – | 9 | paired | -0.25411 | -0.02910 |
| 3 | backward_elimination | 9 | paired | +0.03057 | +0.02413 |
| 3 | best_party | 9 | paired | +0.03057 | +0.02413 |
| 3 | cost_aware | 9 | paired | +0.03057 | +0.02413 |
| 3 | diversity_selection | 9 | paired | +0.02740 | +0.03549 |
| 3 | dynamic_selection | 9 | paired | -0.24310 | -0.02697 |
| 3 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 3 | exhaustive_selection | 9 | paired | +0.03057 | +0.02413 |
| 3 | forward_selection | 9 | paired | +0.03057 | +0.02413 |
| 3 | learned_weights | 9 | paired | +0.03411 | +0.03549 |
| 3 | stacking | 9 | paired | +0.04504 | +0.03903 |
| 3 | threshold | 9 | paired | +0.03057 | +0.02413 |
| 3 | top_k | 9 | paired | +0.03057 | +0.02413 |
| 5 | – | 4 | paired | -0.26887 | -0.01065 |
| 6 | backward_elimination | 4 | paired | +0.00093 | +0.05323 |
| 6 | best_party | 4 | paired | +0.00093 | +0.05323 |
| 6 | cost_aware | 4 | paired | +0.00093 | +0.05323 |
| 6 | diversity_selection | 4 | paired | +0.00093 | +0.05323 |
| 6 | dynamic_selection | 4 | paired | -0.23901 | -0.00426 |
| 6 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 6 | exhaustive_selection | 4 | paired | +0.00093 | +0.05323 |
| 6 | forward_selection | 4 | paired | +0.00093 | +0.05323 |
| 6 | learned_weights | 4 | paired | -0.00429 | +0.05110 |
| 6 | stacking | 4 | paired | -0.00291 | +0.05252 |
| 6 | threshold | 4 | paired | +0.00093 | +0.05323 |
| 6 | top_k | 4 | paired | +0.00093 | +0.05323 |
| 7 | – | 8 | paired | -0.31781 | -0.07523 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23394 | -0.02886 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00438 | +0.02035 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24350 | -0.03099 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00838 | +0.01514 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00804 | +0.02224 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00438 | +0.02035 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00438 | +0.02035 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00838 | +0.01514 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00438 | +0.02035 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01294 | +0.03028 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00544 | +0.02413 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00438 | +0.02035 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.28027 | -0.03833 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.5156 | – | backward_elimination 0.0237, best_party 0.0150, cost_aware 0.0124, diversity_selection 0.0453, dynamic_selection 0.1388, equal_weights 0.1362, exhaustive_selection 0.0667, forward_selection 0.0274, learned_weights 0.0589, stacking 0.0799, threshold 0.0358, top_k 0.0343 | 6111232 | – |
| 2 | – | – | 0.0150 | 0.0146 | – | 16384 | – |
| 3 | – | – | 5.6721 | – | backward_elimination 0.0213, best_party 0.0239, cost_aware 0.0358, diversity_selection 0.0414, dynamic_selection 0.0656, equal_weights 0.0657, exhaustive_selection 0.0169, forward_selection 0.0269, learned_weights 0.0994, stacking 0.1107, threshold 0.0300, top_k 0.0164 | 5763072 | – |
| 4 | – | – | 4.2389 | 0.0330 | – | – | – |
| 5 | – | – | 0.0170 | 0.0143 | – | 139264 | – |
| 6 | – | – | 6.7290 | – | backward_elimination 0.0100, best_party 0.0091, cost_aware 0.0143, diversity_selection 0.0140, dynamic_selection 0.0639, equal_weights 0.1070, exhaustive_selection 0.0296, forward_selection 0.0230, learned_weights 0.1021, stacking 0.1024, threshold 0.0218, top_k 0.0238 | 6516736 | – |
| 7 | – | – | 0.0171 | 0.0156 | – | 45056 | – |
| 8 | – | – | 7.5311 | 0.0982 | – | – | – |
| 9 | – | – | 6.9352 | 0.0305 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
