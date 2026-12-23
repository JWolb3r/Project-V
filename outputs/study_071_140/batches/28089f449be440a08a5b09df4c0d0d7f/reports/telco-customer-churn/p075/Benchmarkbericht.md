# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.78850 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71634 | 0.80128 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72044 | 0.79986 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72044 | 0.79986 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71634 | 0.80128 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70492 | 0.80341 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72800 | 0.81050 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71634 | 0.80128 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71634 | 0.80128 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73124 | 0.81192 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72410 | 0.80908 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72800 | 0.81050 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71634 | 0.80128 |
| 4 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67243 | 0.75444 |
| 5 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71225 | 0.79205 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71225 | 0.79205 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71225 | 0.79205 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71682 | 0.79986 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67251 | 0.78424 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69946 | 0.78921 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71225 | 0.79205 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71225 | 0.79205 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71091 | 0.79702 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69743 | 0.79063 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69946 | 0.78921 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71225 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67945 | 0.77076 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71952 | 0.80199 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69145 | 0.79418 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71673 | 0.79915 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71304 | 0.79986 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71454 | 0.80270 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71673 | 0.79915 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69878 | 0.78850 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.01127 | -0.00568 |
| 3 | backward_elimination | 7 | paired | -0.00239 | +0.00071 |
| 3 | best_party | 7 | paired | +0.00170 | -0.00071 |
| 3 | cost_aware | 7 | paired | +0.00170 | -0.00071 |
| 3 | diversity_selection | 7 | paired | -0.00239 | +0.00071 |
| 3 | dynamic_selection | 7 | paired | -0.01381 | +0.00284 |
| 3 | equal_weights | 7 | paired | +0.00926 | +0.00994 |
| 3 | exhaustive_selection | 7 | paired | -0.00239 | +0.00071 |
| 3 | forward_selection | 7 | paired | -0.00239 | +0.00071 |
| 3 | learned_weights | 7 | paired | +0.01251 | +0.01136 |
| 3 | stacking | 7 | paired | +0.00536 | +0.00852 |
| 3 | threshold | 7 | paired | +0.00926 | +0.00994 |
| 3 | top_k | 7 | paired | -0.00239 | +0.00071 |
| 4 | – | 1 | paired | -0.03741 | -0.03762 |
| 6 | backward_elimination | 1 | paired | +0.00241 | +0.00000 |
| 6 | best_party | 1 | paired | +0.00241 | +0.00000 |
| 6 | cost_aware | 1 | paired | +0.00241 | +0.00000 |
| 6 | diversity_selection | 1 | paired | +0.00698 | +0.00781 |
| 6 | dynamic_selection | 1 | paired | -0.03732 | -0.00781 |
| 6 | equal_weights | 1 | paired | -0.01038 | -0.00284 |
| 6 | exhaustive_selection | 1 | paired | +0.00241 | +0.00000 |
| 6 | forward_selection | 1 | paired | +0.00241 | +0.00000 |
| 6 | learned_weights | 1 | paired | +0.00107 | +0.00497 |
| 6 | stacking | 1 | paired | -0.01241 | -0.00142 |
| 6 | threshold | 1 | paired | -0.01038 | -0.00284 |
| 6 | top_k | 1 | paired | +0.00241 | +0.00000 |
| 8 | – | 7 | paired | -0.03928 | -0.02981 |
| 9 | backward_elimination | 5 | paired | +0.00948 | +0.00781 |
| 9 | best_party | 5 | paired | -0.01127 | -0.00568 |
| 9 | cost_aware | 5 | paired | -0.01127 | -0.00568 |
| 9 | diversity_selection | 5 | paired | -0.01127 | -0.00568 |
| 9 | dynamic_selection | 5 | paired | -0.01859 | +0.00000 |
| 9 | equal_weights | 5 | paired | +0.00669 | +0.00497 |
| 9 | exhaustive_selection | 5 | paired | -0.01127 | -0.00568 |
| 9 | forward_selection | 5 | paired | -0.01127 | -0.00568 |
| 9 | learned_weights | 5 | paired | +0.00300 | +0.00568 |
| 9 | stacking | 5 | paired | +0.00450 | +0.00852 |
| 9 | threshold | 5 | paired | +0.00669 | +0.00497 |
| 9 | top_k | 5 | paired | -0.01127 | -0.00568 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00238 | -0.00213 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00166 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00085 | +0.00520 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02932 | -0.02437 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00166 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00552 | +0.00733 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02324 | -0.00166 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00238 | -0.00213 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00317 | +0.00284 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00186 | +0.00402 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | -0.00166 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00223 | +0.00095 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00186 | +0.00402 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2332 | 0.0216 | – | – | – |
| 2 | – | – | 0.0218 | 0.0215 | – | – | – |
| 3 | – | – | 0.6942 | – | backward_elimination 0.0396, best_party 0.0194, cost_aware 0.0196, diversity_selection 0.0389, dynamic_selection 0.0598, equal_weights 0.0597, exhaustive_selection 0.0368, forward_selection 0.0378, learned_weights 0.0575, stacking 0.0618, threshold 0.0628, top_k 0.0402 | – | – |
| 4 | – | – | 0.0238 | 0.0227 | – | – | – |
| 5 | – | – | 0.2461 | 0.0222 | – | – | – |
| 6 | – | – | 0.7334 | – | backward_elimination 0.0193, best_party 0.0189, cost_aware 0.0197, diversity_selection 0.0401, dynamic_selection 0.0600, equal_weights 0.0581, exhaustive_selection 0.0195, forward_selection 0.0189, learned_weights 0.0595, stacking 0.0582, threshold 0.0564, top_k 0.0186 | – | – |
| 7 | – | – | 0.2465 | 0.0236 | – | – | – |
| 8 | – | – | 0.0236 | 0.0228 | – | – | – |
| 9 | – | – | 0.7046 | – | backward_elimination 0.0373, best_party 0.0212, cost_aware 0.0196, diversity_selection 0.0207, dynamic_selection 0.0573, equal_weights 0.0568, exhaustive_selection 0.0197, forward_selection 0.0194, learned_weights 0.0546, stacking 0.0603, threshold 0.0606, top_k 0.0205 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
