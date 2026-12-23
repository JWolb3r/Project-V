# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50018 | 0.88522 |
| 3 | bank-marketing | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51598 | 0.88687 |
| 3 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51598 | 0.88687 |
| 3 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62685 | 0.89041 |
| 3 | bank-marketing | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51598 | 0.88687 |
| 3 | bank-marketing | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 4 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 4 | bank-marketing | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 4 | bank-marketing | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 4 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 4 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52143 | 0.88787 |
| 4 | bank-marketing | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52534 | 0.88787 |
| 4 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 4 | bank-marketing | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 4 | bank-marketing | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53114 | 0.88842 |
| 4 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61265 | 0.88964 |
| 4 | bank-marketing | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52534 | 0.88787 |
| 4 | bank-marketing | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 5 | bank-marketing | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60505 | 0.89207 |
| 6 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51275 | 0.88687 |
| 6 | bank-marketing | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52269 | 0.88743 |
| 6 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52519 | 0.88765 |
| 6 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61009 | 0.88964 |
| 6 | bank-marketing | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52269 | 0.88743 |
| 6 | bank-marketing | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.00153 | +0.00044 |
| 3 | backward_elimination | 9 | paired | -0.00957 | +0.00122 |
| 3 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 3 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 3 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 3 | dynamic_selection | 9 | paired | -0.12257 | -0.00575 |
| 3 | equal_weights | 9 | paired | -0.10677 | -0.00409 |
| 3 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 3 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 3 | learned_weights | 9 | paired | -0.10677 | -0.00409 |
| 3 | stacking | 9 | paired | +0.00410 | -0.00055 |
| 3 | threshold | 9 | paired | -0.10677 | -0.00409 |
| 3 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 4 | backward_elimination | 1 | paired | -0.01244 | +0.00055 |
| 4 | best_party | 1 | paired | -0.01244 | +0.00055 |
| 4 | cost_aware | 1 | paired | -0.01244 | +0.00055 |
| 4 | diversity_selection | 1 | paired | -0.01244 | +0.00055 |
| 4 | dynamic_selection | 1 | paired | -0.09607 | -0.00365 |
| 4 | equal_weights | 1 | paired | -0.09215 | -0.00365 |
| 4 | exhaustive_selection | 1 | paired | -0.01244 | +0.00055 |
| 4 | forward_selection | 1 | paired | -0.01244 | +0.00055 |
| 4 | learned_weights | 1 | paired | -0.08636 | -0.00310 |
| 4 | stacking | 1 | paired | -0.00484 | -0.00188 |
| 4 | threshold | 1 | paired | -0.09215 | -0.00365 |
| 4 | top_k | 1 | paired | -0.01244 | +0.00055 |
| 5 | – | 1 | paired | -0.01244 | +0.00055 |
| 6 | backward_elimination | 7 | paired | -0.00153 | +0.00044 |
| 6 | best_party | 7 | paired | -0.00153 | +0.00044 |
| 6 | cost_aware | 7 | paired | -0.00153 | +0.00044 |
| 6 | diversity_selection | 7 | paired | -0.00153 | +0.00044 |
| 6 | dynamic_selection | 7 | paired | -0.10063 | -0.00420 |
| 6 | equal_weights | 7 | paired | -0.09069 | -0.00365 |
| 6 | exhaustive_selection | 7 | paired | -0.00153 | +0.00044 |
| 6 | forward_selection | 7 | paired | -0.00153 | +0.00044 |
| 6 | learned_weights | 7 | paired | -0.08819 | -0.00343 |
| 6 | stacking | 7 | paired | -0.00329 | -0.00144 |
| 6 | threshold | 7 | paired | -0.09069 | -0.00365 |
| 6 | top_k | 7 | paired | -0.00153 | +0.00044 |
| 8 | – | 9 | paired | -0.00957 | +0.00122 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10642 | -0.00453 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09377 | -0.00354 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00134 | -0.00129 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09653 | -0.00380 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09653 | -0.00380 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00785 | +0.00074 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2117 | 0.0203 | – | – | – |
| 2 | – | – | 0.0032 | 0.0173 | – | – | – |
| 3 | – | – | 0.2126 | – | backward_elimination 0.0117, best_party 0.0105, cost_aware 0.0112, diversity_selection 0.0103, dynamic_selection 0.0219, equal_weights 0.0212, exhaustive_selection 0.0102, forward_selection 0.0102, learned_weights 0.0214, stacking 0.0208, threshold 0.0207, top_k 0.0104 | – | – |
| 4 | – | – | 0.2190 | – | backward_elimination 0.0110, best_party 0.0103, cost_aware 0.0110, diversity_selection 0.0111, dynamic_selection 0.0224, equal_weights 0.0212, exhaustive_selection 0.0104, forward_selection 0.0104, learned_weights 0.0212, stacking 0.0211, threshold 0.0210, top_k 0.0104 | – | – |
| 5 | – | – | 0.0030 | 0.0153 | – | – | – |
| 6 | – | – | 0.2244 | – | backward_elimination 0.0117, best_party 0.0108, cost_aware 0.0121, diversity_selection 0.0136, dynamic_selection 0.0215, equal_weights 0.0214, exhaustive_selection 0.0152, forward_selection 0.0117, learned_weights 0.0226, stacking 0.0207, threshold 0.0216, top_k 0.0117 | – | – |
| 7 | – | – | 0.2086 | 0.0205 | – | – | – |
| 8 | – | – | 0.0030 | 0.0147 | – | – | – |
| 9 | – | – | 0.2074 | 0.0201 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
