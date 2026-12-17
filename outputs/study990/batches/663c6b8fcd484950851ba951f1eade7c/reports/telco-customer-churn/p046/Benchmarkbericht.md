# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65588 | 0.68417 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68686 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66839 | 0.70405 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66839 | 0.70405 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68686 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70817 | 0.75444 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68646 | 0.71185 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68686 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68686 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69277 | 0.72179 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71395 | 0.78495 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68646 | 0.71185 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66839 | 0.70405 |
| 3 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71715 | 0.74876 |
| 4 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70756 | 0.73172 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71715 | 0.74876 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71715 | 0.74876 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70756 | 0.73172 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73361 | 0.76934 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70165 | 0.72463 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70756 | 0.73172 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70756 | 0.73172 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72101 | 0.74592 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74363 | 0.80057 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70165 | 0.72463 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70756 | 0.73172 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71134 | 0.74237 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71134 | 0.74237 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71134 | 0.74237 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69955 | 0.72676 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71818 | 0.75656 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69190 | 0.71611 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71134 | 0.74237 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71134 | 0.74237 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69336 | 0.71895 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72404 | 0.78495 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69955 | 0.72676 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71134 | 0.74237 |
| 7 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 8 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66918 | 0.70263 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.03399 | -0.02910 |
| 2 | backward_elimination | 7 | paired | -0.00301 | +0.00639 |
| 2 | best_party | 7 | paired | -0.02148 | -0.00923 |
| 2 | cost_aware | 7 | paired | -0.02148 | -0.00923 |
| 2 | diversity_selection | 7 | paired | -0.00301 | +0.00639 |
| 2 | dynamic_selection | 7 | paired | +0.01830 | +0.04116 |
| 2 | equal_weights | 7 | paired | -0.00342 | -0.00142 |
| 2 | exhaustive_selection | 7 | paired | -0.00301 | +0.00639 |
| 2 | forward_selection | 7 | paired | -0.00301 | +0.00639 |
| 2 | learned_weights | 7 | paired | +0.00290 | +0.00852 |
| 2 | stacking | 7 | paired | +0.02407 | +0.07168 |
| 2 | threshold | 7 | paired | -0.00342 | -0.00142 |
| 2 | top_k | 7 | paired | -0.02148 | -0.00923 |
| 3 | – | 9 | paired | +0.02844 | +0.04116 |
| 5 | backward_elimination | 9 | paired | +0.01885 | +0.02413 |
| 5 | best_party | 9 | paired | +0.02844 | +0.04116 |
| 5 | cost_aware | 9 | paired | +0.02844 | +0.04116 |
| 5 | diversity_selection | 9 | paired | +0.01885 | +0.02413 |
| 5 | dynamic_selection | 9 | paired | +0.04490 | +0.06175 |
| 5 | equal_weights | 9 | paired | +0.01294 | +0.01703 |
| 5 | exhaustive_selection | 9 | paired | +0.01885 | +0.02413 |
| 5 | forward_selection | 9 | paired | +0.01885 | +0.02413 |
| 5 | learned_weights | 9 | paired | +0.03230 | +0.03833 |
| 5 | stacking | 9 | paired | +0.05492 | +0.09297 |
| 5 | threshold | 9 | paired | +0.01294 | +0.01703 |
| 5 | top_k | 9 | paired | +0.01885 | +0.02413 |
| 6 | backward_elimination | 4 | paired | +0.02237 | +0.03265 |
| 6 | best_party | 4 | paired | +0.02237 | +0.03265 |
| 6 | cost_aware | 4 | paired | +0.02237 | +0.03265 |
| 6 | diversity_selection | 4 | paired | +0.01058 | +0.01703 |
| 6 | dynamic_selection | 4 | paired | +0.02922 | +0.04684 |
| 6 | equal_weights | 4 | paired | +0.00293 | +0.00639 |
| 6 | exhaustive_selection | 4 | paired | +0.02237 | +0.03265 |
| 6 | forward_selection | 4 | paired | +0.02237 | +0.03265 |
| 6 | learned_weights | 4 | paired | +0.00440 | +0.00923 |
| 6 | stacking | 4 | paired | +0.03507 | +0.07523 |
| 6 | threshold | 4 | paired | +0.01058 | +0.01703 |
| 6 | top_k | 4 | paired | +0.02237 | +0.03265 |
| 8 | – | 4 | paired | -0.01978 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00658 | +0.01585 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03802 | +0.07996 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01273 | +0.02106 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00977 | +0.02153 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01273 | +0.02106 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00415 | +0.00733 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00670 | +0.01088 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00845 | +0.00166 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00977 | +0.02153 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01320 | +0.01869 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03080 | +0.04992 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00881 | +0.01585 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01273 | +0.02106 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0222 | 0.0268 | – | 90112 | – |
| 2 | – | – | 0.1738 | – | backward_elimination 0.0432, best_party 0.0201, cost_aware 0.0201, diversity_selection 0.0426, dynamic_selection 0.0670, equal_weights 0.0619, exhaustive_selection 0.0544, forward_selection 0.0256, learned_weights 0.1209, stacking 0.1136, threshold 0.0524, top_k 0.0204 | 6721536 | – |
| 3 | – | – | 0.0247 | 0.0249 | – | 16384 | – |
| 4 | – | – | 0.1149 | 0.0540 | – | – | – |
| 5 | – | – | 0.1918 | – | backward_elimination 0.0458, best_party 0.0216, cost_aware 0.0207, diversity_selection 0.0508, dynamic_selection 0.0610, equal_weights 0.0749, exhaustive_selection 0.0640, forward_selection 0.0308, learned_weights 0.1258, stacking 0.0797, threshold 0.0520, top_k 0.0245 | 5992448 | – |
| 6 | – | – | 0.1661 | – | backward_elimination 0.0348, best_party 0.0263, cost_aware 0.0218, diversity_selection 0.1074, dynamic_selection 0.1195, equal_weights 0.0805, exhaustive_selection 0.0186, forward_selection 0.0150, learned_weights 0.0767, stacking 0.0689, threshold 0.0521, top_k 0.0122 | 5988352 | – |
| 7 | – | – | 0.1206 | 0.0506 | – | – | – |
| 8 | – | – | 0.0205 | 0.0250 | – | 0 | – |
| 9 | – | – | 0.3914 | 0.0291 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
