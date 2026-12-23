# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36891 | 0.62395 |
| 1 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34497 | 0.61425 |
| 1 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36891 | 0.62395 |
| 1 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36891 | 0.62395 |
| 1 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32085 | 0.61159 |
| 1 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31710 | 0.61328 |
| 1 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36891 | 0.62395 |
| 1 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36891 | 0.62395 |
| 1 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34519 | 0.61401 |
| 1 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.53204 | 0.70451 |
| 1 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36891 | 0.62395 |
| 1 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36891 | 0.62395 |
| 2 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34497 | 0.61425 |
| 3 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 4 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 5 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49656 | 0.69877 |
| 5 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47543 | 0.69667 |
| 5 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51879 | 0.68811 |
| 5 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60577 | 0.73174 |
| 5 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51790 | 0.68100 |
| 6 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 7 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29785 | 0.61037 |
| 7 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32537 | 0.62096 |
| 7 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31862 | 0.61514 |
| 7 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29981 | 0.61369 |
| 7 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47805 | 0.68100 |
| 7 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29785 | 0.61037 |
| 7 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32576 | 0.62589 |
| 8 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 9 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29785 | 0.61037 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.32298 | +0.36345 |
| 1 | best_party | 8 | paired | +0.29904 | +0.35375 |
| 1 | cost_aware | 8 | paired | +0.32298 | +0.36345 |
| 1 | diversity_selection | 8 | paired | +0.32298 | +0.36345 |
| 1 | dynamic_selection | 8 | paired | +0.27492 | +0.35108 |
| 1 | equal_weights | 8 | paired | +0.27117 | +0.35278 |
| 1 | exhaustive_selection | 8 | paired | +0.32298 | +0.36345 |
| 1 | forward_selection | 8 | paired | +0.32298 | +0.36345 |
| 1 | learned_weights | 8 | paired | +0.29926 | +0.35351 |
| 1 | stacking | 8 | paired | +0.48611 | +0.44400 |
| 1 | threshold | 8 | paired | +0.32298 | +0.36345 |
| 1 | top_k | 8 | paired | +0.32298 | +0.36345 |
| 2 | – | 8 | paired | +0.29904 | +0.35375 |
| 3 | – | 6 | paired | -0.00074 | -0.02747 |
| 5 | backward_elimination | 6 | paired | -0.00074 | -0.02747 |
| 5 | best_party | 6 | paired | -0.00074 | -0.02747 |
| 5 | cost_aware | 6 | paired | -0.00074 | -0.02747 |
| 5 | diversity_selection | 6 | paired | -0.00074 | -0.02747 |
| 5 | dynamic_selection | 6 | paired | -0.02207 | -0.00970 |
| 5 | equal_weights | 6 | paired | -0.04320 | -0.01180 |
| 5 | exhaustive_selection | 6 | paired | -0.00074 | -0.02747 |
| 5 | forward_selection | 6 | paired | -0.00074 | -0.02747 |
| 5 | learned_weights | 6 | paired | +0.00015 | -0.02036 |
| 5 | stacking | 6 | paired | +0.08713 | +0.02327 |
| 5 | threshold | 6 | paired | -0.00074 | -0.02747 |
| 5 | top_k | 6 | paired | -0.00074 | -0.02747 |
| 7 | backward_elimination | 4 | paired | -0.13979 | -0.05688 |
| 7 | best_party | 4 | paired | -0.16770 | -0.07240 |
| 7 | cost_aware | 4 | paired | -0.13979 | -0.05688 |
| 7 | diversity_selection | 4 | paired | -0.13979 | -0.05688 |
| 7 | dynamic_selection | 4 | paired | -0.14017 | -0.06181 |
| 7 | equal_weights | 4 | paired | -0.14692 | -0.06763 |
| 7 | exhaustive_selection | 4 | paired | -0.13979 | -0.05688 |
| 7 | forward_selection | 4 | paired | -0.13979 | -0.05688 |
| 7 | learned_weights | 4 | paired | -0.16573 | -0.06909 |
| 7 | stacking | 4 | paired | +0.01250 | -0.00178 |
| 7 | threshold | 4 | paired | -0.16770 | -0.07240 |
| 7 | top_k | 4 | paired | -0.13979 | -0.05688 |
| 9 | – | 4 | paired | -0.16770 | -0.07240 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02702 | +0.09112 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04354 | +0.08463 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.05152 | +0.08786 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.19525 | +0.15517 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03756 | +0.09319 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04456 | +0.08802 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.04354 | +0.08463 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 224.3126 | – | backward_elimination 0.1149, best_party 0.0545, cost_aware 0.0996, diversity_selection 0.0925, dynamic_selection 0.1947, equal_weights 0.2687, exhaustive_selection 0.1172, forward_selection 0.1282, learned_weights 0.1745, stacking 0.2213, threshold 0.1339, top_k 0.1358 | 10964992 | – |
| 2 | – | – | 0.0514 | 0.1513 | – | 1351680 | – |
| 3 | – | – | 0.0470 | 0.1139 | – | 1114112 | – |
| 4 | – | – | 89.8872 | 0.2499 | – | – | – |
| 5 | – | – | 224.7790 | – | backward_elimination 0.0930, best_party 0.0627, cost_aware 0.0468, diversity_selection 0.0425, dynamic_selection 0.1331, equal_weights 0.1710, exhaustive_selection 0.0591, forward_selection 0.0526, learned_weights 0.1190, stacking 0.1438, threshold 0.0452, top_k 0.0644 | 10932224 | – |
| 6 | – | – | 88.6497 | 0.1817 | – | – | – |
| 7 | – | – | 226.3417 | – | backward_elimination 0.0954, best_party 0.0467, cost_aware 0.0798, diversity_selection 0.1038, dynamic_selection 0.1169, equal_weights 0.2437, exhaustive_selection 0.1083, forward_selection 0.0948, learned_weights 0.1246, stacking 0.1285, threshold 0.0632, top_k 0.1242 | 12816384 | – |
| 8 | – | – | 2.3536 | 0.1975 | – | – | – |
| 9 | – | – | 0.0358 | 0.1521 | – | 1581056 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
