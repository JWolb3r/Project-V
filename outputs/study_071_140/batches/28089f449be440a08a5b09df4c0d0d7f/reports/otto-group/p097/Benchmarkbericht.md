# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51084 | 0.67324 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51963 | 0.66718 |
| 4 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 5 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51963 | 0.66718 |
| 5 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58204 | 0.72802 |
| 5 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59048 | 0.73125 |
| 5 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66226 | 0.75275 |
| 5 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 5 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59140 | 0.73166 |
| 6 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59275 | 0.73360 |
| 6 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57065 | 0.70459 |
| 6 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57065 | 0.70459 |
| 6 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59275 | 0.73360 |
| 6 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58342 | 0.72940 |
| 6 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59275 | 0.73360 |
| 6 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59275 | 0.73360 |
| 6 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59275 | 0.73360 |
| 6 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58063 | 0.71485 |
| 6 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66204 | 0.75137 |
| 6 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57065 | 0.70459 |
| 6 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59275 | 0.73360 |
| 7 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 8 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.43581 | 0.60989 |
| 9 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |
| 9 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56405 | 0.68552 |
| 9 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |
| 9 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |
| 9 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58428 | 0.73077 |
| 9 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |
| 9 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |
| 9 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |
| 9 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59314 | 0.73037 |
| 9 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66814 | 0.75242 |
| 9 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |
| 9 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59776 | 0.73376 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.15344 | -0.07894 |
| 3 | – | 7 | paired | -0.14268 | -0.08751 |
| 5 | backward_elimination | 7 | paired | -0.07091 | -0.02303 |
| 5 | best_party | 7 | paired | -0.14268 | -0.08751 |
| 5 | cost_aware | 7 | paired | -0.07091 | -0.02303 |
| 5 | diversity_selection | 7 | paired | -0.07091 | -0.02303 |
| 5 | dynamic_selection | 7 | paired | -0.08028 | -0.02666 |
| 5 | equal_weights | 7 | paired | -0.07091 | -0.02303 |
| 5 | exhaustive_selection | 7 | paired | -0.07091 | -0.02303 |
| 5 | forward_selection | 7 | paired | -0.07091 | -0.02303 |
| 5 | learned_weights | 7 | paired | -0.07183 | -0.02343 |
| 5 | stacking | 7 | paired | -0.00006 | -0.00194 |
| 5 | threshold | 7 | paired | -0.07091 | -0.02303 |
| 5 | top_k | 7 | paired | -0.07091 | -0.02303 |
| 6 | backward_elimination | 4 | paired | -0.07810 | -0.02392 |
| 6 | best_party | 4 | paired | -0.10021 | -0.05293 |
| 6 | cost_aware | 4 | paired | -0.10021 | -0.05293 |
| 6 | diversity_selection | 4 | paired | -0.07810 | -0.02392 |
| 6 | dynamic_selection | 4 | paired | -0.08744 | -0.02812 |
| 6 | equal_weights | 4 | paired | -0.07810 | -0.02392 |
| 6 | exhaustive_selection | 4 | paired | -0.07810 | -0.02392 |
| 6 | forward_selection | 4 | paired | -0.07810 | -0.02392 |
| 6 | learned_weights | 4 | paired | -0.09022 | -0.04266 |
| 6 | stacking | 4 | paired | -0.00881 | -0.00614 |
| 6 | threshold | 4 | paired | -0.10021 | -0.05293 |
| 6 | top_k | 4 | paired | -0.07810 | -0.02392 |
| 8 | – | 4 | paired | -0.23504 | -0.14762 |
| 9 | backward_elimination | 2 | paired | -0.06652 | -0.01842 |
| 9 | best_party | 2 | paired | -0.10023 | -0.06666 |
| 9 | cost_aware | 2 | paired | -0.06652 | -0.01842 |
| 9 | diversity_selection | 2 | paired | -0.06652 | -0.01842 |
| 9 | dynamic_selection | 2 | paired | -0.08000 | -0.02141 |
| 9 | equal_weights | 2 | paired | -0.06652 | -0.01842 |
| 9 | exhaustive_selection | 2 | paired | -0.06652 | -0.01842 |
| 9 | forward_selection | 2 | paired | -0.06652 | -0.01842 |
| 9 | learned_weights | 2 | paired | -0.07114 | -0.02182 |
| 9 | stacking | 2 | paired | +0.00386 | +0.00024 |
| 9 | threshold | 2 | paired | -0.06652 | -0.01842 |
| 9 | top_k | 2 | paired | -0.06652 | -0.01842 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07773 | -0.02930 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00167 | -0.00261 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07921 | -0.03146 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.11438 | -0.06903 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07921 | -0.03146 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07185 | -0.02179 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08257 | -0.02540 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.17706 | -0.10469 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0068 | 0.0303 | – | – | – |
| 2 | – | – | 12.4636 | 0.0416 | – | – | – |
| 3 | – | – | 0.0070 | 0.0286 | – | – | – |
| 4 | – | – | 11.3299 | 0.0414 | – | – | – |
| 5 | – | – | 8.2732 | – | backward_elimination 0.0395, best_party 0.0203, cost_aware 0.0370, diversity_selection 0.0374, dynamic_selection 0.0388, equal_weights 0.0383, exhaustive_selection 0.0396, forward_selection 0.0388, learned_weights 0.0397, stacking 0.0404, threshold 0.0393, top_k 0.0391 | – | – |
| 6 | – | – | 8.5634 | – | backward_elimination 0.0400, best_party 0.0202, cost_aware 0.0196, diversity_selection 0.0383, dynamic_selection 0.0406, equal_weights 0.0386, exhaustive_selection 0.0380, forward_selection 0.0528, learned_weights 0.0384, stacking 0.0382, threshold 0.0188, top_k 0.0373 | – | – |
| 7 | – | – | 12.2160 | 0.0411 | – | – | – |
| 8 | – | – | 0.0064 | 0.0293 | – | – | – |
| 9 | – | – | 8.0951 | – | backward_elimination 0.0377, best_party 0.0198, cost_aware 0.0376, diversity_selection 0.0380, dynamic_selection 0.0394, equal_weights 0.0378, exhaustive_selection 0.0377, forward_selection 0.0372, learned_weights 0.0372, stacking 0.0389, threshold 0.0385, top_k 0.0545 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
