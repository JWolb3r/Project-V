# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67470 | 0.71043 |
| 3 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59078 | 0.59830 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73559 | 0.77147 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71128 | 0.73669 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72459 | 0.76579 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73239 | 0.76153 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.75051 | 0.79560 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70640 | 0.72960 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73559 | 0.77147 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73559 | 0.77147 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.74323 | 0.78495 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72199 | 0.79560 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72864 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73559 | 0.77147 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72902 | 0.76508 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71620 | 0.76579 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73953 | 0.78566 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73953 | 0.78566 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73990 | 0.78566 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71317 | 0.74308 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72902 | 0.76508 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72902 | 0.76508 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72817 | 0.77360 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72951 | 0.80554 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72902 | 0.76508 |
| 5 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72902 | 0.76508 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72606 | 0.76153 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72409 | 0.78353 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71807 | 0.76437 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71807 | 0.76437 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72180 | 0.77360 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71030 | 0.74024 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72606 | 0.76153 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72606 | 0.76153 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73789 | 0.78637 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71020 | 0.78992 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72636 | 0.76508 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72606 | 0.76153 |
| 9 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62827 | 0.65082 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.01518 | -0.00284 |
| 3 | – | 7 | paired | -0.09794 | -0.10930 |
| 4 | backward_elimination | 7 | paired | +0.04688 | +0.06388 |
| 4 | best_party | 7 | paired | +0.02257 | +0.02910 |
| 4 | cost_aware | 7 | paired | +0.03587 | +0.05820 |
| 4 | diversity_selection | 7 | paired | +0.04367 | +0.05394 |
| 4 | dynamic_selection | 7 | paired | +0.06179 | +0.08801 |
| 4 | equal_weights | 7 | paired | +0.01769 | +0.02200 |
| 4 | exhaustive_selection | 7 | paired | +0.04688 | +0.06388 |
| 4 | forward_selection | 7 | paired | +0.04688 | +0.06388 |
| 4 | learned_weights | 7 | paired | +0.05451 | +0.07736 |
| 4 | stacking | 7 | paired | +0.03328 | +0.08801 |
| 4 | threshold | 7 | paired | +0.03993 | +0.04897 |
| 4 | top_k | 7 | paired | +0.04688 | +0.06388 |
| 5 | backward_elimination | 1 | paired | +0.04006 | +0.05536 |
| 5 | best_party | 1 | paired | +0.02723 | +0.05607 |
| 5 | cost_aware | 1 | paired | +0.05056 | +0.07594 |
| 5 | diversity_selection | 1 | paired | +0.05056 | +0.07594 |
| 5 | dynamic_selection | 1 | paired | +0.05094 | +0.07594 |
| 5 | equal_weights | 1 | paired | +0.02420 | +0.03336 |
| 5 | exhaustive_selection | 1 | paired | +0.04006 | +0.05536 |
| 5 | forward_selection | 1 | paired | +0.04006 | +0.05536 |
| 5 | learned_weights | 1 | paired | +0.03921 | +0.06388 |
| 5 | stacking | 1 | paired | +0.04054 | +0.09581 |
| 5 | threshold | 1 | paired | +0.04006 | +0.05536 |
| 5 | top_k | 1 | paired | +0.04006 | +0.05536 |
| 8 | backward_elimination | 6 | paired | +0.03619 | +0.04826 |
| 8 | best_party | 6 | paired | +0.03422 | +0.07026 |
| 8 | cost_aware | 6 | paired | +0.02819 | +0.05110 |
| 8 | diversity_selection | 6 | paired | +0.02819 | +0.05110 |
| 8 | dynamic_selection | 6 | paired | +0.03192 | +0.06033 |
| 8 | equal_weights | 6 | paired | +0.02042 | +0.02697 |
| 8 | exhaustive_selection | 6 | paired | +0.03619 | +0.04826 |
| 8 | forward_selection | 6 | paired | +0.03619 | +0.04826 |
| 8 | learned_weights | 6 | paired | +0.04801 | +0.07310 |
| 8 | stacking | 6 | paired | +0.02033 | +0.07665 |
| 8 | threshold | 6 | paired | +0.03649 | +0.05181 |
| 8 | top_k | 6 | paired | +0.03619 | +0.04826 |
| 9 | – | 1 | paired | -0.06069 | -0.05891 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04104 | +0.05583 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03882 | +0.05205 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04081 | +0.06033 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03821 | +0.06175 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05794 | -0.05701 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04724 | +0.07145 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04104 | +0.05583 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02801 | +0.05181 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.03138 | +0.08682 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04822 | +0.07476 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02077 | +0.02744 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04104 | +0.05583 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04104 | +0.05583 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2046 | 0.0556 | – | – | – |
| 2 | – | – | 0.0260 | 0.0178 | – | 126976 | – |
| 3 | – | – | 0.0142 | 0.0189 | – | 24576 | – |
| 4 | – | – | 0.1965 | – | backward_elimination 0.1010, best_party 0.0131, cost_aware 0.0423, diversity_selection 0.0696, dynamic_selection 0.1324, equal_weights 0.1749, exhaustive_selection 0.0890, forward_selection 0.1063, learned_weights 0.1371, stacking 0.1289, threshold 0.0812, top_k 0.0538 | 5447680 | – |
| 5 | – | – | 0.2766 | – | backward_elimination 0.0536, best_party 0.0276, cost_aware 0.0548, diversity_selection 0.0381, dynamic_selection 0.1409, equal_weights 0.1132, exhaustive_selection 0.0491, forward_selection 0.0760, learned_weights 0.1171, stacking 0.0797, threshold 0.0780, top_k 0.0609 | 5705728 | – |
| 6 | – | – | 0.1113 | 0.0587 | – | – | – |
| 7 | – | – | 0.1262 | 0.0741 | – | – | – |
| 8 | – | – | 0.2323 | – | backward_elimination 0.0715, best_party 0.0196, cost_aware 0.0392, diversity_selection 0.0424, dynamic_selection 0.0947, equal_weights 0.1178, exhaustive_selection 0.0562, forward_selection 0.0747, learned_weights 0.1257, stacking 0.0847, threshold 0.0870, top_k 0.0579 | 6565888 | – |
| 9 | – | – | 0.0153 | 0.0160 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
