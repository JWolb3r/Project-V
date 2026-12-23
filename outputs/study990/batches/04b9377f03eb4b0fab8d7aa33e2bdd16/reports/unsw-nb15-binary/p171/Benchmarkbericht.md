# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86988 | 0.87944 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86212 | 0.87152 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85848 | 0.86817 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86988 | 0.87944 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88057 | 0.89061 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87001 | 0.87979 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86988 | 0.87944 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86988 | 0.87944 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87041 | 0.87961 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87332 | 0.88299 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87308 | 0.88290 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86988 | 0.87944 |
| 3 | unsw-nb15-binary | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 4 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86915 | 0.88166 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83643 | 0.84573 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83643 | 0.84573 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86915 | 0.88166 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85769 | 0.86933 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87750 | 0.89032 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86915 | 0.88166 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86915 | 0.88166 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84169 | 0.85120 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85254 | 0.86312 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85069 | 0.86195 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86915 | 0.88166 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86180 | 0.87225 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86180 | 0.87225 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86180 | 0.87225 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86806 | 0.87920 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86976 | 0.88114 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90212 | 0.91680 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86180 | 0.87225 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86180 | 0.87225 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86179 | 0.87225 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86472 | 0.87544 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86180 | 0.87225 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86180 | 0.87225 |
| 7 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82324 | 0.83381 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.46805 | -0.20083 |
| 2 | backward_elimination | 7 | paired | -0.00706 | -0.00605 |
| 2 | best_party | 7 | paired | -0.01482 | -0.01397 |
| 2 | cost_aware | 7 | paired | -0.01846 | -0.01733 |
| 2 | diversity_selection | 7 | paired | -0.00706 | -0.00605 |
| 2 | dynamic_selection | 7 | paired | +0.00363 | +0.00512 |
| 2 | equal_weights | 7 | paired | -0.00693 | -0.00570 |
| 2 | exhaustive_selection | 7 | paired | -0.00706 | -0.00605 |
| 2 | forward_selection | 7 | paired | -0.00706 | -0.00605 |
| 2 | learned_weights | 7 | paired | -0.00653 | -0.00588 |
| 2 | stacking | 7 | paired | -0.00362 | -0.00250 |
| 2 | threshold | 7 | paired | -0.00386 | -0.00259 |
| 2 | top_k | 7 | paired | -0.00706 | -0.00605 |
| 3 | – | 4 | paired | -0.47443 | -0.20738 |
| 5 | backward_elimination | 4 | paired | -0.01027 | -0.00634 |
| 5 | best_party | 4 | paired | -0.04298 | -0.04227 |
| 5 | cost_aware | 4 | paired | -0.04298 | -0.04227 |
| 5 | diversity_selection | 4 | paired | -0.01027 | -0.00634 |
| 5 | dynamic_selection | 4 | paired | -0.02173 | -0.01867 |
| 5 | equal_weights | 4 | paired | -0.00192 | +0.00232 |
| 5 | exhaustive_selection | 4 | paired | -0.01027 | -0.00634 |
| 5 | forward_selection | 4 | paired | -0.01027 | -0.00634 |
| 5 | learned_weights | 4 | paired | -0.03773 | -0.03680 |
| 5 | stacking | 4 | paired | -0.02688 | -0.02488 |
| 5 | threshold | 4 | paired | -0.02873 | -0.02605 |
| 5 | top_k | 4 | paired | -0.01027 | -0.00634 |
| 6 | backward_elimination | 8 | paired | -0.01123 | -0.00919 |
| 6 | best_party | 8 | paired | -0.01123 | -0.00919 |
| 6 | cost_aware | 8 | paired | -0.01123 | -0.00919 |
| 6 | diversity_selection | 8 | paired | -0.00497 | -0.00225 |
| 6 | dynamic_selection | 8 | paired | -0.00327 | -0.00031 |
| 6 | equal_weights | 8 | paired | +0.02908 | +0.03535 |
| 6 | exhaustive_selection | 8 | paired | -0.01123 | -0.00919 |
| 6 | forward_selection | 8 | paired | -0.01123 | -0.00919 |
| 6 | learned_weights | 8 | paired | -0.01124 | -0.00920 |
| 6 | stacking | 8 | paired | -0.00832 | -0.00601 |
| 6 | threshold | 8 | paired | -0.01123 | -0.00919 |
| 6 | top_k | 8 | paired | -0.01123 | -0.00919 |
| 9 | – | 7 | paired | -0.05370 | -0.05168 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00675 | +0.01065 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00952 | -0.00719 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00952 | -0.00719 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00952 | -0.00719 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02422 | -0.02293 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33206 | -0.15330 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01850 | -0.01729 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00743 | -0.00488 |
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01461 | -0.01261 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00952 | -0.00719 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00712 | -0.00462 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01294 | -0.01113 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02301 | -0.02181 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0425 | 1.1775 | – | 3497984 | – |
| 2 | – | – | 455.0967 | – | backward_elimination 4.4088, best_party 1.3064, cost_aware 2.4000, diversity_selection 4.5762, dynamic_selection 6.9085, equal_weights 6.2091, exhaustive_selection 5.2139, forward_selection 4.2053, learned_weights 5.6892, stacking 7.3193, threshold 5.9497, top_k 4.1498 | 24690688 | – |
| 3 | – | – | 0.0381 | 1.2655 | – | 3534848 | – |
| 4 | – | – | 158.9585 | 2.0205 | – | – | – |
| 5 | – | – | 377.9813 | – | backward_elimination 5.3447, best_party 1.4366, cost_aware 0.9611, diversity_selection 4.6876, dynamic_selection 6.3531, equal_weights 6.2250, exhaustive_selection 5.0419, forward_selection 5.5687, learned_weights 7.3406, stacking 6.8329, threshold 2.3592, top_k 4.3440 | 24711168 | – |
| 6 | – | – | 120.7091 | – | backward_elimination 1.4179, best_party 1.0314, cost_aware 1.1738, diversity_selection 2.5034, dynamic_selection 6.8259, equal_weights 6.5049, exhaustive_selection 1.2097, forward_selection 0.9631, learned_weights 7.2345, stacking 6.6618, threshold 1.5285, top_k 1.3247 | 25612288 | – |
| 7 | – | – | 160.5694 | 1.9269 | – | – | – |
| 8 | – | – | 172.6065 | 2.3796 | – | – | – |
| 9 | – | – | 0.0369 | 1.1999 | – | 3399680 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
