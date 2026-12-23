# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74596 | 0.78424 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71735 | 0.76792 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.73524 | 0.77573 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74596 | 0.78424 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.75170 | 0.79205 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72072 | 0.74734 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74596 | 0.78424 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74596 | 0.78424 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.73179 | 0.77431 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72699 | 0.79418 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74121 | 0.77289 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74121 | 0.77289 |
| 2 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71177 | 0.74663 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66241 | 0.69269 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70983 | 0.74379 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70831 | 0.73740 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71699 | 0.74663 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70974 | 0.74095 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.73516 | 0.77715 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70683 | 0.73740 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70302 | 0.73385 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70974 | 0.74095 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72052 | 0.75586 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72080 | 0.79844 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70683 | 0.73740 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71562 | 0.74450 |
| 7 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68600 | 0.72321 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71856 | 0.76082 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69302 | 0.74308 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69336 | 0.73385 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69336 | 0.73385 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72187 | 0.77147 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70916 | 0.74166 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70938 | 0.75160 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69336 | 0.73385 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70400 | 0.75160 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70825 | 0.78850 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70916 | 0.74166 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70938 | 0.75160 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.05724 | +0.07665 |
| 1 | best_party | 9 | paired | +0.02863 | +0.06033 |
| 1 | cost_aware | 9 | paired | +0.04652 | +0.06813 |
| 1 | diversity_selection | 9 | paired | +0.05724 | +0.07665 |
| 1 | dynamic_selection | 9 | paired | +0.06299 | +0.08446 |
| 1 | equal_weights | 9 | paired | +0.03200 | +0.03974 |
| 1 | exhaustive_selection | 9 | paired | +0.05724 | +0.07665 |
| 1 | forward_selection | 9 | paired | +0.05724 | +0.07665 |
| 1 | learned_weights | 9 | paired | +0.04308 | +0.06671 |
| 1 | stacking | 9 | paired | +0.03827 | +0.08659 |
| 1 | threshold | 9 | paired | +0.05249 | +0.06529 |
| 1 | top_k | 9 | paired | +0.05249 | +0.06529 |
| 2 | – | 9 | paired | +0.02306 | +0.03903 |
| 4 | – | 5 | paired | -0.02747 | -0.02058 |
| 6 | backward_elimination | 3 | paired | +0.02087 | +0.03407 |
| 6 | best_party | 3 | paired | +0.01934 | +0.02768 |
| 6 | cost_aware | 3 | paired | +0.02802 | +0.03691 |
| 6 | diversity_selection | 3 | paired | +0.02078 | +0.03123 |
| 6 | dynamic_selection | 3 | paired | +0.04620 | +0.06742 |
| 6 | equal_weights | 3 | paired | +0.01787 | +0.02768 |
| 6 | exhaustive_selection | 3 | paired | +0.01406 | +0.02413 |
| 6 | forward_selection | 3 | paired | +0.02078 | +0.03123 |
| 6 | learned_weights | 3 | paired | +0.03156 | +0.04613 |
| 6 | stacking | 3 | paired | +0.03184 | +0.08872 |
| 6 | threshold | 3 | paired | +0.01787 | +0.02768 |
| 6 | top_k | 3 | paired | +0.02666 | +0.03478 |
| 7 | – | 3 | paired | -0.00296 | +0.01348 |
| 8 | backward_elimination | 5 | paired | +0.02869 | +0.04755 |
| 8 | best_party | 5 | paired | +0.00314 | +0.02981 |
| 8 | cost_aware | 5 | paired | +0.00349 | +0.02058 |
| 8 | diversity_selection | 5 | paired | +0.00349 | +0.02058 |
| 8 | dynamic_selection | 5 | paired | +0.03200 | +0.05820 |
| 8 | equal_weights | 5 | paired | +0.01929 | +0.02839 |
| 8 | exhaustive_selection | 5 | paired | +0.01951 | +0.03833 |
| 8 | forward_selection | 5 | paired | +0.00349 | +0.02058 |
| 8 | learned_weights | 5 | paired | +0.01413 | +0.03833 |
| 8 | stacking | 5 | paired | +0.01837 | +0.07523 |
| 8 | threshold | 5 | paired | +0.01929 | +0.02839 |
| 8 | top_k | 5 | paired | +0.01951 | +0.03833 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02949 | +0.08351 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01704 | +0.03927 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04706 | +0.07003 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03560 | +0.05276 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03289 | +0.04613 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02717 | +0.04282 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03027 | +0.04637 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02988 | +0.04045 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02305 | +0.03194 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02601 | +0.04187 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02717 | +0.04282 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02959 | +0.05039 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00246 | +0.01065 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2393 | – | backward_elimination 0.1143, best_party 0.0250, cost_aware 0.0507, diversity_selection 0.0671, dynamic_selection 0.2113, equal_weights 0.1298, exhaustive_selection 0.0936, forward_selection 0.0781, learned_weights 0.1150, stacking 0.1203, threshold 0.0984, top_k 0.1164 | 6377472 | – |
| 2 | – | – | 0.0141 | 0.0181 | – | 126976 | – |
| 3 | – | – | 0.1724 | 0.0373 | – | – | – |
| 4 | – | – | 0.0149 | 0.0188 | – | 24576 | – |
| 5 | – | – | 0.2238 | 0.0618 | – | – | – |
| 6 | – | – | 0.2812 | – | backward_elimination 0.0658, best_party 0.0204, cost_aware 0.0244, diversity_selection 0.0620, dynamic_selection 0.1323, equal_weights 0.1249, exhaustive_selection 0.0621, forward_selection 0.0693, learned_weights 0.1035, stacking 0.1149, threshold 0.1676, top_k 0.0883 | 6275072 | – |
| 7 | – | – | 0.0152 | 0.0181 | – | 45056 | – |
| 8 | – | – | 0.3829 | – | backward_elimination 0.0695, best_party 0.0251, cost_aware 0.0652, diversity_selection 0.0276, dynamic_selection 0.0994, equal_weights 0.1219, exhaustive_selection 0.0652, forward_selection 0.0592, learned_weights 0.0992, stacking 0.1134, threshold 0.1029, top_k 0.0565 | 6701056 | – |
| 9 | – | – | 0.1301 | 0.0522 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
