# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88902 | 0.89721 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88902 | 0.89721 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88902 | 0.89721 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89315 | 0.90147 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89294 | 0.90135 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90285 | 0.91163 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88902 | 0.89721 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88902 | 0.89721 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88902 | 0.89721 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89307 | 0.90143 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89115 | 0.89950 |
| 1 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88902 | 0.89721 |
| 2 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86165 | 0.87423 |
| 3 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40533 | 0.68072 |
| 4 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 5 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89869 | 0.90705 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88819 | 0.89634 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88819 | 0.89634 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89279 | 0.90110 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89161 | 0.89986 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89869 | 0.90733 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89869 | 0.90705 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89869 | 0.90705 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88819 | 0.89634 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89458 | 0.90285 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89128 | 0.89946 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88819 | 0.89634 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89524 | 0.90342 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88810 | 0.89627 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88810 | 0.89627 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89134 | 0.89974 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89232 | 0.90067 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89901 | 0.90767 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89524 | 0.90342 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89524 | 0.90342 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88810 | 0.89627 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89442 | 0.90267 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89172 | 0.89985 |
| 7 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89172 | 0.89985 |
| 8 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40533 | 0.68072 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00394 | -0.00395 |
| 1 | best_party | 9 | paired | -0.00394 | -0.00395 |
| 1 | cost_aware | 9 | paired | -0.00394 | -0.00395 |
| 1 | diversity_selection | 9 | paired | +0.00019 | +0.00031 |
| 1 | dynamic_selection | 9 | paired | -0.00002 | +0.00020 |
| 1 | equal_weights | 9 | paired | +0.00989 | +0.01048 |
| 1 | exhaustive_selection | 9 | paired | -0.00394 | -0.00395 |
| 1 | forward_selection | 9 | paired | -0.00394 | -0.00395 |
| 1 | learned_weights | 9 | paired | -0.00394 | -0.00395 |
| 1 | stacking | 9 | paired | +0.00011 | +0.00028 |
| 1 | threshold | 9 | paired | -0.00181 | -0.00165 |
| 1 | top_k | 9 | paired | -0.00394 | -0.00395 |
| 2 | – | 4 | paired | -0.03054 | -0.02611 |
| 3 | – | 9 | paired | -0.48763 | -0.22043 |
| 6 | backward_elimination | 5 | paired | +0.00561 | +0.00578 |
| 6 | best_party | 5 | paired | -0.00488 | -0.00492 |
| 6 | cost_aware | 5 | paired | -0.00488 | -0.00492 |
| 6 | diversity_selection | 5 | paired | -0.00029 | -0.00017 |
| 6 | dynamic_selection | 5 | paired | -0.00147 | -0.00141 |
| 6 | equal_weights | 5 | paired | +0.00561 | +0.00606 |
| 6 | exhaustive_selection | 5 | paired | +0.00561 | +0.00578 |
| 6 | forward_selection | 5 | paired | +0.00561 | +0.00578 |
| 6 | learned_weights | 5 | paired | -0.00488 | -0.00492 |
| 6 | stacking | 5 | paired | +0.00150 | +0.00159 |
| 6 | threshold | 5 | paired | -0.00180 | -0.00180 |
| 6 | top_k | 5 | paired | -0.00488 | -0.00492 |
| 7 | backward_elimination | 4 | paired | +0.00305 | +0.00308 |
| 7 | best_party | 4 | paired | -0.00409 | -0.00407 |
| 7 | cost_aware | 4 | paired | -0.00409 | -0.00407 |
| 7 | diversity_selection | 4 | paired | -0.00085 | -0.00060 |
| 7 | dynamic_selection | 4 | paired | +0.00013 | +0.00034 |
| 7 | equal_weights | 4 | paired | +0.00682 | +0.00733 |
| 7 | exhaustive_selection | 4 | paired | +0.00305 | +0.00308 |
| 7 | forward_selection | 4 | paired | +0.00305 | +0.00308 |
| 7 | learned_weights | 4 | paired | -0.00409 | -0.00407 |
| 7 | stacking | 4 | paired | +0.00223 | +0.00233 |
| 7 | threshold | 4 | paired | -0.00047 | -0.00048 |
| 7 | top_k | 4 | paired | -0.00047 | -0.00048 |
| 8 | – | 5 | paired | -0.48775 | -0.22054 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00032 | -0.00015 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00431 | -0.00431 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00431 | -0.00431 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00157 | +0.00164 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00157 | +0.00164 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00045 | -0.00029 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00310 | -0.00312 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00128 | +0.00140 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00744 | +0.00796 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33531 | -0.15569 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00431 | -0.00431 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00136 | -0.00131 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00157 | +0.00164 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.7860 | – | backward_elimination 0.7441, best_party 0.7012, cost_aware 0.7144, diversity_selection 1.1791, dynamic_selection 2.7437, equal_weights 2.5745, exhaustive_selection 0.7258, forward_selection 0.7243, learned_weights 2.6088, stacking 2.4981, threshold 1.4986, top_k 0.7386 | – | – |
| 2 | – | – | 0.0227 | 0.8394 | – | – | – |
| 3 | – | – | 0.0124 | 0.4586 | – | – | – |
| 4 | – | – | 4.0451 | 0.8970 | – | – | – |
| 5 | – | – | 4.0081 | 0.8719 | – | – | – |
| 6 | – | – | 10.8254 | – | backward_elimination 2.3150, best_party 0.7213, cost_aware 0.7011, diversity_selection 1.0723, dynamic_selection 2.7636, equal_weights 2.7142, exhaustive_selection 2.0964, forward_selection 2.1907, learned_weights 2.7336, stacking 2.7108, threshold 1.3514, top_k 0.7139 | – | – |
| 7 | – | – | 10.8173 | – | backward_elimination 1.7855, best_party 0.7156, cost_aware 0.7213, diversity_selection 1.1330, dynamic_selection 3.0168, equal_weights 3.0939, exhaustive_selection 2.0071, forward_selection 1.9403, learned_weights 4.3126, stacking 6.4570, threshold 1.2142, top_k 1.2195 | – | – |
| 8 | – | – | 0.0127 | 0.4751 | – | – | – |
| 9 | – | – | 3.9980 | 0.9220 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
