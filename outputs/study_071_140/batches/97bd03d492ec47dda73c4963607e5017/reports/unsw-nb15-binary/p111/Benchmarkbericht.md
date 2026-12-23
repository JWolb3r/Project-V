# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 3 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70047 | 0.72942 |
| 4 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84052 | 0.85326 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84052 | 0.85326 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84052 | 0.85326 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83633 | 0.84850 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81138 | 0.82221 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79736 | 0.80700 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84052 | 0.85326 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84052 | 0.85326 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83479 | 0.84702 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83492 | 0.84694 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84052 | 0.85326 |
| 5 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84052 | 0.85326 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82091 | 0.83091 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83180 | 0.84818 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82808 | 0.83993 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82091 | 0.83091 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81743 | 0.82999 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80660 | 0.81604 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82091 | 0.83091 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82091 | 0.83091 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80193 | 0.81525 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84061 | 0.85226 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82091 | 0.83091 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82091 | 0.83091 |
| 7 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69948 | 0.71929 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81649 | 0.82656 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81882 | 0.83525 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81649 | 0.82656 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81649 | 0.82656 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80904 | 0.82295 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77581 | 0.78354 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81649 | 0.82656 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81649 | 0.82656 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78310 | 0.79297 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83575 | 0.84733 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77581 | 0.78354 |
| 8 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81649 | 0.82656 |
| 9 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73094 | 0.74610 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.16571 | -0.14597 |
| 5 | backward_elimination | 1 | paired | -0.02566 | -0.02213 |
| 5 | best_party | 1 | paired | -0.02566 | -0.02213 |
| 5 | cost_aware | 1 | paired | -0.02566 | -0.02213 |
| 5 | diversity_selection | 1 | paired | -0.02985 | -0.02690 |
| 5 | dynamic_selection | 1 | paired | -0.05480 | -0.05318 |
| 5 | equal_weights | 1 | paired | -0.06882 | -0.06839 |
| 5 | exhaustive_selection | 1 | paired | -0.02566 | -0.02213 |
| 5 | forward_selection | 1 | paired | -0.02566 | -0.02213 |
| 5 | learned_weights | 1 | paired | -0.03139 | -0.02837 |
| 5 | stacking | 1 | paired | -0.03126 | -0.02845 |
| 5 | threshold | 1 | paired | -0.02566 | -0.02213 |
| 5 | top_k | 1 | paired | -0.02566 | -0.02213 |
| 6 | backward_elimination | 2 | paired | -0.04510 | -0.04429 |
| 6 | best_party | 2 | paired | -0.03421 | -0.02701 |
| 6 | cost_aware | 2 | paired | -0.03793 | -0.03526 |
| 6 | diversity_selection | 2 | paired | -0.04510 | -0.04429 |
| 6 | dynamic_selection | 2 | paired | -0.04858 | -0.04520 |
| 6 | equal_weights | 2 | paired | -0.05941 | -0.05915 |
| 6 | exhaustive_selection | 2 | paired | -0.04510 | -0.04429 |
| 6 | forward_selection | 2 | paired | -0.04510 | -0.04429 |
| 6 | learned_weights | 2 | paired | -0.06408 | -0.05995 |
| 6 | stacking | 2 | paired | -0.02540 | -0.02293 |
| 6 | threshold | 2 | paired | -0.04510 | -0.04429 |
| 6 | top_k | 2 | paired | -0.04510 | -0.04429 |
| 7 | – | 4 | paired | -0.16636 | -0.15585 |
| 8 | backward_elimination | 4 | paired | -0.04935 | -0.04859 |
| 8 | best_party | 4 | paired | -0.04702 | -0.03989 |
| 8 | cost_aware | 4 | paired | -0.04935 | -0.04859 |
| 8 | diversity_selection | 4 | paired | -0.04935 | -0.04859 |
| 8 | dynamic_selection | 4 | paired | -0.05680 | -0.05219 |
| 8 | equal_weights | 4 | paired | -0.09003 | -0.09160 |
| 8 | exhaustive_selection | 4 | paired | -0.04935 | -0.04859 |
| 8 | forward_selection | 4 | paired | -0.04935 | -0.04859 |
| 8 | learned_weights | 4 | paired | -0.08274 | -0.08217 |
| 8 | stacking | 4 | paired | -0.03010 | -0.02781 |
| 8 | threshold | 4 | paired | -0.09003 | -0.09160 |
| 8 | top_k | 4 | paired | -0.04935 | -0.04859 |
| 9 | – | 2 | paired | -0.13507 | -0.12909 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07275 | -0.07305 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03765 | -0.03533 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04004 | -0.03833 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04143 | -0.03992 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03563 | -0.02968 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05340 | -0.05019 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04004 | -0.03833 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05360 | -0.05267 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05941 | -0.05683 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15571 | -0.14364 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02892 | -0.02640 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04004 | -0.03833 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04004 | -0.03833 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.7316 | 0.4639 | – | – | – |
| 2 | – | – | 4.8665 | 0.4087 | – | – | – |
| 3 | – | – | 0.0076 | 0.2855 | – | – | – |
| 4 | – | – | 19.5670 | 0.5251 | – | – | – |
| 5 | – | – | 2.9943 | – | backward_elimination 0.2851, best_party 0.2427, cost_aware 0.2502, diversity_selection 0.4875, dynamic_selection 1.2482, equal_weights 1.2182, exhaustive_selection 0.2588, forward_selection 0.2439, learned_weights 1.2566, stacking 1.2749, threshold 0.2551, top_k 0.2905 | – | – |
| 6 | – | – | 2.6362 | – | backward_elimination 1.0623, best_party 0.2605, cost_aware 0.5501, diversity_selection 1.0085, dynamic_selection 1.3336, equal_weights 1.3372, exhaustive_selection 1.0525, forward_selection 1.2156, learned_weights 1.5419, stacking 1.3228, threshold 1.0311, top_k 0.9628 | – | – |
| 7 | – | – | 0.0084 | 0.2981 | – | – | – |
| 8 | – | – | 3.2569 | – | backward_elimination 1.2831, best_party 0.3092, cost_aware 0.9477, diversity_selection 0.9904, dynamic_selection 1.3862, equal_weights 1.3550, exhaustive_selection 1.1460, forward_selection 1.1682, learned_weights 1.3037, stacking 1.3203, threshold 1.5463, top_k 1.1684 | – | – |
| 9 | – | – | 0.0105 | 0.3499 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
