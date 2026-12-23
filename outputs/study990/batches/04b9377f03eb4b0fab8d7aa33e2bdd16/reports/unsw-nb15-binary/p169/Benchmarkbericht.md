# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 2 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87945 | 0.88803 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88080 | 0.89078 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88318 | 0.89357 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88199 | 0.89119 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88857 | 0.89775 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88318 | 0.89357 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88274 | 0.89139 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87945 | 0.88803 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87945 | 0.88803 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88274 | 0.89139 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88275 | 0.89143 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88538 | 0.89427 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88274 | 0.89139 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88274 | 0.89139 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87952 | 0.88810 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88219 | 0.89080 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88256 | 0.89125 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87945 | 0.88803 |
| 5 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 6 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88155 | 0.89081 |
| 7 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87742 | 0.88714 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89408 | 0.90313 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87742 | 0.88714 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87742 | 0.88714 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89408 | 0.90313 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89404 | 0.90332 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89173 | 0.90138 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89408 | 0.90313 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89408 | 0.90313 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88041 | 0.88985 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89055 | 0.89977 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89408 | 0.90313 |
| 8 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89408 | 0.90313 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00004 | +0.00003 |
| 3 | backward_elimination | 5 | paired | +0.00461 | +0.00532 |
| 3 | best_party | 5 | paired | +0.00461 | +0.00532 |
| 3 | cost_aware | 5 | paired | +0.00461 | +0.00532 |
| 3 | diversity_selection | 5 | paired | +0.00461 | +0.00532 |
| 3 | dynamic_selection | 5 | paired | +0.00386 | +0.00529 |
| 3 | equal_weights | 5 | paired | +0.00624 | +0.00808 |
| 3 | exhaustive_selection | 5 | paired | +0.00461 | +0.00532 |
| 3 | forward_selection | 5 | paired | +0.00461 | +0.00532 |
| 3 | learned_weights | 5 | paired | +0.00505 | +0.00570 |
| 3 | stacking | 5 | paired | +0.01163 | +0.01226 |
| 3 | threshold | 5 | paired | +0.00624 | +0.00808 |
| 3 | top_k | 5 | paired | +0.00461 | +0.00532 |
| 4 | backward_elimination | 1 | paired | +0.00333 | +0.00339 |
| 4 | best_party | 1 | paired | +0.00004 | +0.00003 |
| 4 | cost_aware | 1 | paired | +0.00004 | +0.00003 |
| 4 | diversity_selection | 1 | paired | +0.00333 | +0.00339 |
| 4 | dynamic_selection | 1 | paired | +0.00333 | +0.00343 |
| 4 | equal_weights | 1 | paired | +0.00596 | +0.00627 |
| 4 | exhaustive_selection | 1 | paired | +0.00333 | +0.00339 |
| 4 | forward_selection | 1 | paired | +0.00333 | +0.00339 |
| 4 | learned_weights | 1 | paired | +0.00011 | +0.00010 |
| 4 | stacking | 1 | paired | +0.00277 | +0.00279 |
| 4 | threshold | 1 | paired | +0.00314 | +0.00325 |
| 4 | top_k | 1 | paired | +0.00004 | +0.00003 |
| 6 | – | 5 | paired | +0.00461 | +0.00532 |
| 7 | – | 9 | paired | +0.00438 | +0.00569 |
| 8 | backward_elimination | 9 | paired | +0.02105 | +0.02168 |
| 8 | best_party | 9 | paired | +0.00438 | +0.00569 |
| 8 | cost_aware | 9 | paired | +0.00438 | +0.00569 |
| 8 | diversity_selection | 9 | paired | +0.02105 | +0.02168 |
| 8 | dynamic_selection | 9 | paired | +0.02101 | +0.02187 |
| 8 | equal_weights | 9 | paired | +0.01870 | +0.01993 |
| 8 | exhaustive_selection | 9 | paired | +0.02105 | +0.02168 |
| 8 | forward_selection | 9 | paired | +0.02105 | +0.02168 |
| 8 | learned_weights | 9 | paired | +0.00738 | +0.00840 |
| 8 | stacking | 9 | paired | +0.01752 | +0.01832 |
| 8 | threshold | 9 | paired | +0.02105 | +0.02168 |
| 8 | top_k | 9 | paired | +0.02105 | +0.02168 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00857 | +0.00901 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00966 | +0.01013 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01030 | +0.01143 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00966 | +0.01013 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | +0.00368 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00966 | +0.01013 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00418 | +0.00473 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01014 | +0.01100 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | +0.00368 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00940 | +0.01020 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | +0.00368 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00966 | +0.01013 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01064 | +0.01112 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 158.1825 | 2.3747 | – | – | – |
| 2 | – | – | 0.0563 | 1.5489 | – | 3756032 | – |
| 3 | – | – | 383.5107 | – | backward_elimination 1.3763, best_party 1.8646, cost_aware 1.5376, diversity_selection 1.8104, dynamic_selection 4.8029, equal_weights 4.1881, exhaustive_selection 1.5384, forward_selection 1.8479, learned_weights 4.4156, stacking 4.5888, threshold 3.8484, top_k 1.6816 | 23199744 | – |
| 4 | – | – | 229.1405 | – | backward_elimination 2.6707, best_party 2.0738, cost_aware 1.0193, diversity_selection 2.7879, dynamic_selection 5.9235, equal_weights 4.3295, exhaustive_selection 3.4746, forward_selection 3.6115, learned_weights 5.6016, stacking 4.8615, threshold 2.8334, top_k 0.9675 | 23560192 | – |
| 5 | – | – | 163.4158 | 1.4690 | – | – | – |
| 6 | – | – | 0.0433 | 2.0968 | – | 3534848 | – |
| 7 | – | – | 0.0347 | 1.1856 | – | 2826240 | – |
| 8 | – | – | 366.8845 | – | backward_elimination 3.1253, best_party 1.8460, cost_aware 1.6054, diversity_selection 2.9480, dynamic_selection 5.0192, equal_weights 4.2382, exhaustive_selection 2.7990, forward_selection 3.1140, learned_weights 4.7158, stacking 4.1274, threshold 3.3965, top_k 2.8482 | 25460736 | – |
| 9 | – | – | 163.5659 | 2.5333 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
