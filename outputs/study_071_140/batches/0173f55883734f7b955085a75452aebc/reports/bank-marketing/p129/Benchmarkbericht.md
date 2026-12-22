# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 2 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 2 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 2 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 2 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 2 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48853 | 0.88433 |
| 2 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54626 | 0.88809 |
| 2 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 2 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 2 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61845 | 0.89473 |
| 2 | bank-marketing | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63923 | 0.89318 |
| 2 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 2 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 3 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63792 | 0.89495 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 6 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 7 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 7 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 7 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 7 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59232 | 0.89229 |
| 7 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60896 | 0.89307 |
| 7 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 7 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 7 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60896 | 0.89307 |
| 7 | bank-marketing | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61850 | 0.89152 |
| 7 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60896 | 0.89307 |
| 7 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62105 | 0.89196 |
| 8 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 8 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 8 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 8 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 8 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53631 | 0.88831 |
| 8 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57928 | 0.89141 |
| 8 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 8 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 8 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58516 | 0.89174 |
| 8 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63026 | 0.89307 |
| 8 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57928 | 0.89141 |
| 8 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59982 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02806 | +0.00100 |
| 2 | backward_elimination | 9 | paired | -0.00652 | +0.00055 |
| 2 | best_party | 9 | paired | -0.00652 | +0.00055 |
| 2 | cost_aware | 9 | paired | -0.00652 | +0.00055 |
| 2 | diversity_selection | 9 | paired | -0.00652 | +0.00055 |
| 2 | dynamic_selection | 9 | paired | -0.15591 | -0.01006 |
| 2 | equal_weights | 9 | paired | -0.09819 | -0.00630 |
| 2 | exhaustive_selection | 9 | paired | -0.00652 | +0.00055 |
| 2 | forward_selection | 9 | paired | -0.00652 | +0.00055 |
| 2 | learned_weights | 9 | paired | -0.02600 | +0.00033 |
| 2 | stacking | 9 | paired | -0.00522 | -0.00122 |
| 2 | threshold | 9 | paired | -0.00652 | +0.00055 |
| 2 | top_k | 9 | paired | -0.00652 | +0.00055 |
| 3 | – | 9 | paired | -0.00652 | +0.00055 |
| 5 | – | 4 | paired | -0.02411 | -0.00166 |
| 7 | backward_elimination | 4 | paired | -0.02411 | -0.00166 |
| 7 | best_party | 4 | paired | -0.02411 | -0.00166 |
| 7 | cost_aware | 4 | paired | -0.02411 | -0.00166 |
| 7 | diversity_selection | 4 | paired | -0.02411 | -0.00166 |
| 7 | dynamic_selection | 4 | paired | -0.05284 | -0.00133 |
| 7 | equal_weights | 4 | paired | -0.03620 | -0.00055 |
| 7 | exhaustive_selection | 4 | paired | -0.02411 | -0.00166 |
| 7 | forward_selection | 4 | paired | -0.02411 | -0.00166 |
| 7 | learned_weights | 4 | paired | -0.03620 | -0.00055 |
| 7 | stacking | 4 | paired | -0.02666 | -0.00210 |
| 7 | threshold | 4 | paired | -0.03620 | -0.00055 |
| 7 | top_k | 4 | paired | -0.02411 | -0.00166 |
| 8 | backward_elimination | 6 | paired | -0.02806 | +0.00100 |
| 8 | best_party | 6 | paired | -0.02806 | +0.00100 |
| 8 | cost_aware | 6 | paired | -0.02806 | +0.00100 |
| 8 | diversity_selection | 6 | paired | -0.02806 | +0.00100 |
| 8 | dynamic_selection | 6 | paired | -0.09157 | -0.00254 |
| 8 | equal_weights | 6 | paired | -0.04860 | +0.00055 |
| 8 | exhaustive_selection | 6 | paired | -0.02806 | +0.00100 |
| 8 | forward_selection | 6 | paired | -0.02806 | +0.00100 |
| 8 | learned_weights | 6 | paired | -0.04273 | +0.00088 |
| 8 | stacking | 6 | paired | +0.00238 | +0.00221 |
| 8 | threshold | 6 | paired | -0.04860 | +0.00055 |
| 8 | top_k | 6 | paired | -0.02806 | +0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03044 | +0.00018 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03497 | +0.00022 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00984 | -0.00037 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.10011 | -0.00464 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01956 | -0.00004 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06099 | -0.00210 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0048 | 0.0267 | – | – | – |
| 2 | – | – | 0.2616 | – | backward_elimination 0.0221, best_party 0.0195, cost_aware 0.0193, diversity_selection 0.0191, dynamic_selection 0.0411, equal_weights 0.0393, exhaustive_selection 0.0192, forward_selection 0.0211, learned_weights 0.0377, stacking 0.0376, threshold 0.0194, top_k 0.0191 | – | – |
| 3 | – | – | 0.0046 | 0.0247 | – | – | – |
| 4 | – | – | 0.2769 | 0.0283 | – | – | – |
| 5 | – | – | 0.0047 | 0.0280 | – | – | – |
| 6 | – | – | 0.3065 | 0.0300 | – | – | – |
| 7 | – | – | 0.2593 | – | backward_elimination 0.0209, best_party 0.0209, cost_aware 0.0202, diversity_selection 0.0209, dynamic_selection 0.0425, equal_weights 0.0419, exhaustive_selection 0.0214, forward_selection 0.0213, learned_weights 0.0407, stacking 0.0407, threshold 0.0408, top_k 0.0215 | – | – |
| 8 | – | – | 0.2785 | – | backward_elimination 0.0232, best_party 0.0220, cost_aware 0.0223, diversity_selection 0.0225, dynamic_selection 0.0456, equal_weights 0.0445, exhaustive_selection 0.0221, forward_selection 0.0222, learned_weights 0.0415, stacking 0.0415, threshold 0.0419, top_k 0.0365 | – | – |
| 9 | – | – | 0.2726 | 0.0281 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
