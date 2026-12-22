# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85329 | 0.86402 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86054 | 0.87260 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86054 | 0.87260 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85329 | 0.86402 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87241 | 0.88396 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85358 | 0.86466 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85329 | 0.86402 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85329 | 0.86402 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86022 | 0.87223 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85977 | 0.87102 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86948 | 0.88124 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86948 | 0.88124 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 5 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77437 | 0.78328 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84907 | 0.85915 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86350 | 0.87643 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86350 | 0.87643 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84907 | 0.85915 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85416 | 0.86514 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83932 | 0.85002 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84907 | 0.85915 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84907 | 0.85915 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85997 | 0.87194 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85755 | 0.86848 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84907 | 0.85915 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84907 | 0.85915 |
| 7 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73338 | 0.74109 |
| 8 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73239 | 0.74201 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84567 | 0.85590 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85217 | 0.86527 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84567 | 0.85590 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84567 | 0.85590 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83020 | 0.84025 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82110 | 0.83137 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84567 | 0.85590 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84567 | 0.85590 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84700 | 0.85730 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84989 | 0.86043 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82110 | 0.83137 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84567 | 0.85590 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01255 | -0.01112 |
| 1 | best_party | 4 | paired | -0.00530 | -0.00254 |
| 1 | cost_aware | 4 | paired | -0.00530 | -0.00254 |
| 1 | diversity_selection | 4 | paired | -0.01255 | -0.01112 |
| 1 | dynamic_selection | 4 | paired | +0.00657 | +0.00882 |
| 1 | equal_weights | 4 | paired | -0.01226 | -0.01048 |
| 1 | exhaustive_selection | 4 | paired | -0.01255 | -0.01112 |
| 1 | forward_selection | 4 | paired | -0.01255 | -0.01112 |
| 1 | learned_weights | 4 | paired | -0.00562 | -0.00291 |
| 1 | stacking | 4 | paired | -0.00607 | -0.00412 |
| 1 | threshold | 4 | paired | +0.00364 | +0.00610 |
| 1 | top_k | 4 | paired | +0.00364 | +0.00610 |
| 5 | – | 2 | paired | -0.09181 | -0.09211 |
| 6 | backward_elimination | 3 | paired | -0.01694 | -0.01604 |
| 6 | best_party | 3 | paired | -0.00251 | +0.00124 |
| 6 | cost_aware | 3 | paired | -0.00251 | +0.00124 |
| 6 | diversity_selection | 3 | paired | -0.01694 | -0.01604 |
| 6 | dynamic_selection | 3 | paired | -0.01185 | -0.01005 |
| 6 | equal_weights | 3 | paired | -0.02669 | -0.02517 |
| 6 | exhaustive_selection | 3 | paired | -0.01694 | -0.01604 |
| 6 | forward_selection | 3 | paired | -0.01694 | -0.01604 |
| 6 | learned_weights | 3 | paired | -0.00604 | -0.00325 |
| 6 | stacking | 3 | paired | -0.00845 | -0.00671 |
| 6 | threshold | 3 | paired | -0.01694 | -0.01604 |
| 6 | top_k | 3 | paired | -0.01694 | -0.01604 |
| 7 | – | 4 | paired | -0.13246 | -0.13405 |
| 8 | – | 3 | paired | -0.13362 | -0.13319 |
| 9 | backward_elimination | 2 | paired | -0.02051 | -0.01949 |
| 9 | best_party | 2 | paired | -0.01401 | -0.01012 |
| 9 | cost_aware | 2 | paired | -0.02051 | -0.01949 |
| 9 | diversity_selection | 2 | paired | -0.02051 | -0.01949 |
| 9 | dynamic_selection | 2 | paired | -0.03598 | -0.03514 |
| 9 | equal_weights | 2 | paired | -0.04508 | -0.04402 |
| 9 | exhaustive_selection | 2 | paired | -0.02051 | -0.01949 |
| 9 | forward_selection | 2 | paired | -0.02051 | -0.01949 |
| 9 | learned_weights | 2 | paired | -0.01918 | -0.01810 |
| 9 | stacking | 2 | paired | -0.01629 | -0.01496 |
| 9 | threshold | 2 | paired | -0.04508 | -0.04402 |
| 9 | top_k | 2 | paired | -0.02051 | -0.01949 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01946 | -0.01799 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00944 | -0.00693 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01667 | -0.01555 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01375 | -0.01213 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01027 | -0.00860 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01127 | -0.00981 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00727 | -0.00381 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01028 | -0.00809 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11930 | -0.11978 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01667 | -0.01555 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01667 | -0.01555 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01667 | -0.01555 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02801 | -0.02656 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.7536 | – | backward_elimination 0.6814, best_party 0.1764, cost_aware 0.1511, diversity_selection 0.4238, dynamic_selection 0.6251, equal_weights 0.4863, exhaustive_selection 0.4116, forward_selection 0.4696, learned_weights 0.5120, stacking 0.5068, threshold 0.2971, top_k 0.2812 | – | – |
| 2 | – | – | 10.8966 | 0.5959 | – | – | – |
| 3 | – | – | 6.8015 | 0.4628 | – | – | – |
| 4 | – | – | 13.4481 | 0.4943 | – | – | – |
| 5 | – | – | 0.0110 | 0.1960 | – | – | – |
| 6 | – | – | 2.1452 | – | backward_elimination 0.7540, best_party 0.1349, cost_aware 0.1416, diversity_selection 0.4520, dynamic_selection 0.5925, equal_weights 0.5055, exhaustive_selection 0.3882, forward_selection 0.3943, learned_weights 0.4937, stacking 0.5440, threshold 0.3871, top_k 0.3919 | – | – |
| 7 | – | – | 0.0133 | 0.3271 | – | – | – |
| 8 | – | – | 0.0151 | 0.2195 | – | – | – |
| 9 | – | – | 2.1022 | – | backward_elimination 0.3961, best_party 0.1260, cost_aware 0.3684, diversity_selection 0.6198, dynamic_selection 0.7537, equal_weights 0.6313, exhaustive_selection 0.4265, forward_selection 0.4652, learned_weights 0.5737, stacking 0.5978, threshold 0.5431, top_k 0.4746 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
