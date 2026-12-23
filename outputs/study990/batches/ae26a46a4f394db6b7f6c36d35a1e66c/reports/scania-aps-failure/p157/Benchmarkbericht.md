# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87732 | 0.98881 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87374 | 0.98894 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87374 | 0.98894 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87732 | 0.98881 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84525 | 0.98850 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87732 | 0.98881 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87732 | 0.98881 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87732 | 0.98881 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86422 | 0.98869 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84525 | 0.98850 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87732 | 0.98881 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87732 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87835 | 0.99038 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87804 | 0.98913 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87804 | 0.98913 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87835 | 0.99038 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87586 | 0.99031 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87835 | 0.99038 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87835 | 0.99038 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87835 | 0.99038 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88909 | 0.99038 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87448 | 0.99025 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87835 | 0.99038 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87835 | 0.99038 |
| 3 | scania-aps-failure | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86071 | 0.98806 |
| 4 | scania-aps-failure | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87374 | 0.98894 |
| 5 | scania-aps-failure | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88796 | 0.99025 |
| 6 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87404 | 0.98925 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86928 | 0.98850 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86928 | 0.98850 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87404 | 0.98925 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84782 | 0.98856 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87404 | 0.98925 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87404 | 0.98925 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87404 | 0.98925 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87020 | 0.98894 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84674 | 0.98850 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87404 | 0.98925 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87404 | 0.98925 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00234 | -0.00050 |
| 1 | best_party | 9 | paired | -0.00592 | -0.00038 |
| 1 | cost_aware | 9 | paired | -0.00592 | -0.00038 |
| 1 | diversity_selection | 9 | paired | -0.00234 | -0.00050 |
| 1 | dynamic_selection | 9 | paired | -0.03441 | -0.00081 |
| 1 | equal_weights | 9 | paired | -0.00234 | -0.00050 |
| 1 | exhaustive_selection | 9 | paired | -0.00234 | -0.00050 |
| 1 | forward_selection | 9 | paired | -0.00234 | -0.00050 |
| 1 | learned_weights | 9 | paired | -0.01544 | -0.00062 |
| 1 | stacking | 9 | paired | -0.03441 | -0.00081 |
| 1 | threshold | 9 | paired | -0.00234 | -0.00050 |
| 1 | top_k | 9 | paired | -0.00234 | -0.00050 |
| 2 | backward_elimination | 6 | paired | +0.00332 | +0.00125 |
| 2 | best_party | 6 | paired | +0.00301 | +0.00000 |
| 2 | cost_aware | 6 | paired | +0.00301 | +0.00000 |
| 2 | diversity_selection | 6 | paired | +0.00332 | +0.00125 |
| 2 | dynamic_selection | 6 | paired | +0.00084 | +0.00119 |
| 2 | equal_weights | 6 | paired | +0.00332 | +0.00125 |
| 2 | exhaustive_selection | 6 | paired | +0.00332 | +0.00125 |
| 2 | forward_selection | 6 | paired | +0.00332 | +0.00125 |
| 2 | learned_weights | 6 | paired | +0.01406 | +0.00125 |
| 2 | stacking | 6 | paired | -0.00054 | +0.00112 |
| 2 | threshold | 6 | paired | +0.00332 | +0.00125 |
| 2 | top_k | 6 | paired | +0.00332 | +0.00125 |
| 3 | – | 8 | paired | -0.02277 | -0.00194 |
| 4 | – | 9 | paired | -0.00592 | -0.00038 |
| 5 | – | 6 | paired | +0.01293 | +0.00112 |
| 7 | backward_elimination | 8 | paired | -0.00944 | -0.00075 |
| 7 | best_party | 8 | paired | -0.01420 | -0.00150 |
| 7 | cost_aware | 8 | paired | -0.01420 | -0.00150 |
| 7 | diversity_selection | 8 | paired | -0.00944 | -0.00075 |
| 7 | dynamic_selection | 8 | paired | -0.03566 | -0.00144 |
| 7 | equal_weights | 8 | paired | -0.00944 | -0.00075 |
| 7 | exhaustive_selection | 8 | paired | -0.00944 | -0.00075 |
| 7 | forward_selection | 8 | paired | -0.00944 | -0.00075 |
| 7 | learned_weights | 8 | paired | -0.01328 | -0.00106 |
| 7 | stacking | 8 | paired | -0.03674 | -0.00150 |
| 7 | threshold | 8 | paired | -0.00944 | -0.00075 |
| 7 | top_k | 8 | paired | -0.00944 | -0.00075 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02308 | -0.00035 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00282 | -0.00000 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00525 | -0.00040 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00282 | -0.00000 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02390 | -0.00040 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00282 | -0.00000 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00282 | -0.00000 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00282 | -0.00000 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00282 | -0.00000 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00489 | -0.00015 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00282 | -0.00000 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00570 | -0.00062 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00570 | -0.00062 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 128.2467 | – | backward_elimination 0.3686, best_party 0.1246, cost_aware 0.3671, diversity_selection 0.2265, dynamic_selection 0.1722, equal_weights 0.2997, exhaustive_selection 0.2364, forward_selection 0.3050, learned_weights 0.3357, stacking 0.4837, threshold 0.2678, top_k 0.3273 | 23949312 | – |
| 2 | – | – | 175.1861 | – | backward_elimination 0.3632, best_party 0.2823, cost_aware 0.3002, diversity_selection 0.4281, dynamic_selection 0.3207, equal_weights 0.1987, exhaustive_selection 0.3124, forward_selection 0.5475, learned_weights 0.2816, stacking 0.2832, threshold 0.3708, top_k 0.1812 | 23662592 | – |
| 3 | – | – | 0.0985 | 0.1424 | – | 3928064 | – |
| 4 | – | – | 0.1142 | 0.1894 | – | 4272128 | – |
| 5 | – | – | 0.0768 | 0.1488 | – | 4169728 | – |
| 6 | – | – | 39.3847 | 0.3568 | – | – | – |
| 7 | – | – | 152.0575 | – | backward_elimination 0.2586, best_party 0.1392, cost_aware 0.1871, diversity_selection 0.2932, dynamic_selection 0.2710, equal_weights 0.2415, exhaustive_selection 0.3288, forward_selection 0.2793, learned_weights 0.3804, stacking 0.4607, threshold 0.2757, top_k 0.3114 | 24014848 | – |
| 8 | – | – | 116.2644 | 0.4680 | – | – | – |
| 9 | – | – | 122.1060 | 0.2805 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
