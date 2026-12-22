# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51173 | 0.88654 |
| 1 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52542 | 0.88798 |
| 1 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58715 | 0.89030 |
| 1 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62169 | 0.89207 |
| 1 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 1 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56034 | 0.88035 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51612 | 0.88709 |
| 4 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52944 | 0.88820 |
| 4 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54007 | 0.88931 |
| 4 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62122 | 0.89052 |
| 4 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52944 | 0.88820 |
| 4 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 5 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 9 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50723 | 0.88588 |
| 9 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52112 | 0.88743 |
| 9 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52198 | 0.88754 |
| 9 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62553 | 0.89163 |
| 9 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52112 | 0.88743 |
| 9 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00153 | +0.00044 |
| 1 | best_party | 7 | paired | -0.00153 | +0.00044 |
| 1 | cost_aware | 7 | paired | -0.00153 | +0.00044 |
| 1 | diversity_selection | 7 | paired | -0.00153 | +0.00044 |
| 1 | dynamic_selection | 7 | paired | -0.10165 | -0.00453 |
| 1 | equal_weights | 7 | paired | -0.08795 | -0.00310 |
| 1 | exhaustive_selection | 7 | paired | -0.00153 | +0.00044 |
| 1 | forward_selection | 7 | paired | -0.00153 | +0.00044 |
| 1 | learned_weights | 7 | paired | -0.02622 | -0.00077 |
| 1 | stacking | 7 | paired | +0.00831 | +0.00100 |
| 1 | threshold | 7 | paired | -0.00153 | +0.00044 |
| 1 | top_k | 7 | paired | -0.00153 | +0.00044 |
| 2 | – | 8 | paired | -0.06241 | -0.01062 |
| 4 | backward_elimination | 3 | paired | -0.01312 | +0.00044 |
| 4 | best_party | 3 | paired | -0.01312 | +0.00044 |
| 4 | cost_aware | 3 | paired | -0.01312 | +0.00044 |
| 4 | diversity_selection | 3 | paired | -0.01312 | +0.00044 |
| 4 | dynamic_selection | 3 | paired | -0.10137 | -0.00442 |
| 4 | equal_weights | 3 | paired | -0.08805 | -0.00332 |
| 4 | exhaustive_selection | 3 | paired | -0.01312 | +0.00044 |
| 4 | forward_selection | 3 | paired | -0.01312 | +0.00044 |
| 4 | learned_weights | 3 | paired | -0.07742 | -0.00221 |
| 4 | stacking | 3 | paired | +0.00373 | -0.00100 |
| 4 | threshold | 3 | paired | -0.08805 | -0.00332 |
| 4 | top_k | 3 | paired | -0.01312 | +0.00044 |
| 5 | – | 3 | paired | -0.01312 | +0.00044 |
| 6 | – | 7 | paired | -0.00153 | +0.00044 |
| 9 | backward_elimination | 8 | paired | -0.00957 | +0.00122 |
| 9 | best_party | 8 | paired | -0.00957 | +0.00122 |
| 9 | cost_aware | 8 | paired | -0.00957 | +0.00122 |
| 9 | diversity_selection | 8 | paired | -0.00957 | +0.00122 |
| 9 | dynamic_selection | 8 | paired | -0.11552 | -0.00509 |
| 9 | equal_weights | 8 | paired | -0.10163 | -0.00354 |
| 9 | exhaustive_selection | 8 | paired | -0.00957 | +0.00122 |
| 9 | forward_selection | 8 | paired | -0.00957 | +0.00122 |
| 9 | learned_weights | 8 | paired | -0.10077 | -0.00343 |
| 9 | stacking | 8 | paired | +0.00278 | +0.00066 |
| 9 | threshold | 8 | paired | -0.10163 | -0.00354 |
| 9 | top_k | 8 | paired | -0.00957 | +0.00122 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06374 | -0.00214 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06814 | -0.00214 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02569 | -0.00324 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00494 | +0.00022 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09254 | -0.00332 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10618 | -0.00468 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00807 | +0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2236 | – | backward_elimination 0.0145, best_party 0.0127, cost_aware 0.0127, diversity_selection 0.0113, dynamic_selection 0.0216, equal_weights 0.0214, exhaustive_selection 0.0125, forward_selection 0.0135, learned_weights 0.0215, stacking 0.0208, threshold 0.0122, top_k 0.0117 | – | – |
| 2 | – | – | 0.0033 | 0.0163 | – | – | – |
| 3 | – | – | 0.2244 | 0.0230 | – | – | – |
| 4 | – | – | 0.2265 | – | backward_elimination 0.0115, best_party 0.0109, cost_aware 0.0104, diversity_selection 0.0100, dynamic_selection 0.0221, equal_weights 0.0206, exhaustive_selection 0.0102, forward_selection 0.0106, learned_weights 0.0220, stacking 0.0219, threshold 0.0202, top_k 0.0105 | – | – |
| 5 | – | – | 0.0034 | 0.0164 | – | – | – |
| 6 | – | – | 0.0035 | 0.0183 | – | – | – |
| 7 | – | – | 0.2192 | 0.0221 | – | – | – |
| 8 | – | – | 0.2171 | 0.0230 | – | – | – |
| 9 | – | – | 0.2210 | – | backward_elimination 0.0101, best_party 0.0103, cost_aware 0.0104, diversity_selection 0.0098, dynamic_selection 0.0230, equal_weights 0.0212, exhaustive_selection 0.0099, forward_selection 0.0105, learned_weights 0.0210, stacking 0.0207, threshold 0.0209, top_k 0.0105 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
