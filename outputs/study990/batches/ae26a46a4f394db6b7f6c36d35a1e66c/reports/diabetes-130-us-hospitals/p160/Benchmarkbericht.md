# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.34139 | 0.57337 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36967 | 0.57539 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37308 | 0.57435 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37808 | 0.57332 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32397 | 0.56860 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37028 | 0.58210 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37806 | 0.58328 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38489 | 0.58392 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 7 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38549 | 0.57594 |
| 8 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37552 | 0.57174 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37552 | 0.57174 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37552 | 0.57174 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37552 | 0.57174 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36445 | 0.57643 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32298 | 0.56626 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36445 | 0.57643 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37552 | 0.57174 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37552 | 0.57174 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37096 | 0.57937 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38300 | 0.58162 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36445 | 0.57643 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37552 | 0.57174 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.15101 | +0.03340 |
| 4 | – | 6 | paired | -0.00869 | -0.00740 |
| 5 | backward_elimination | 6 | paired | -0.00869 | -0.00740 |
| 5 | best_party | 6 | paired | -0.00869 | -0.00740 |
| 5 | cost_aware | 6 | paired | -0.00869 | -0.00740 |
| 5 | diversity_selection | 6 | paired | -0.00869 | -0.00740 |
| 5 | dynamic_selection | 6 | paired | -0.15210 | -0.03746 |
| 5 | equal_weights | 6 | paired | -0.04539 | -0.00735 |
| 5 | exhaustive_selection | 6 | paired | -0.00869 | -0.00740 |
| 5 | forward_selection | 6 | paired | -0.00869 | -0.00740 |
| 5 | learned_weights | 6 | paired | -0.01711 | -0.00533 |
| 5 | stacking | 6 | paired | -0.01369 | -0.00637 |
| 5 | threshold | 6 | paired | -0.00869 | -0.00740 |
| 5 | top_k | 6 | paired | -0.00869 | -0.00740 |
| 7 | backward_elimination | 1 | paired | +0.15101 | +0.03340 |
| 7 | best_party | 1 | paired | +0.15101 | +0.03340 |
| 7 | cost_aware | 1 | paired | +0.15101 | +0.03340 |
| 7 | diversity_selection | 1 | paired | +0.15101 | +0.03340 |
| 7 | dynamic_selection | 1 | paired | +0.08949 | +0.02606 |
| 7 | equal_weights | 1 | paired | +0.13581 | +0.03956 |
| 7 | exhaustive_selection | 1 | paired | +0.15101 | +0.03340 |
| 7 | forward_selection | 1 | paired | +0.15101 | +0.03340 |
| 7 | learned_weights | 1 | paired | +0.14358 | +0.04074 |
| 7 | stacking | 1 | paired | +0.15041 | +0.04138 |
| 7 | threshold | 1 | paired | +0.15101 | +0.03340 |
| 7 | top_k | 1 | paired | +0.15101 | +0.03340 |
| 8 | – | 3 | paired | +0.14191 | +0.03230 |
| 9 | backward_elimination | 3 | paired | +0.14191 | +0.03230 |
| 9 | best_party | 3 | paired | +0.14191 | +0.03230 |
| 9 | cost_aware | 3 | paired | +0.14191 | +0.03230 |
| 9 | diversity_selection | 3 | paired | +0.13084 | +0.03699 |
| 9 | dynamic_selection | 3 | paired | +0.08937 | +0.02682 |
| 9 | equal_weights | 3 | paired | +0.13084 | +0.03699 |
| 9 | exhaustive_selection | 3 | paired | +0.14191 | +0.03230 |
| 9 | forward_selection | 3 | paired | +0.14191 | +0.03230 |
| 9 | learned_weights | 3 | paired | +0.13735 | +0.03993 |
| 9 | stacking | 3 | paired | +0.14939 | +0.04218 |
| 9 | threshold | 3 | paired | +0.13084 | +0.03699 |
| 9 | top_k | 3 | paired | +0.14191 | +0.03230 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.08794 | +0.02511 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09537 | +0.02573 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.07375 | +0.02307 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09474 | +0.01943 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09474 | +0.01943 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00892 | +0.00514 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09105 | +0.02100 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09105 | +0.02100 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09474 | +0.01943 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09474 | +0.01943 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09474 | +0.01943 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09474 | +0.01943 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.09474 | +0.01943 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4780 | 0.6038 | – | – | – |
| 2 | – | – | 0.0487 | 0.3651 | – | 14118912 | – |
| 3 | – | – | 6.0945 | 0.5449 | – | – | – |
| 4 | – | – | 0.0342 | 0.5061 | – | 15429632 | – |
| 5 | – | – | 196.4198 | – | backward_elimination 0.2713, best_party 0.2583, cost_aware 0.2504, diversity_selection 0.3353, dynamic_selection 0.7016, equal_weights 0.5036, exhaustive_selection 0.3260, forward_selection 0.2771, learned_weights 0.4849, stacking 0.5578, threshold 0.2909, top_k 0.2792 | 95440896 | – |
| 6 | – | – | 259.5944 | 0.5410 | – | – | – |
| 7 | – | – | 326.4856 | – | backward_elimination 0.3477, best_party 0.3614, cost_aware 0.3177, diversity_selection 0.3724, dynamic_selection 0.7658, equal_weights 0.4900, exhaustive_selection 0.3902, forward_selection 0.2939, learned_weights 0.6153, stacking 0.6325, threshold 0.3431, top_k 0.3470 | 95100928 | – |
| 8 | – | – | 0.0526 | 0.4143 | – | 13795328 | – |
| 9 | – | – | 317.4861 | – | backward_elimination 0.4051, best_party 0.4390, cost_aware 0.3453, diversity_selection 0.4769, dynamic_selection 0.4364, equal_weights 0.6763, exhaustive_selection 0.7738, forward_selection 0.3634, learned_weights 0.7206, stacking 0.6854, threshold 0.5601, top_k 0.3576 | 99786752 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
