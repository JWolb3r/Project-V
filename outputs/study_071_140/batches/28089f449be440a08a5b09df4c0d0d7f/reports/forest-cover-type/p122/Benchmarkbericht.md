# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57482 | 0.68546 |
| 2 | forest-cover-type | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62727 | 0.73832 |
| 3 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.77354 |
| 3 | forest-cover-type | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64745 | 0.77258 |
| 3 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71955 | 0.78029 |
| 3 | forest-cover-type | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 3 | forest-cover-type | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 4 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67027 | 0.76959 |
| 4 | forest-cover-type | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65981 | 0.75011 |
| 4 | forest-cover-type | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65981 | 0.75011 |
| 4 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67027 | 0.76959 |
| 4 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68231 | 0.77003 |
| 4 | forest-cover-type | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67027 | 0.76959 |
| 4 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67027 | 0.76959 |
| 4 | forest-cover-type | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67027 | 0.76959 |
| 4 | forest-cover-type | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66268 | 0.75247 |
| 4 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72438 | 0.77534 |
| 4 | forest-cover-type | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65981 | 0.75011 |
| 4 | forest-cover-type | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67027 | 0.76959 |
| 5 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 6 | forest-cover-type | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66326 | 0.76156 |
| 7 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |
| 9 | forest-cover-type | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62727 | 0.73832 |
| 9 | forest-cover-type | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |
| 9 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |
| 9 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67115 | 0.77046 |
| 9 | forest-cover-type | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |
| 9 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |
| 9 | forest-cover-type | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |
| 9 | forest-cover-type | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64080 | 0.75072 |
| 9 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73070 | 0.78054 |
| 9 | forest-cover-type | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |
| 9 | forest-cover-type | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67770 | 0.77563 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.17602 | -0.12562 |
| 2 | – | 7 | paired | -0.12530 | -0.07010 |
| 3 | backward_elimination | 5 | paired | -0.08460 | -0.05117 |
| 3 | best_party | 5 | paired | -0.08460 | -0.05117 |
| 3 | cost_aware | 5 | paired | -0.08460 | -0.05117 |
| 3 | diversity_selection | 5 | paired | -0.08460 | -0.05117 |
| 3 | dynamic_selection | 5 | paired | -0.08054 | -0.03919 |
| 3 | equal_weights | 5 | paired | -0.10041 | -0.04015 |
| 3 | exhaustive_selection | 5 | paired | -0.08460 | -0.05117 |
| 3 | forward_selection | 5 | paired | -0.08460 | -0.05117 |
| 3 | learned_weights | 5 | paired | -0.08460 | -0.05117 |
| 3 | stacking | 5 | paired | -0.02830 | -0.03244 |
| 3 | threshold | 5 | paired | -0.08460 | -0.05117 |
| 3 | top_k | 5 | paired | -0.08460 | -0.05117 |
| 4 | backward_elimination | 8 | paired | -0.08057 | -0.04149 |
| 4 | best_party | 8 | paired | -0.09103 | -0.06097 |
| 4 | cost_aware | 8 | paired | -0.09103 | -0.06097 |
| 4 | diversity_selection | 8 | paired | -0.08057 | -0.04149 |
| 4 | dynamic_selection | 8 | paired | -0.06852 | -0.04105 |
| 4 | equal_weights | 8 | paired | -0.08057 | -0.04149 |
| 4 | exhaustive_selection | 8 | paired | -0.08057 | -0.04149 |
| 4 | forward_selection | 8 | paired | -0.08057 | -0.04149 |
| 4 | learned_weights | 8 | paired | -0.08816 | -0.05861 |
| 4 | stacking | 8 | paired | -0.02646 | -0.03574 |
| 4 | threshold | 8 | paired | -0.09103 | -0.06097 |
| 4 | top_k | 8 | paired | -0.08057 | -0.04149 |
| 6 | – | 5 | paired | -0.08460 | -0.05117 |
| 9 | backward_elimination | 7 | paired | -0.07487 | -0.03279 |
| 9 | best_party | 7 | paired | -0.12530 | -0.07010 |
| 9 | cost_aware | 7 | paired | -0.07487 | -0.03279 |
| 9 | diversity_selection | 7 | paired | -0.07487 | -0.03279 |
| 9 | dynamic_selection | 7 | paired | -0.08142 | -0.03796 |
| 9 | equal_weights | 7 | paired | -0.07487 | -0.03279 |
| 9 | exhaustive_selection | 7 | paired | -0.07487 | -0.03279 |
| 9 | forward_selection | 7 | paired | -0.07487 | -0.03279 |
| 9 | learned_weights | 7 | paired | -0.11177 | -0.05770 |
| 9 | stacking | 7 | paired | -0.02186 | -0.02788 |
| 9 | threshold | 7 | paired | -0.07487 | -0.03279 |
| 9 | top_k | 7 | paired | -0.07487 | -0.03279 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08001 | -0.04181 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10031 | -0.06075 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08001 | -0.04181 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09484 | -0.05583 |
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12864 | -0.08230 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08001 | -0.04181 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08001 | -0.04181 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07683 | -0.03940 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02554 | -0.03202 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08001 | -0.04181 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08528 | -0.03814 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08350 | -0.04831 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08350 | -0.04831 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0336 | 0.6423 | – | – | – |
| 2 | – | – | 0.0445 | 0.6983 | – | – | – |
| 3 | – | – | 17.8859 | – | backward_elimination 0.5809, best_party 0.5653, cost_aware 0.5624, diversity_selection 0.5649, dynamic_selection 1.1029, equal_weights 1.0899, exhaustive_selection 0.5611, forward_selection 0.5647, learned_weights 1.0900, stacking 1.1023, threshold 0.5641, top_k 0.5677 | – | – |
| 4 | – | – | 16.8998 | – | backward_elimination 1.1260, best_party 0.5611, cost_aware 0.5602, diversity_selection 1.1074, dynamic_selection 1.1226, equal_weights 1.3665, exhaustive_selection 1.1602, forward_selection 1.1592, learned_weights 1.1841, stacking 1.1821, threshold 0.5943, top_k 1.1688 | – | – |
| 5 | – | – | 14.3247 | 0.6911 | – | – | – |
| 6 | – | – | 0.0440 | 0.7195 | – | – | – |
| 7 | – | – | 14.3162 | 0.7018 | – | – | – |
| 8 | – | – | 14.4750 | 0.6849 | – | – | – |
| 9 | – | – | 18.4742 | – | backward_elimination 1.1766, best_party 0.5659, cost_aware 1.1062, diversity_selection 1.1651, dynamic_selection 1.1022, equal_weights 1.1700, exhaustive_selection 1.1964, forward_selection 1.1801, learned_weights 1.1721, stacking 1.1881, threshold 1.1693, top_k 1.1833 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
