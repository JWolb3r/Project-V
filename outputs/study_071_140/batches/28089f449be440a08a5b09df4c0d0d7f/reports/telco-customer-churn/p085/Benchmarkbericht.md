# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68947 | 0.76721 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65376 | 0.78637 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68677 | 0.78850 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70427 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70355 | 0.79347 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70499 | 0.79773 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70499 | 0.79773 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69804 | 0.78566 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66661 | 0.75586 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66661 | 0.75586 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69804 | 0.78566 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66029 | 0.78921 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69853 | 0.79915 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69804 | 0.78566 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69804 | 0.78566 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69433 | 0.79560 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71044 | 0.79986 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69302 | 0.79347 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68905 | 0.78779 |
| 4 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65468 | 0.75515 |
| 5 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66022 | 0.75018 |
| 7 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71416 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69012 | 0.76792 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71416 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71416 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66838 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71175 | 0.79986 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71416 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71416 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71304 | 0.79986 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71984 | 0.79986 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71175 | 0.79986 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71416 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62130 | 0.74308 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.00608 | -0.00497 |
| 2 | best_party | 7 | paired | -0.02927 | -0.03336 |
| 2 | cost_aware | 7 | paired | -0.00608 | -0.00497 |
| 2 | diversity_selection | 7 | paired | -0.00608 | -0.00497 |
| 2 | dynamic_selection | 7 | paired | -0.06498 | -0.01419 |
| 2 | equal_weights | 7 | paired | -0.03197 | -0.01207 |
| 2 | exhaustive_selection | 7 | paired | -0.00608 | -0.00497 |
| 2 | forward_selection | 7 | paired | -0.00608 | -0.00497 |
| 2 | learned_weights | 7 | paired | -0.01446 | -0.00497 |
| 2 | stacking | 7 | paired | -0.01518 | -0.00710 |
| 2 | threshold | 7 | paired | -0.01375 | -0.00284 |
| 2 | top_k | 7 | paired | -0.01375 | -0.00284 |
| 3 | backward_elimination | 5 | paired | -0.01200 | -0.00852 |
| 3 | best_party | 5 | paired | -0.04343 | -0.03833 |
| 3 | cost_aware | 5 | paired | -0.04343 | -0.03833 |
| 3 | diversity_selection | 5 | paired | -0.01200 | -0.00852 |
| 3 | dynamic_selection | 5 | paired | -0.04975 | -0.00497 |
| 3 | equal_weights | 5 | paired | -0.01151 | +0.00497 |
| 3 | exhaustive_selection | 5 | paired | -0.01200 | -0.00852 |
| 3 | forward_selection | 5 | paired | -0.01200 | -0.00852 |
| 3 | learned_weights | 5 | paired | -0.01571 | +0.00142 |
| 3 | stacking | 5 | paired | +0.00039 | +0.00568 |
| 3 | threshold | 5 | paired | -0.01702 | -0.00071 |
| 3 | top_k | 5 | paired | -0.02099 | -0.00639 |
| 4 | – | 5 | paired | -0.05536 | -0.03903 |
| 6 | – | 1 | paired | -0.04962 | -0.04187 |
| 8 | backward_elimination | 1 | paired | +0.00432 | -0.00284 |
| 8 | best_party | 1 | paired | -0.01972 | -0.02413 |
| 8 | cost_aware | 1 | paired | +0.00432 | -0.00284 |
| 8 | diversity_selection | 1 | paired | +0.00432 | -0.00284 |
| 8 | dynamic_selection | 1 | paired | -0.04145 | -0.00213 |
| 8 | equal_weights | 1 | paired | +0.00191 | +0.00781 |
| 8 | exhaustive_selection | 1 | paired | +0.00432 | -0.00284 |
| 8 | forward_selection | 1 | paired | +0.00432 | -0.00284 |
| 8 | learned_weights | 1 | paired | +0.00320 | +0.00781 |
| 8 | stacking | 1 | paired | +0.01001 | +0.00781 |
| 8 | threshold | 1 | paired | +0.00191 | +0.00781 |
| 8 | top_k | 1 | paired | +0.00432 | -0.00284 |
| 9 | – | 7 | paired | -0.09743 | -0.05749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01506 | -0.01538 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00459 | -0.00544 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06747 | -0.04613 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03081 | -0.03194 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00899 | +0.00142 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00962 | +0.00142 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00459 | -0.00544 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05206 | -0.00710 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00459 | -0.00544 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00459 | -0.00544 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01386 | +0.00024 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00159 | +0.00213 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01014 | -0.00402 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3291 | 0.0290 | – | – | – |
| 2 | – | – | 1.5564 | – | backward_elimination 0.0328, best_party 0.0176, cost_aware 0.0337, diversity_selection 0.0319, dynamic_selection 0.0829, equal_weights 0.0820, exhaustive_selection 0.0317, forward_selection 0.0307, learned_weights 0.0771, stacking 0.0805, threshold 0.0649, top_k 0.0658 | – | – |
| 3 | – | – | 0.9645 | – | backward_elimination 0.0341, best_party 0.0182, cost_aware 0.0296, diversity_selection 0.0405, dynamic_selection 0.1025, equal_weights 0.0902, exhaustive_selection 0.0377, forward_selection 0.0377, learned_weights 0.0950, stacking 0.0880, threshold 0.0742, top_k 0.0376 | – | – |
| 4 | – | – | 0.0235 | 0.0219 | – | – | – |
| 5 | – | – | 0.2776 | 0.0238 | – | – | – |
| 6 | – | – | 0.0167 | 0.0183 | – | – | – |
| 7 | – | – | 0.2583 | 0.0278 | – | – | – |
| 8 | – | – | 1.0638 | – | backward_elimination 0.0464, best_party 0.0221, cost_aware 0.0517, diversity_selection 0.0512, dynamic_selection 0.1107, equal_weights 0.0926, exhaustive_selection 0.0710, forward_selection 0.0446, learned_weights 0.0909, stacking 0.0972, threshold 0.1068, top_k 0.0450 | – | – |
| 9 | – | – | 0.0204 | 0.0277 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
