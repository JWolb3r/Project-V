# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58286 | 0.88201 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60283 | 0.84142 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65299 | 0.87604 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65299 | 0.87604 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54479 | 0.88555 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65299 | 0.87604 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65299 | 0.87604 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56891 | 0.88676 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56061 | 0.88743 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65299 | 0.87604 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65299 | 0.87604 |
| 3 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53498 | 0.85801 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56966 | 0.88134 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58373 | 0.80924 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64163 | 0.86686 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64163 | 0.86686 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53324 | 0.88345 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64163 | 0.86686 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64163 | 0.86686 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53766 | 0.88190 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53357 | 0.88389 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53324 | 0.88345 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64163 | 0.86686 |
| 5 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64780 | 0.87725 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62971 | 0.85746 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64791 | 0.87416 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64791 | 0.87416 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47635 | 0.88300 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55210 | 0.88090 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64791 | 0.87416 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64791 | 0.87416 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61518 | 0.88278 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56549 | 0.88389 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62971 | 0.85746 |
| 7 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64055 | 0.86476 |
| 8 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62971 | 0.85746 |
| 9 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55342 | 0.80869 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.07992 | +0.03373 |
| 2 | best_party | 6 | paired | -0.05995 | -0.00686 |
| 2 | cost_aware | 6 | paired | -0.00979 | +0.02776 |
| 2 | diversity_selection | 6 | paired | -0.00979 | +0.02776 |
| 2 | dynamic_selection | 6 | paired | -0.19287 | +0.03483 |
| 2 | equal_weights | 6 | paired | -0.11799 | +0.03727 |
| 2 | exhaustive_selection | 6 | paired | -0.00979 | +0.02776 |
| 2 | forward_selection | 6 | paired | -0.00979 | +0.02776 |
| 2 | learned_weights | 6 | paired | -0.09387 | +0.03848 |
| 2 | stacking | 6 | paired | -0.10217 | +0.03915 |
| 2 | threshold | 6 | paired | -0.00979 | +0.02776 |
| 2 | top_k | 6 | paired | -0.00979 | +0.02776 |
| 3 | – | 6 | paired | -0.12780 | +0.00973 |
| 4 | backward_elimination | 1 | paired | -0.08727 | +0.03705 |
| 4 | best_party | 1 | paired | -0.07320 | -0.03505 |
| 4 | cost_aware | 1 | paired | -0.01530 | +0.02256 |
| 4 | diversity_selection | 1 | paired | -0.01530 | +0.02256 |
| 4 | dynamic_selection | 1 | paired | -0.18702 | +0.03881 |
| 4 | equal_weights | 1 | paired | -0.12369 | +0.03915 |
| 4 | exhaustive_selection | 1 | paired | -0.01530 | +0.02256 |
| 4 | forward_selection | 1 | paired | -0.01530 | +0.02256 |
| 4 | learned_weights | 1 | paired | -0.11927 | +0.03760 |
| 4 | stacking | 1 | paired | -0.12335 | +0.03959 |
| 4 | threshold | 1 | paired | -0.12369 | +0.03915 |
| 4 | top_k | 1 | paired | -0.01530 | +0.02256 |
| 7 | backward_elimination | 5 | paired | -0.00055 | +0.03937 |
| 7 | best_party | 5 | paired | -0.01864 | +0.01957 |
| 7 | cost_aware | 5 | paired | -0.00044 | +0.03627 |
| 7 | diversity_selection | 5 | paired | -0.00044 | +0.03627 |
| 7 | dynamic_selection | 5 | paired | -0.17200 | +0.04512 |
| 7 | equal_weights | 5 | paired | -0.09625 | +0.04302 |
| 7 | exhaustive_selection | 5 | paired | -0.00044 | +0.03627 |
| 7 | forward_selection | 5 | paired | -0.00044 | +0.03627 |
| 7 | learned_weights | 5 | paired | -0.03317 | +0.04490 |
| 7 | stacking | 5 | paired | -0.08286 | +0.04600 |
| 7 | threshold | 5 | paired | -0.01864 | +0.01957 |
| 7 | top_k | 5 | paired | -0.00780 | +0.02687 |
| 8 | – | 5 | paired | -0.01864 | +0.01957 |
| 9 | – | 1 | paired | -0.10351 | -0.03561 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00851 | +0.02886 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05591 | +0.03671 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05071 | +0.02883 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08332 | -0.00210 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00851 | +0.02886 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05060 | -0.00745 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18396 | +0.03959 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08210 | +0.04033 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10279 | +0.04158 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00851 | +0.02886 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01096 | +0.02573 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11264 | +0.03981 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00851 | +0.02886 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6394 | 0.0830 | – | – | – |
| 2 | – | – | 0.7050 | – | backward_elimination 0.2447, best_party 0.0425, cost_aware 0.0598, diversity_selection 0.0809, dynamic_selection 0.1631, equal_weights 0.2172, exhaustive_selection 0.0988, forward_selection 0.0775, learned_weights 0.1727, stacking 0.1755, threshold 0.0707, top_k 0.1024 | 5746688 | – |
| 3 | – | – | 0.0314 | 0.0530 | – | 1134592 | – |
| 4 | – | – | 0.6686 | – | backward_elimination 0.1362, best_party 0.0502, cost_aware 0.0694, diversity_selection 0.0724, dynamic_selection 0.1939, equal_weights 0.1618, exhaustive_selection 0.0617, forward_selection 0.0694, learned_weights 0.1653, stacking 0.1471, threshold 0.1310, top_k 0.0748 | 6627328 | – |
| 5 | – | – | 0.2472 | 0.0779 | – | – | – |
| 6 | – | – | 0.3727 | 0.2354 | – | – | – |
| 7 | – | – | 0.4720 | – | backward_elimination 0.0601, best_party 0.0273, cost_aware 0.0533, diversity_selection 0.0745, dynamic_selection 0.1696, equal_weights 0.1847, exhaustive_selection 0.0772, forward_selection 0.0682, learned_weights 0.1838, stacking 0.1712, threshold 0.0228, top_k 0.0487 | 5828608 | – |
| 8 | – | – | 0.0339 | 0.0704 | – | 274432 | – |
| 9 | – | – | 0.0288 | 0.0354 | – | 1626112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
