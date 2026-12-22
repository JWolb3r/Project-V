# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 2 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 2 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60763 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61040 | 0.89119 |
| 2 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 6 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60803 | 0.89141 |
| 6 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60437 | 0.89196 |
| 7 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 8 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60962 | 0.89185 |
| 8 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61573 | 0.89174 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01312 | +0.00044 |
| 2 | backward_elimination | 5 | paired | -0.00153 | +0.00044 |
| 2 | best_party | 5 | paired | -0.00153 | +0.00044 |
| 2 | cost_aware | 5 | paired | -0.00153 | +0.00044 |
| 2 | diversity_selection | 5 | paired | -0.00153 | +0.00044 |
| 2 | dynamic_selection | 5 | paired | -0.14444 | -0.00807 |
| 2 | equal_weights | 5 | paired | -0.14444 | -0.00807 |
| 2 | exhaustive_selection | 5 | paired | -0.00153 | +0.00044 |
| 2 | forward_selection | 5 | paired | -0.00153 | +0.00044 |
| 2 | learned_weights | 5 | paired | -0.00575 | +0.00044 |
| 2 | stacking | 5 | paired | -0.00298 | +0.00011 |
| 2 | threshold | 5 | paired | -0.00153 | +0.00044 |
| 2 | top_k | 5 | paired | -0.00153 | +0.00044 |
| 4 | – | 5 | paired | -0.00153 | +0.00044 |
| 6 | backward_elimination | 3 | paired | -0.01312 | +0.00044 |
| 6 | best_party | 3 | paired | -0.01312 | +0.00044 |
| 6 | cost_aware | 3 | paired | -0.01312 | +0.00044 |
| 6 | diversity_selection | 3 | paired | -0.01312 | +0.00044 |
| 6 | dynamic_selection | 3 | paired | -0.14856 | -0.00851 |
| 6 | equal_weights | 3 | paired | -0.14856 | -0.00851 |
| 6 | exhaustive_selection | 3 | paired | -0.01312 | +0.00044 |
| 6 | forward_selection | 3 | paired | -0.01312 | +0.00044 |
| 6 | learned_weights | 3 | paired | -0.01312 | +0.00044 |
| 6 | stacking | 3 | paired | -0.00947 | -0.00011 |
| 6 | threshold | 3 | paired | -0.01312 | +0.00044 |
| 6 | top_k | 3 | paired | -0.01312 | +0.00044 |
| 8 | backward_elimination | 7 | paired | -0.00702 | +0.00077 |
| 8 | best_party | 7 | paired | -0.00702 | +0.00077 |
| 8 | cost_aware | 7 | paired | -0.00702 | +0.00077 |
| 8 | diversity_selection | 7 | paired | -0.00702 | +0.00077 |
| 8 | dynamic_selection | 7 | paired | -0.15382 | -0.00796 |
| 8 | equal_weights | 7 | paired | -0.15382 | -0.00796 |
| 8 | exhaustive_selection | 7 | paired | -0.00702 | +0.00077 |
| 8 | forward_selection | 7 | paired | -0.00702 | +0.00077 |
| 8 | learned_weights | 7 | paired | -0.00943 | +0.00133 |
| 8 | stacking | 7 | paired | -0.01313 | +0.00088 |
| 8 | threshold | 7 | paired | -0.00702 | +0.00077 |
| 8 | top_k | 7 | paired | -0.00702 | +0.00077 |
| 9 | – | 7 | paired | -0.00702 | +0.00077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00852 | +0.00029 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00943 | +0.00074 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00722 | +0.00055 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0033 | 0.0160 | – | – | – |
| 2 | – | – | 0.5276 | – | backward_elimination 0.0116, best_party 0.0106, cost_aware 0.0103, diversity_selection 0.0106, dynamic_selection 0.0508, equal_weights 0.0492, exhaustive_selection 0.0101, forward_selection 0.0100, learned_weights 0.0499, stacking 0.0496, threshold 0.0104, top_k 0.0104 | – | – |
| 3 | – | – | 0.2276 | 0.0222 | – | – | – |
| 4 | – | – | 0.0032 | 0.0171 | – | – | – |
| 5 | – | – | 0.2216 | 0.0212 | – | – | – |
| 6 | – | – | 0.5634 | – | backward_elimination 0.0105, best_party 0.0112, cost_aware 0.0103, diversity_selection 0.0102, dynamic_selection 0.0537, equal_weights 0.0525, exhaustive_selection 0.0104, forward_selection 0.0102, learned_weights 0.0528, stacking 0.0515, threshold 0.0103, top_k 0.0109 | – | – |
| 7 | – | – | 0.2213 | 0.0216 | – | – | – |
| 8 | – | – | 0.4952 | – | backward_elimination 0.0115, best_party 0.0105, cost_aware 0.0114, diversity_selection 0.0110, dynamic_selection 0.0527, equal_weights 0.0512, exhaustive_selection 0.0103, forward_selection 0.0110, learned_weights 0.0501, stacking 0.0516, threshold 0.0101, top_k 0.0113 | – | – |
| 9 | – | – | 0.0034 | 0.0163 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
