# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 2 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 3 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86793 | 0.87633 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86843 | 0.87685 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87841 | 0.88727 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86667 | 0.87503 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 4 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 5 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 6 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86396 | 0.87224 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89314 | 0.90174 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89367 | 0.90227 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90042 | 0.90916 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89013 | 0.89868 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88991 | 0.89847 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86816 | 0.87660 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87364 | 0.88338 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84399 | 0.85285 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88859 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88400 | 0.89291 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87994 | 0.88864 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.01687 | +0.01702 |
| 2 | – | 5 | paired | +0.00300 | +0.00315 |
| 4 | backward_elimination | 3 | paired | -0.01546 | -0.01576 |
| 4 | best_party | 3 | paired | -0.01546 | -0.01576 |
| 4 | cost_aware | 3 | paired | -0.01546 | -0.01576 |
| 4 | diversity_selection | 3 | paired | -0.01148 | -0.01167 |
| 4 | dynamic_selection | 3 | paired | -0.01099 | -0.01116 |
| 4 | equal_weights | 3 | paired | -0.00101 | -0.00073 |
| 4 | exhaustive_selection | 3 | paired | -0.01546 | -0.01576 |
| 4 | forward_selection | 3 | paired | -0.01546 | -0.01576 |
| 4 | learned_weights | 3 | paired | -0.01546 | -0.01576 |
| 4 | stacking | 3 | paired | -0.01275 | -0.01297 |
| 4 | threshold | 3 | paired | -0.01546 | -0.01576 |
| 4 | top_k | 3 | paired | -0.01546 | -0.01576 |
| 6 | – | 3 | paired | -0.01546 | -0.01576 |
| 7 | backward_elimination | 9 | paired | +0.01687 | +0.01702 |
| 7 | best_party | 9 | paired | +0.01687 | +0.01702 |
| 7 | cost_aware | 9 | paired | +0.01687 | +0.01702 |
| 7 | diversity_selection | 9 | paired | +0.02011 | +0.02029 |
| 7 | dynamic_selection | 9 | paired | +0.02064 | +0.02082 |
| 7 | equal_weights | 9 | paired | +0.02738 | +0.02771 |
| 7 | exhaustive_selection | 9 | paired | +0.01687 | +0.01702 |
| 7 | forward_selection | 9 | paired | +0.01687 | +0.01702 |
| 7 | learned_weights | 9 | paired | +0.01687 | +0.01702 |
| 7 | stacking | 9 | paired | +0.01709 | +0.01723 |
| 7 | threshold | 9 | paired | +0.01687 | +0.01702 |
| 7 | top_k | 9 | paired | +0.01687 | +0.01702 |
| 8 | backward_elimination | 5 | paired | +0.00300 | +0.00315 |
| 8 | best_party | 5 | paired | +0.00300 | +0.00315 |
| 8 | cost_aware | 5 | paired | +0.00300 | +0.00315 |
| 8 | diversity_selection | 5 | paired | -0.00878 | -0.00889 |
| 8 | dynamic_selection | 5 | paired | -0.00330 | -0.00211 |
| 8 | equal_weights | 5 | paired | -0.03295 | -0.03264 |
| 8 | exhaustive_selection | 5 | paired | +0.00300 | +0.00315 |
| 8 | forward_selection | 5 | paired | +0.00300 | +0.00315 |
| 8 | learned_weights | 5 | paired | +0.00300 | +0.00310 |
| 8 | stacking | 5 | paired | +0.00706 | +0.00741 |
| 8 | threshold | 5 | paired | +0.00300 | +0.00315 |
| 8 | top_k | 5 | paired | +0.00300 | +0.00315 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00212 | +0.00252 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00005 | -0.00009 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00380 | +0.00389 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00219 | -0.00189 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00147 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00147 | +0.00145 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0648 | 1.6601 | – | 3710976 | – |
| 2 | – | – | 0.0696 | 2.0054 | – | 4886528 | – |
| 3 | – | – | 174.6269 | 2.4303 | – | – | – |
| 4 | – | – | 182.2139 | – | backward_elimination 1.9434, best_party 1.2735, cost_aware 2.2191, diversity_selection 3.1237, dynamic_selection 7.1225, equal_weights 6.4639, exhaustive_selection 1.6974, forward_selection 1.2931, learned_weights 9.9962, stacking 8.2126, threshold 1.5976, top_k 1.9810 | 22945792 | – |
| 5 | – | – | 168.4881 | 2.1481 | – | – | – |
| 6 | – | – | 0.0528 | 1.8835 | – | 2985984 | – |
| 7 | – | – | 111.8804 | – | backward_elimination 1.5331, best_party 1.0655, cost_aware 1.2750, diversity_selection 2.7089, dynamic_selection 6.3348, equal_weights 6.8687, exhaustive_selection 1.6709, forward_selection 2.2751, learned_weights 7.1182, stacking 6.4345, threshold 1.2789, top_k 0.9117 | 25931776 | – |
| 8 | – | – | 421.3297 | – | backward_elimination 1.4654, best_party 1.9787, cost_aware 1.6142, diversity_selection 3.0442, dynamic_selection 6.3247, equal_weights 8.6025, exhaustive_selection 1.3037, forward_selection 1.4452, learned_weights 6.8584, stacking 8.3712, threshold 1.2728, top_k 1.4174 | 24580096 | – |
| 9 | – | – | 164.0580 | 2.3475 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
