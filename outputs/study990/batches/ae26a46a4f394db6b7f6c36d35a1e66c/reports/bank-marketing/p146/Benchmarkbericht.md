# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56450 | 0.88676 |
| 2 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 3 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60802 | 0.89229 |
| 3 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60802 | 0.89229 |
| 3 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60802 | 0.89229 |
| 3 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60802 | 0.89229 |
| 3 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47184 | 0.88334 |
| 3 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60802 | 0.89229 |
| 3 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60802 | 0.89229 |
| 3 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50235 | 0.88610 |
| 3 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60670 | 0.89074 |
| 3 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51598 | 0.88687 |
| 3 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60802 | 0.89229 |
| 4 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60346 | 0.89119 |
| 5 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60346 | 0.89119 |
| 5 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60346 | 0.89119 |
| 5 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60346 | 0.89119 |
| 5 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60346 | 0.89119 |
| 5 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60346 | 0.89119 |
| 5 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51758 | 0.88687 |
| 5 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61210 | 0.89130 |
| 5 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56371 | 0.88997 |
| 5 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60346 | 0.89119 |
| 6 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46887 | 0.88278 |
| 7 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 8 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59767 | 0.89097 |
| 8 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59767 | 0.89097 |
| 8 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59767 | 0.89097 |
| 8 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59767 | 0.89097 |
| 8 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47088 | 0.88322 |
| 8 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59767 | 0.89097 |
| 8 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59767 | 0.89097 |
| 8 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.50949 | 0.88555 |
| 8 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61560 | 0.89163 |
| 8 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53716 | 0.88754 |
| 8 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59767 | 0.89097 |
| 9 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47459 | 0.88322 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.08066 | -0.00686 |
| 3 | backward_elimination | 7 | paired | -0.03642 | -0.00210 |
| 3 | best_party | 7 | paired | -0.03642 | -0.00210 |
| 3 | cost_aware | 7 | paired | -0.03642 | -0.00210 |
| 3 | diversity_selection | 7 | paired | -0.03642 | -0.00210 |
| 3 | dynamic_selection | 7 | paired | -0.17551 | -0.01139 |
| 3 | equal_weights | 7 | paired | -0.17260 | -0.01106 |
| 3 | exhaustive_selection | 7 | paired | -0.03642 | -0.00210 |
| 3 | forward_selection | 7 | paired | -0.03642 | -0.00210 |
| 3 | learned_weights | 7 | paired | -0.14210 | -0.00829 |
| 3 | stacking | 7 | paired | -0.03775 | -0.00365 |
| 3 | threshold | 7 | paired | -0.12847 | -0.00752 |
| 3 | top_k | 7 | paired | -0.03642 | -0.00210 |
| 5 | backward_elimination | 4 | paired | -0.02443 | +0.00033 |
| 5 | best_party | 4 | paired | -0.02443 | +0.00033 |
| 5 | cost_aware | 4 | paired | -0.02443 | +0.00033 |
| 5 | diversity_selection | 4 | paired | -0.02443 | +0.00033 |
| 5 | dynamic_selection | 4 | paired | -0.15895 | -0.00785 |
| 5 | equal_weights | 4 | paired | -0.15895 | -0.00785 |
| 5 | exhaustive_selection | 4 | paired | -0.02443 | +0.00033 |
| 5 | forward_selection | 4 | paired | -0.02443 | +0.00033 |
| 5 | learned_weights | 4 | paired | -0.11030 | -0.00398 |
| 5 | stacking | 4 | paired | -0.01578 | +0.00044 |
| 5 | threshold | 4 | paired | -0.06417 | -0.00088 |
| 5 | top_k | 4 | paired | -0.02443 | +0.00033 |
| 6 | – | 4 | paired | -0.15901 | -0.00807 |
| 8 | backward_elimination | 2 | paired | -0.04749 | -0.00265 |
| 8 | best_party | 2 | paired | -0.04749 | -0.00265 |
| 8 | cost_aware | 2 | paired | -0.04749 | -0.00265 |
| 8 | diversity_selection | 2 | paired | -0.04749 | -0.00265 |
| 8 | dynamic_selection | 2 | paired | -0.17623 | -0.01062 |
| 8 | equal_weights | 2 | paired | -0.17429 | -0.01039 |
| 8 | exhaustive_selection | 2 | paired | -0.04749 | -0.00265 |
| 8 | forward_selection | 2 | paired | -0.04749 | -0.00265 |
| 8 | learned_weights | 2 | paired | -0.13567 | -0.00807 |
| 8 | stacking | 2 | paired | -0.02956 | -0.00199 |
| 8 | threshold | 2 | paired | -0.10800 | -0.00608 |
| 8 | top_k | 2 | paired | -0.04749 | -0.00265 |
| 9 | – | 7 | paired | -0.16986 | -0.01117 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03611 | -0.00147 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03611 | -0.00147 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13651 | -0.00870 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03611 | -0.00147 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10021 | -0.00483 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16861 | -0.00977 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17023 | -0.00995 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03611 | -0.00147 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03611 | -0.00147 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03611 | -0.00147 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12936 | -0.00678 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02770 | -0.00173 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03611 | -0.00147 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0154 | 0.0357 | – | 180224 | – |
| 2 | – | – | 0.4057 | 0.0537 | – | – | – |
| 3 | – | – | 0.8080 | – | backward_elimination 0.0286, best_party 0.0383, cost_aware 0.0400, diversity_selection 0.0378, dynamic_selection 0.1969, equal_weights 0.1806, exhaustive_selection 0.0406, forward_selection 0.0450, learned_weights 0.1904, stacking 0.2258, threshold 0.1061, top_k 0.0395 | 5570560 | – |
| 4 | – | – | 1.0216 | 0.0562 | – | – | – |
| 5 | – | – | 0.9674 | – | backward_elimination 0.0354, best_party 0.0313, cost_aware 0.0266, diversity_selection 0.0285, dynamic_selection 0.1375, equal_weights 0.1545, exhaustive_selection 0.0314, forward_selection 0.0335, learned_weights 0.1469, stacking 0.1309, threshold 0.0564, top_k 0.0319 | 5656576 | – |
| 6 | – | – | 0.0170 | 0.0349 | – | 450560 | – |
| 7 | – | – | 0.4396 | 0.0563 | – | – | – |
| 8 | – | – | 0.7322 | – | backward_elimination 0.0467, best_party 0.0403, cost_aware 0.0521, diversity_selection 0.0384, dynamic_selection 0.2700, equal_weights 0.2155, exhaustive_selection 0.0444, forward_selection 0.0349, learned_weights 0.1350, stacking 0.1935, threshold 0.0852, top_k 0.0299 | 6111232 | – |
| 9 | – | – | 0.0328 | 0.0328 | – | 462848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
