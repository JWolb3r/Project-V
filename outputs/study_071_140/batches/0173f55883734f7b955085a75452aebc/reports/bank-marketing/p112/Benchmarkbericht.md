# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51173 | 0.88654 |
| 2 | bank-marketing | linear_svm | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60509 | 0.89074 |
| 2 | bank-marketing | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51815 | 0.88190 |
| 3 | bank-marketing | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53450 | 0.88886 |
| 3 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60829 | 0.89074 |
| 3 | bank-marketing | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47081 | 0.88300 |
| 5 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 5 | bank-marketing | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 5 | bank-marketing | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 5 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 5 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 5 | bank-marketing | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 5 | bank-marketing | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57694 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60749 | 0.89229 |
| 5 | bank-marketing | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 5 | bank-marketing | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61587 | 0.89185 |
| 6 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 7 | bank-marketing | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51815 | 0.88190 |
| 8 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 9 | bank-marketing | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.00153 | +0.00044 |
| 2 | best_party | 6 | paired | -0.00153 | +0.00044 |
| 2 | cost_aware | 6 | paired | -0.00153 | +0.00044 |
| 2 | diversity_selection | 6 | paired | -0.00153 | +0.00044 |
| 2 | dynamic_selection | 6 | paired | -0.14444 | -0.00807 |
| 2 | equal_weights | 6 | paired | -0.14444 | -0.00807 |
| 2 | exhaustive_selection | 6 | paired | -0.00153 | +0.00044 |
| 2 | forward_selection | 6 | paired | -0.00153 | +0.00044 |
| 2 | learned_weights | 6 | paired | -0.10165 | -0.00453 |
| 2 | stacking | 6 | paired | -0.00828 | -0.00033 |
| 2 | threshold | 6 | paired | -0.00153 | +0.00044 |
| 2 | top_k | 6 | paired | -0.00153 | +0.00044 |
| 3 | backward_elimination | 1 | paired | -0.09934 | -0.00962 |
| 3 | best_party | 1 | paired | -0.01312 | +0.00044 |
| 3 | cost_aware | 1 | paired | -0.01312 | +0.00044 |
| 3 | diversity_selection | 1 | paired | -0.01312 | +0.00044 |
| 3 | dynamic_selection | 1 | paired | -0.14856 | -0.00851 |
| 3 | equal_weights | 1 | paired | -0.14856 | -0.00851 |
| 3 | exhaustive_selection | 1 | paired | -0.01312 | +0.00044 |
| 3 | forward_selection | 1 | paired | -0.01312 | +0.00044 |
| 3 | learned_weights | 1 | paired | -0.08299 | -0.00265 |
| 3 | stacking | 1 | paired | -0.00920 | -0.00077 |
| 3 | threshold | 1 | paired | -0.01312 | +0.00044 |
| 3 | top_k | 1 | paired | -0.01312 | +0.00044 |
| 4 | – | 8 | paired | -0.15194 | -0.00796 |
| 5 | backward_elimination | 8 | paired | -0.00688 | +0.00088 |
| 5 | best_party | 8 | paired | -0.00688 | +0.00088 |
| 5 | cost_aware | 8 | paired | -0.00688 | +0.00088 |
| 5 | diversity_selection | 8 | paired | -0.00688 | +0.00088 |
| 5 | dynamic_selection | 8 | paired | -0.15382 | -0.00796 |
| 5 | equal_weights | 8 | paired | -0.15382 | -0.00796 |
| 5 | exhaustive_selection | 8 | paired | -0.00688 | +0.00088 |
| 5 | forward_selection | 8 | paired | -0.00688 | +0.00088 |
| 5 | learned_weights | 8 | paired | -0.04581 | +0.00000 |
| 5 | stacking | 8 | paired | -0.01526 | +0.00133 |
| 5 | threshold | 8 | paired | -0.00688 | +0.00088 |
| 5 | top_k | 8 | paired | -0.00688 | +0.00088 |
| 7 | – | 1 | paired | -0.09934 | -0.00962 |
| 9 | – | 6 | paired | -0.14444 | -0.00807 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07681 | -0.00240 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01092 | +0.00007 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00718 | +0.00059 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13191 | -0.00855 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00718 | +0.00059 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00718 | +0.00059 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00718 | +0.00059 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00718 | +0.00059 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03592 | -0.00276 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00718 | +0.00059 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00718 | +0.00059 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14894 | -0.00818 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2283 | 0.0235 | – | – | – |
| 2 | – | – | 0.5077 | – | backward_elimination 0.0089, best_party 0.0078, cost_aware 0.0073, diversity_selection 0.0079, dynamic_selection 0.0351, equal_weights 0.0333, exhaustive_selection 0.0078, forward_selection 0.0078, learned_weights 0.0329, stacking 0.0336, threshold 0.0079, top_k 0.0077 | – | – |
| 3 | – | – | 0.4676 | – | backward_elimination 0.0079, best_party 0.0087, cost_aware 0.0086, diversity_selection 0.0083, dynamic_selection 0.0348, equal_weights 0.0336, exhaustive_selection 0.0087, forward_selection 0.0085, learned_weights 0.0330, stacking 0.0330, threshold 0.0081, top_k 0.0082 | – | – |
| 4 | – | – | 0.0028 | 0.0132 | – | – | – |
| 5 | – | – | 0.4505 | – | backward_elimination 0.0078, best_party 0.0077, cost_aware 0.0078, diversity_selection 0.0078, dynamic_selection 0.0350, equal_weights 0.0330, exhaustive_selection 0.0078, forward_selection 0.0073, learned_weights 0.0326, stacking 0.0336, threshold 0.0078, top_k 0.0078 | – | – |
| 6 | – | – | 0.2248 | 0.0230 | – | – | – |
| 7 | – | – | 0.0027 | 0.0122 | – | – | – |
| 8 | – | – | 0.2244 | 0.0223 | – | – | – |
| 9 | – | – | 0.0031 | 0.0128 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
