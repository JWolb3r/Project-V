# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29785 | 0.61037 |
| 2 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34497 | 0.61425 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 5 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 6 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36891 | 0.62395 |
| 6 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34497 | 0.61425 |
| 6 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36891 | 0.62395 |
| 6 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36891 | 0.62395 |
| 6 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32085 | 0.61159 |
| 6 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31710 | 0.61328 |
| 6 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36891 | 0.62395 |
| 6 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36891 | 0.62395 |
| 6 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34519 | 0.61401 |
| 6 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53204 | 0.70451 |
| 6 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36891 | 0.62395 |
| 6 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36891 | 0.62395 |
| 7 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29785 | 0.61037 |
| 7 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32537 | 0.62096 |
| 7 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31862 | 0.61514 |
| 7 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32576 | 0.62589 |
| 7 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29981 | 0.61369 |
| 7 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47805 | 0.68100 |
| 7 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29785 | 0.61037 |
| 7 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32576 | 0.62589 |
| 8 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49656 | 0.69877 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47543 | 0.69667 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51879 | 0.68811 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60577 | 0.73174 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51790 | 0.68100 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.16770 | -0.07240 |
| 2 | – | 8 | paired | +0.29904 | +0.35375 |
| 4 | – | 5 | paired | -0.00074 | -0.02747 |
| 6 | backward_elimination | 8 | paired | +0.32298 | +0.36345 |
| 6 | best_party | 8 | paired | +0.29904 | +0.35375 |
| 6 | cost_aware | 8 | paired | +0.32298 | +0.36345 |
| 6 | diversity_selection | 8 | paired | +0.32298 | +0.36345 |
| 6 | dynamic_selection | 8 | paired | +0.27492 | +0.35108 |
| 6 | equal_weights | 8 | paired | +0.27117 | +0.35278 |
| 6 | exhaustive_selection | 8 | paired | +0.32298 | +0.36345 |
| 6 | forward_selection | 8 | paired | +0.32298 | +0.36345 |
| 6 | learned_weights | 8 | paired | +0.29926 | +0.35351 |
| 6 | stacking | 8 | paired | +0.48611 | +0.44400 |
| 6 | threshold | 8 | paired | +0.32298 | +0.36345 |
| 6 | top_k | 8 | paired | +0.32298 | +0.36345 |
| 7 | backward_elimination | 3 | paired | -0.13979 | -0.05688 |
| 7 | best_party | 3 | paired | -0.16770 | -0.07240 |
| 7 | cost_aware | 3 | paired | -0.13979 | -0.05688 |
| 7 | diversity_selection | 3 | paired | -0.13979 | -0.05688 |
| 7 | dynamic_selection | 3 | paired | -0.14017 | -0.06181 |
| 7 | equal_weights | 3 | paired | -0.14692 | -0.06763 |
| 7 | exhaustive_selection | 3 | paired | -0.13979 | -0.05688 |
| 7 | forward_selection | 3 | paired | -0.13979 | -0.05688 |
| 7 | learned_weights | 3 | paired | -0.16573 | -0.06909 |
| 7 | stacking | 3 | paired | +0.01250 | -0.00178 |
| 7 | threshold | 3 | paired | -0.16770 | -0.07240 |
| 7 | top_k | 3 | paired | -0.13979 | -0.05688 |
| 9 | backward_elimination | 5 | paired | -0.00074 | -0.02747 |
| 9 | best_party | 5 | paired | -0.00074 | -0.02747 |
| 9 | cost_aware | 5 | paired | -0.00074 | -0.02747 |
| 9 | diversity_selection | 5 | paired | -0.00074 | -0.02747 |
| 9 | dynamic_selection | 5 | paired | -0.02207 | -0.00970 |
| 9 | equal_weights | 5 | paired | -0.04320 | -0.01180 |
| 9 | exhaustive_selection | 5 | paired | -0.00074 | -0.02747 |
| 9 | forward_selection | 5 | paired | -0.00074 | -0.02747 |
| 9 | learned_weights | 5 | paired | +0.00015 | -0.02036 |
| 9 | stacking | 5 | paired | +0.08713 | +0.02327 |
| 9 | threshold | 5 | paired | -0.00074 | -0.02747 |
| 9 | top_k | 5 | paired | -0.00074 | -0.02747 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.03756 | +0.09319 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02702 | +0.09112 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.19525 | +0.15517 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04456 | +0.08802 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04354 | +0.08463 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.05152 | +0.08786 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.06082 | +0.09303 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04354 | +0.08463 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0316 | 0.1249 | – | 1642496 | – |
| 2 | – | – | 0.0329 | 0.0991 | – | 1376256 | – |
| 3 | – | – | 78.2624 | 0.1301 | – | – | – |
| 4 | – | – | 0.0225 | 0.1200 | – | 1310720 | – |
| 5 | – | – | 87.8953 | 0.2770 | – | – | – |
| 6 | – | – | 208.6666 | – | backward_elimination 0.1227, best_party 0.0739, cost_aware 0.1332, diversity_selection 0.0934, dynamic_selection 0.1799, equal_weights 0.2296, exhaustive_selection 0.1247, forward_selection 0.2150, learned_weights 0.1630, stacking 0.1664, threshold 0.1179, top_k 0.1151 | 10825728 | – |
| 7 | – | – | 206.7838 | – | backward_elimination 0.1007, best_party 0.0445, cost_aware 0.0908, diversity_selection 0.1153, dynamic_selection 0.1559, equal_weights 0.1590, exhaustive_selection 0.0817, forward_selection 0.1152, learned_weights 0.1944, stacking 0.1970, threshold 0.0859, top_k 0.1105 | 11857920 | – |
| 8 | – | – | 2.5699 | 0.3060 | – | – | – |
| 9 | – | – | 203.7916 | – | backward_elimination 0.0729, best_party 0.0662, cost_aware 0.0637, diversity_selection 0.1459, dynamic_selection 0.1918, equal_weights 0.1810, exhaustive_selection 0.0635, forward_selection 0.0476, learned_weights 0.1229, stacking 0.1412, threshold 0.0685, top_k 0.0630 | 11235328 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
