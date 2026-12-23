# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65922 | 0.75373 |
| 2 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69215 | 0.77076 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69215 | 0.77076 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65625 | 0.78282 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69457 | 0.79205 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69215 | 0.77076 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71097 | 0.79134 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69457 | 0.79205 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.79560 |
| 4 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71718 | 0.80341 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71302 | 0.78921 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71302 | 0.78921 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71718 | 0.80341 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43976 | 0.73740 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56690 | 0.77005 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71718 | 0.80341 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71302 | 0.78921 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71718 | 0.80341 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72144 | 0.80270 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71718 | 0.80341 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71718 | 0.80341 |
| 6 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70613 | 0.79276 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70083 | 0.78070 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70613 | 0.79276 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70613 | 0.79276 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56261 | 0.76650 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65537 | 0.78495 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70613 | 0.79276 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70613 | 0.79276 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70957 | 0.79631 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71404 | 0.79702 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69946 | 0.78921 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70991 | 0.79276 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.08208 | -0.05607 |
| 3 | backward_elimination | 8 | paired | -0.02864 | -0.01419 |
| 3 | best_party | 8 | paired | -0.04915 | -0.03903 |
| 3 | cost_aware | 8 | paired | -0.04915 | -0.03903 |
| 3 | diversity_selection | 8 | paired | -0.02864 | -0.01419 |
| 3 | dynamic_selection | 8 | paired | -0.08505 | -0.02697 |
| 3 | equal_weights | 8 | paired | -0.04673 | -0.01774 |
| 3 | exhaustive_selection | 8 | paired | -0.02864 | -0.01419 |
| 3 | forward_selection | 8 | paired | -0.04915 | -0.03903 |
| 3 | learned_weights | 8 | paired | -0.03114 | -0.01419 |
| 3 | stacking | 8 | paired | -0.03033 | -0.01845 |
| 3 | threshold | 8 | paired | -0.04673 | -0.01774 |
| 3 | top_k | 8 | paired | -0.02864 | -0.01419 |
| 4 | – | 9 | paired | -0.25411 | -0.02910 |
| 5 | backward_elimination | 9 | paired | +0.03958 | +0.03974 |
| 5 | best_party | 9 | paired | +0.03543 | +0.02555 |
| 5 | cost_aware | 9 | paired | +0.03543 | +0.02555 |
| 5 | diversity_selection | 9 | paired | +0.03958 | +0.03974 |
| 5 | dynamic_selection | 9 | paired | -0.23783 | -0.02626 |
| 5 | equal_weights | 9 | paired | -0.11070 | +0.00639 |
| 5 | exhaustive_selection | 9 | paired | +0.03958 | +0.03974 |
| 5 | forward_selection | 9 | paired | +0.03543 | +0.02555 |
| 5 | learned_weights | 9 | paired | +0.03958 | +0.03974 |
| 5 | stacking | 9 | paired | +0.04384 | +0.03903 |
| 5 | threshold | 9 | paired | +0.03958 | +0.03974 |
| 5 | top_k | 9 | paired | +0.03958 | +0.03974 |
| 6 | – | 2 | paired | -0.26887 | -0.01065 |
| 7 | backward_elimination | 2 | paired | +0.01378 | +0.04755 |
| 7 | best_party | 2 | paired | +0.00847 | +0.03549 |
| 7 | cost_aware | 2 | paired | +0.01378 | +0.04755 |
| 7 | diversity_selection | 2 | paired | +0.01378 | +0.04755 |
| 7 | dynamic_selection | 2 | paired | -0.12975 | +0.02129 |
| 7 | equal_weights | 2 | paired | -0.03699 | +0.03974 |
| 7 | exhaustive_selection | 2 | paired | +0.01378 | +0.04755 |
| 7 | forward_selection | 2 | paired | +0.01378 | +0.04755 |
| 7 | learned_weights | 2 | paired | +0.01722 | +0.05110 |
| 7 | stacking | 2 | paired | +0.02168 | +0.05181 |
| 7 | threshold | 2 | paired | +0.00710 | +0.04400 |
| 7 | top_k | 2 | paired | +0.01755 | +0.04755 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20169 | -0.03194 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06481 | +0.00946 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00824 | +0.02437 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15088 | -0.01065 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00855 | +0.02555 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00175 | +0.00733 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00824 | +0.02437 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00002 | +0.01136 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00002 | +0.01136 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00002 | +0.02200 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00824 | +0.02437 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00950 | +0.02437 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01173 | +0.02413 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0282 | 0.0297 | – | 172032 | – |
| 2 | – | – | 4.7798 | 0.0364 | – | – | – |
| 3 | – | – | 22.2960 | – | backward_elimination 0.0739, best_party 0.0256, cost_aware 0.0228, diversity_selection 0.1018, dynamic_selection 0.1252, equal_weights 0.1294, exhaustive_selection 0.0824, forward_selection 0.0346, learned_weights 0.1973, stacking 0.2566, threshold 0.2550, top_k 0.1640 | 4800512 | – |
| 4 | – | – | 0.0191 | 0.0265 | – | 0 | – |
| 5 | – | – | 19.2812 | – | backward_elimination 0.0434, best_party 0.0149, cost_aware 0.0112, diversity_selection 0.0295, dynamic_selection 0.0532, equal_weights 0.0548, exhaustive_selection 0.0318, forward_selection 0.0361, learned_weights 0.1630, stacking 0.1949, threshold 0.1326, top_k 0.1043 | 5668864 | – |
| 6 | – | – | 0.0225 | 0.0378 | – | 40960 | – |
| 7 | – | – | 17.4658 | – | backward_elimination 0.0960, best_party 0.0661, cost_aware 0.0724, diversity_selection 0.0807, dynamic_selection 0.1009, equal_weights 0.0830, exhaustive_selection 0.0437, forward_selection 0.0384, learned_weights 0.0761, stacking 0.0962, threshold 0.0898, top_k 0.0568 | 6598656 | – |
| 8 | – | – | 7.0018 | 0.0601 | – | – | – |
| 9 | – | – | 4.8889 | 0.0539 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
