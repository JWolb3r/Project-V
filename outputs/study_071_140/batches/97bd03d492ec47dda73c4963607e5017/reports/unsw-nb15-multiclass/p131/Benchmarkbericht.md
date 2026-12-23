# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32614 | 0.68469 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.44209 | 0.72921 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42011 | 0.73727 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46238 | 0.76732 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49797 | 0.75604 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35616 | 0.69779 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35266 | 0.69605 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50925 | 0.76217 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46653 | 0.74908 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46653 | 0.74908 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50925 | 0.76217 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.45742 | 0.73783 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48207 | 0.75714 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50925 | 0.76217 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50925 | 0.76217 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47891 | 0.75353 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47436 | 0.76623 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50925 | 0.76217 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50925 | 0.76217 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51560 | 0.76607 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51560 | 0.76607 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51560 | 0.76607 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51560 | 0.76607 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46154 | 0.73752 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48790 | 0.75820 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51560 | 0.76607 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51560 | 0.76607 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51477 | 0.76940 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47098 | 0.77149 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51623 | 0.76912 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51560 | 0.76607 |
| 8 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.19438 | -0.07621 |
| 3 | backward_elimination | 8 | paired | -0.02338 | -0.00522 |
| 3 | best_party | 8 | paired | -0.02338 | -0.00522 |
| 3 | cost_aware | 8 | paired | -0.02338 | -0.00522 |
| 3 | diversity_selection | 8 | paired | -0.02338 | -0.00522 |
| 3 | dynamic_selection | 8 | paired | -0.07926 | -0.03205 |
| 3 | equal_weights | 8 | paired | -0.10125 | -0.02399 |
| 3 | exhaustive_selection | 8 | paired | -0.02338 | -0.00522 |
| 3 | forward_selection | 8 | paired | -0.02338 | -0.00522 |
| 3 | learned_weights | 8 | paired | -0.02338 | -0.00522 |
| 3 | stacking | 8 | paired | -0.05897 | +0.00606 |
| 3 | threshold | 8 | paired | -0.02338 | -0.00522 |
| 3 | top_k | 8 | paired | -0.02338 | -0.00522 |
| 4 | – | 8 | paired | -0.16519 | -0.06347 |
| 5 | – | 9 | paired | -0.16251 | -0.06601 |
| 6 | backward_elimination | 1 | paired | -0.01128 | +0.00127 |
| 6 | best_party | 1 | paired | -0.05399 | -0.01182 |
| 6 | cost_aware | 1 | paired | -0.05399 | -0.01182 |
| 6 | diversity_selection | 1 | paired | -0.01128 | +0.00127 |
| 6 | dynamic_selection | 1 | paired | -0.06311 | -0.02307 |
| 6 | equal_weights | 1 | paired | -0.03845 | -0.00376 |
| 6 | exhaustive_selection | 1 | paired | -0.01128 | +0.00127 |
| 6 | forward_selection | 1 | paired | -0.01128 | +0.00127 |
| 6 | learned_weights | 1 | paired | -0.04161 | -0.00737 |
| 6 | stacking | 1 | paired | -0.04617 | +0.00533 |
| 6 | threshold | 1 | paired | -0.01128 | +0.00127 |
| 6 | top_k | 1 | paired | -0.01128 | +0.00127 |
| 7 | backward_elimination | 9 | paired | +0.00042 | +0.00401 |
| 7 | best_party | 9 | paired | +0.00042 | +0.00401 |
| 7 | cost_aware | 9 | paired | +0.00042 | +0.00401 |
| 7 | diversity_selection | 9 | paired | +0.00042 | +0.00401 |
| 7 | dynamic_selection | 9 | paired | -0.05364 | -0.02454 |
| 7 | equal_weights | 9 | paired | -0.02727 | -0.00387 |
| 7 | exhaustive_selection | 9 | paired | +0.00042 | +0.00401 |
| 7 | forward_selection | 9 | paired | +0.00042 | +0.00401 |
| 7 | learned_weights | 9 | paired | -0.00040 | +0.00733 |
| 7 | stacking | 9 | paired | -0.04419 | +0.00943 |
| 7 | threshold | 9 | paired | +0.00106 | +0.00706 |
| 7 | top_k | 9 | paired | +0.00042 | +0.00401 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | +0.00002 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02180 | -0.00175 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | +0.00002 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05566 | -0.01054 |
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01120 | +0.00104 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | +0.00002 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17403 | -0.06856 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | +0.00002 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04978 | +0.00694 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02565 | -0.00434 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02565 | -0.00434 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06533 | -0.02655 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01141 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.0480 | 1.9107 | – | – | – |
| 2 | – | – | 0.0208 | 1.9400 | – | – | – |
| 3 | – | – | 20.4115 | – | backward_elimination 1.9881, best_party 1.9510, cost_aware 1.8630, diversity_selection 1.7617, dynamic_selection 5.5145, equal_weights 5.7433, exhaustive_selection 1.9139, forward_selection 1.8977, learned_weights 5.5693, stacking 5.3710, threshold 1.9269, top_k 1.9874 | – | – |
| 4 | – | – | 0.0185 | 1.9103 | – | – | – |
| 5 | – | – | 0.0175 | 1.8156 | – | – | – |
| 6 | – | – | 19.7063 | – | backward_elimination 3.8810, best_party 1.8778, cost_aware 1.8847, diversity_selection 3.5432, dynamic_selection 5.3233, equal_weights 5.3428, exhaustive_selection 3.5949, forward_selection 3.6120, learned_weights 5.3055, stacking 5.2815, threshold 3.4428, top_k 4.7570 | – | – |
| 7 | – | – | 19.1221 | – | backward_elimination 1.9765, best_party 1.9108, cost_aware 1.7851, diversity_selection 1.7620, dynamic_selection 5.3802, equal_weights 5.2106, exhaustive_selection 1.7527, forward_selection 1.7492, learned_weights 5.2670, stacking 5.3428, threshold 3.5373, top_k 1.7627 | – | – |
| 8 | – | – | 20.1717 | 2.0571 | – | – | – |
| 9 | – | – | 18.4564 | 1.8870 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
