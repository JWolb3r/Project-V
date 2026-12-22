# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 3 | bank-marketing | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 3 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 3 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 3 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 3 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46991 | 0.88311 |
| 3 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47278 | 0.88334 |
| 3 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 3 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 3 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60123 | 0.89163 |
| 3 | bank-marketing | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61726 | 0.89174 |
| 3 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58684 | 0.89163 |
| 3 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 4 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 4 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 4 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 4 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 4 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 4 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47470 | 0.88356 |
| 4 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 4 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 4 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58770 | 0.89240 |
| 4 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61237 | 0.89152 |
| 4 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57632 | 0.89097 |
| 4 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61570 | 0.89130 |
| 5 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46890 | 0.88289 |
| 5 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47370 | 0.88334 |
| 5 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59667 | 0.89108 |
| 5 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61836 | 0.89141 |
| 5 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 6 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61065 | 0.89097 |
| 7 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62621 | 0.89141 |
| 8 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00781 | -0.00088 |
| 3 | backward_elimination | 9 | paired | +0.00635 | -0.00321 |
| 3 | best_party | 9 | paired | +0.00635 | -0.00321 |
| 3 | cost_aware | 9 | paired | +0.00635 | -0.00321 |
| 3 | diversity_selection | 9 | paired | +0.00635 | -0.00321 |
| 3 | dynamic_selection | 9 | paired | -0.14995 | -0.01150 |
| 3 | equal_weights | 9 | paired | -0.14708 | -0.01128 |
| 3 | exhaustive_selection | 9 | paired | +0.00635 | -0.00321 |
| 3 | forward_selection | 9 | paired | +0.00635 | -0.00321 |
| 3 | learned_weights | 9 | paired | -0.01863 | -0.00299 |
| 3 | stacking | 9 | paired | -0.00260 | -0.00288 |
| 3 | threshold | 9 | paired | -0.03302 | -0.00299 |
| 3 | top_k | 9 | paired | +0.00635 | -0.00321 |
| 4 | backward_elimination | 1 | paired | +0.00781 | -0.00088 |
| 4 | best_party | 1 | paired | +0.00781 | -0.00088 |
| 4 | cost_aware | 1 | paired | +0.00781 | -0.00088 |
| 4 | diversity_selection | 1 | paired | +0.00781 | -0.00088 |
| 4 | dynamic_selection | 1 | paired | -0.13896 | -0.00918 |
| 4 | equal_weights | 1 | paired | -0.13319 | -0.00863 |
| 4 | exhaustive_selection | 1 | paired | +0.00781 | -0.00088 |
| 4 | forward_selection | 1 | paired | +0.00781 | -0.00088 |
| 4 | learned_weights | 1 | paired | -0.02019 | +0.00022 |
| 4 | stacking | 1 | paired | +0.00448 | -0.00066 |
| 4 | threshold | 1 | paired | -0.03157 | -0.00122 |
| 4 | top_k | 1 | paired | +0.00781 | -0.00088 |
| 5 | backward_elimination | 8 | paired | +0.01016 | +0.00044 |
| 5 | best_party | 8 | paired | +0.01016 | +0.00044 |
| 5 | cost_aware | 8 | paired | +0.01016 | +0.00044 |
| 5 | diversity_selection | 8 | paired | +0.01016 | +0.00044 |
| 5 | dynamic_selection | 8 | paired | -0.13159 | -0.00763 |
| 5 | equal_weights | 8 | paired | -0.12679 | -0.00719 |
| 5 | exhaustive_selection | 8 | paired | +0.01016 | +0.00044 |
| 5 | forward_selection | 8 | paired | +0.01016 | +0.00044 |
| 5 | learned_weights | 8 | paired | -0.00381 | +0.00055 |
| 5 | stacking | 8 | paired | +0.01787 | +0.00088 |
| 5 | threshold | 8 | paired | +0.01016 | +0.00044 |
| 5 | top_k | 8 | paired | +0.01016 | +0.00044 |
| 6 | – | 8 | paired | +0.01016 | +0.00044 |
| 7 | – | 9 | paired | +0.00635 | -0.00321 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00658 | -0.00088 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01421 | -0.00074 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13569 | -0.00903 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00811 | -0.00122 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01814 | -0.00125 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14017 | -0.00944 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0711 | 0.0655 | – | – | – |
| 2 | – | – | 0.0119 | 0.0406 | – | – | – |
| 3 | – | – | 2.7886 | – | backward_elimination 0.0369, best_party 0.0362, cost_aware 0.0365, diversity_selection 0.0373, dynamic_selection 0.2366, equal_weights 0.2242, exhaustive_selection 0.0369, forward_selection 0.0374, learned_weights 0.2248, stacking 0.2307, threshold 0.0673, top_k 0.0367 | – | – |
| 4 | – | – | 2.6683 | – | backward_elimination 0.0384, best_party 0.0368, cost_aware 0.0363, diversity_selection 0.0369, dynamic_selection 0.2210, equal_weights 0.2216, exhaustive_selection 0.0368, forward_selection 0.0368, learned_weights 0.2211, stacking 0.2224, threshold 0.0871, top_k 0.0363 | – | – |
| 5 | – | – | 2.9697 | – | backward_elimination 0.0380, best_party 0.0378, cost_aware 0.0367, diversity_selection 0.0369, dynamic_selection 0.2387, equal_weights 0.2386, exhaustive_selection 0.0367, forward_selection 0.0398, learned_weights 0.2368, stacking 0.2382, threshold 0.0368, top_k 0.0375 | – | – |
| 6 | – | – | 0.0114 | 0.0414 | – | – | – |
| 7 | – | – | 0.0110 | 0.0416 | – | – | – |
| 8 | – | – | 1.0623 | 0.0625 | – | – | – |
| 9 | – | – | 1.0556 | 0.0620 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
