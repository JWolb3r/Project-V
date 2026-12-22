# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 2 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56405 | 0.68552 |
| 2 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 2 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 2 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58428 | 0.73077 |
| 2 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 2 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 2 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 2 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59314 | 0.73037 |
| 2 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66814 | 0.75242 |
| 2 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 2 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59776 | 0.73376 |
| 3 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59275 | 0.73360 |
| 3 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57065 | 0.70459 |
| 3 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57065 | 0.70459 |
| 3 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59275 | 0.73360 |
| 3 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58342 | 0.72940 |
| 3 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59275 | 0.73360 |
| 3 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59275 | 0.73360 |
| 3 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59275 | 0.73360 |
| 3 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58063 | 0.71485 |
| 3 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66204 | 0.75137 |
| 3 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57065 | 0.70459 |
| 3 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59275 | 0.73360 |
| 4 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 4 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51963 | 0.66718 |
| 4 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 4 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 4 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58204 | 0.72802 |
| 4 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 4 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 4 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 4 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59048 | 0.73125 |
| 4 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66226 | 0.75275 |
| 4 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 4 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51084 | 0.67324 |
| 6 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.43581 | 0.60989 |
| 7 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51963 | 0.66718 |
| 8 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.06652 | -0.01842 |
| 2 | best_party | 1 | paired | -0.10023 | -0.06666 |
| 2 | cost_aware | 1 | paired | -0.06652 | -0.01842 |
| 2 | diversity_selection | 1 | paired | -0.06652 | -0.01842 |
| 2 | dynamic_selection | 1 | paired | -0.08000 | -0.02141 |
| 2 | equal_weights | 1 | paired | -0.06652 | -0.01842 |
| 2 | exhaustive_selection | 1 | paired | -0.06652 | -0.01842 |
| 2 | forward_selection | 1 | paired | -0.06652 | -0.01842 |
| 2 | learned_weights | 1 | paired | -0.07114 | -0.02182 |
| 2 | stacking | 1 | paired | +0.00386 | +0.00024 |
| 2 | threshold | 1 | paired | -0.06652 | -0.01842 |
| 2 | top_k | 1 | paired | -0.06652 | -0.01842 |
| 3 | backward_elimination | 8 | paired | -0.07810 | -0.02392 |
| 3 | best_party | 8 | paired | -0.10021 | -0.05293 |
| 3 | cost_aware | 8 | paired | -0.10021 | -0.05293 |
| 3 | diversity_selection | 8 | paired | -0.07810 | -0.02392 |
| 3 | dynamic_selection | 8 | paired | -0.08744 | -0.02812 |
| 3 | equal_weights | 8 | paired | -0.07810 | -0.02392 |
| 3 | exhaustive_selection | 8 | paired | -0.07810 | -0.02392 |
| 3 | forward_selection | 8 | paired | -0.07810 | -0.02392 |
| 3 | learned_weights | 8 | paired | -0.09022 | -0.04266 |
| 3 | stacking | 8 | paired | -0.00881 | -0.00614 |
| 3 | threshold | 8 | paired | -0.10021 | -0.05293 |
| 3 | top_k | 8 | paired | -0.07810 | -0.02392 |
| 4 | backward_elimination | 9 | paired | -0.07091 | -0.02303 |
| 4 | best_party | 9 | paired | -0.14268 | -0.08751 |
| 4 | cost_aware | 9 | paired | -0.07091 | -0.02303 |
| 4 | diversity_selection | 9 | paired | -0.07091 | -0.02303 |
| 4 | dynamic_selection | 9 | paired | -0.08028 | -0.02666 |
| 4 | equal_weights | 9 | paired | -0.07091 | -0.02303 |
| 4 | exhaustive_selection | 9 | paired | -0.07091 | -0.02303 |
| 4 | forward_selection | 9 | paired | -0.07091 | -0.02303 |
| 4 | learned_weights | 9 | paired | -0.07183 | -0.02343 |
| 4 | stacking | 9 | paired | -0.00006 | -0.00194 |
| 4 | threshold | 9 | paired | -0.07091 | -0.02303 |
| 4 | top_k | 9 | paired | -0.07091 | -0.02303 |
| 5 | – | 1 | paired | -0.15344 | -0.07894 |
| 6 | – | 8 | paired | -0.23504 | -0.14762 |
| 7 | – | 9 | paired | -0.14268 | -0.08751 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.17706 | -0.10469 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07921 | -0.03146 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08257 | -0.02540 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.00167 | -0.00261 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07773 | -0.02930 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.11438 | -0.06903 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07921 | -0.03146 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.6989 | 0.0434 | – | – | – |
| 2 | – | – | 7.6843 | – | backward_elimination 0.0411, best_party 0.0205, cost_aware 0.0390, diversity_selection 0.0388, dynamic_selection 0.0445, equal_weights 0.0537, exhaustive_selection 0.0390, forward_selection 0.0387, learned_weights 0.0378, stacking 0.0397, threshold 0.0377, top_k 0.0378 | – | – |
| 3 | – | – | 8.2585 | – | backward_elimination 0.0384, best_party 0.0186, cost_aware 0.0190, diversity_selection 0.0383, dynamic_selection 0.0395, equal_weights 0.0374, exhaustive_selection 0.0370, forward_selection 0.0381, learned_weights 0.0376, stacking 0.0386, threshold 0.0337, top_k 0.0371 | – | – |
| 4 | – | – | 8.0929 | – | backward_elimination 0.0380, best_party 0.0213, cost_aware 0.0401, diversity_selection 0.0396, dynamic_selection 0.0386, equal_weights 0.0371, exhaustive_selection 0.0367, forward_selection 0.0369, learned_weights 0.0365, stacking 0.0375, threshold 0.0365, top_k 0.0365 | – | – |
| 5 | – | – | 0.0074 | 0.0334 | – | – | – |
| 6 | – | – | 0.0063 | 0.0280 | – | – | – |
| 7 | – | – | 0.0080 | 0.0335 | – | – | – |
| 8 | – | – | 11.3279 | 0.0444 | – | – | – |
| 9 | – | – | 12.2405 | 0.0417 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
