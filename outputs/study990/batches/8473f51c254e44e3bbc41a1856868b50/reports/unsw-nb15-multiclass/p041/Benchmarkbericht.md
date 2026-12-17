# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20303 | 0.51168 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.18270 | 0.51224 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.18491 | 0.46826 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50601 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25896 | 0.63469 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.15997 | 0.31856 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20154 | 0.50602 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20178 | 0.50054 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19321 | 0.52353 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19210 | 0.47219 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25846 | 0.64478 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20029 | 0.50117 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19916 | 0.50828 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20098 | 0.49506 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20098 | 0.49506 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19916 | 0.50828 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19293 | 0.51437 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19648 | 0.47556 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19916 | 0.50828 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19916 | 0.50828 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19566 | 0.47704 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24192 | 0.61677 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19916 | 0.50828 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19916 | 0.50828 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00974 | -0.02289 |
| 1 | best_party | 9 | paired | -0.00974 | -0.02289 |
| 1 | cost_aware | 9 | paired | -0.00974 | -0.02289 |
| 1 | diversity_selection | 9 | paired | -0.00826 | -0.01723 |
| 1 | dynamic_selection | 9 | paired | -0.02859 | -0.01667 |
| 1 | equal_weights | 9 | paired | -0.02637 | -0.06065 |
| 1 | exhaustive_selection | 9 | paired | -0.00974 | -0.02289 |
| 1 | forward_selection | 9 | paired | -0.00974 | -0.02289 |
| 1 | learned_weights | 9 | paired | -0.00974 | -0.02290 |
| 1 | stacking | 9 | paired | +0.04767 | +0.10578 |
| 1 | threshold | 9 | paired | -0.00974 | -0.02289 |
| 1 | top_k | 9 | paired | -0.00974 | -0.02289 |
| 3 | – | 2 | paired | -0.05339 | -0.20717 |
| 4 | – | 7 | paired | -0.01161 | -0.02407 |
| 5 | – | 9 | paired | -0.00974 | -0.02289 |
| 6 | backward_elimination | 7 | paired | -0.01161 | -0.02407 |
| 6 | best_party | 7 | paired | -0.01161 | -0.02407 |
| 6 | cost_aware | 7 | paired | -0.01161 | -0.02407 |
| 6 | diversity_selection | 7 | paired | -0.01012 | -0.02469 |
| 6 | dynamic_selection | 7 | paired | -0.01869 | -0.00171 |
| 6 | equal_weights | 7 | paired | -0.01980 | -0.05304 |
| 6 | exhaustive_selection | 7 | paired | -0.01161 | -0.02407 |
| 6 | forward_selection | 7 | paired | -0.01161 | -0.02407 |
| 6 | learned_weights | 7 | paired | -0.01160 | -0.02406 |
| 6 | stacking | 7 | paired | +0.04656 | +0.11954 |
| 6 | threshold | 7 | paired | -0.01161 | -0.02407 |
| 6 | top_k | 7 | paired | -0.01161 | -0.02407 |
| 8 | backward_elimination | 2 | paired | -0.01420 | -0.01745 |
| 8 | best_party | 2 | paired | -0.01238 | -0.03067 |
| 8 | cost_aware | 2 | paired | -0.01238 | -0.03067 |
| 8 | diversity_selection | 2 | paired | -0.01420 | -0.01745 |
| 8 | dynamic_selection | 2 | paired | -0.02043 | -0.01136 |
| 8 | equal_weights | 2 | paired | -0.01688 | -0.05017 |
| 8 | exhaustive_selection | 2 | paired | -0.01420 | -0.01745 |
| 8 | forward_selection | 2 | paired | -0.01420 | -0.01745 |
| 8 | learned_weights | 2 | paired | -0.01770 | -0.04869 |
| 8 | stacking | 2 | paired | +0.02856 | +0.09104 |
| 8 | threshold | 2 | paired | -0.01420 | -0.01745 |
| 8 | top_k | 2 | paired | -0.01420 | -0.01745 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01086 | -0.01979 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01124 | -0.02588 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01185 | -0.02147 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04093 | +0.10546 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02102 | -0.05462 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02257 | -0.00991 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01124 | -0.02588 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01185 | -0.02147 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02491 | -0.08471 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01185 | -0.02147 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01185 | -0.02147 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01302 | -0.03188 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01185 | -0.02147 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6618 | – | backward_elimination 4.1458, best_party 5.0812, cost_aware 4.3735, diversity_selection 7.9204, dynamic_selection 12.7783, equal_weights 12.5994, exhaustive_selection 4.3592, forward_selection 3.9526, learned_weights 12.8926, stacking 13.1036, threshold 3.9286, top_k 4.0441 | 26337280 | – |
| 2 | – | – | 1.3628 | 8.8641 | – | – | – |
| 3 | – | – | 0.1418 | 4.1813 | – | 5615616 | – |
| 4 | – | – | 0.1831 | 4.4650 | – | 4050944 | – |
| 5 | – | – | 0.1654 | 4.0724 | – | 3358720 | – |
| 6 | – | – | 1.6447 | – | backward_elimination 3.8697, best_party 5.3112, cost_aware 4.4205, diversity_selection 8.7683, dynamic_selection 11.5355, equal_weights 10.5283, exhaustive_selection 3.8896, forward_selection 3.6177, learned_weights 11.8508, stacking 12.2927, threshold 4.1516, top_k 2.6486 | 25837568 | – |
| 7 | – | – | 1.3257 | 9.7332 | – | – | – |
| 8 | – | – | 1.6604 | – | backward_elimination 8.6953, best_party 3.9529, cost_aware 4.8501, diversity_selection 7.5091, dynamic_selection 10.9609, equal_weights 12.3618, exhaustive_selection 7.4982, forward_selection 7.6691, learned_weights 11.7704, stacking 10.8324, threshold 7.7865, top_k 7.6186 | 23298048 | – |
| 9 | – | – | 1.4004 | 9.5992 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
