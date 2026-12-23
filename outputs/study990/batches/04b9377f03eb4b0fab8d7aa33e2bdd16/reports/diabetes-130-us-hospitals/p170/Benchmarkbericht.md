# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31087 | 0.56796 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33455 | 0.57500 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36265 | 0.58422 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38616 | 0.58663 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36180 | 0.58569 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37919 | 0.56357 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37066 | 0.51732 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37066 | 0.51732 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37066 | 0.51732 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37066 | 0.51732 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36899 | 0.56195 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31837 | 0.56337 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34823 | 0.56753 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37066 | 0.51732 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37066 | 0.51732 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36007 | 0.57756 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38267 | 0.57834 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36899 | 0.56195 |
| 6 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37066 | 0.51732 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29827 | 0.56108 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31590 | 0.56759 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.37132 | 0.57811 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.38302 | 0.57934 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.39785 | 0.56606 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.14471 | +0.02104 |
| 2 | best_party | 1 | paired | +0.14471 | +0.02104 |
| 2 | cost_aware | 1 | paired | +0.14471 | +0.02104 |
| 2 | diversity_selection | 1 | paired | +0.14471 | +0.02104 |
| 2 | dynamic_selection | 1 | paired | +0.07639 | +0.02542 |
| 2 | equal_weights | 1 | paired | +0.10007 | +0.03246 |
| 2 | exhaustive_selection | 1 | paired | +0.14471 | +0.02104 |
| 2 | forward_selection | 1 | paired | +0.14471 | +0.02104 |
| 2 | learned_weights | 1 | paired | +0.12817 | +0.04168 |
| 2 | stacking | 1 | paired | +0.15168 | +0.04409 |
| 2 | threshold | 1 | paired | +0.12732 | +0.04315 |
| 2 | top_k | 1 | paired | +0.14471 | +0.02104 |
| 3 | – | 1 | paired | +0.14471 | +0.02104 |
| 4 | – | 5 | paired | +0.13705 | -0.02212 |
| 6 | backward_elimination | 5 | paired | +0.13705 | -0.02212 |
| 6 | best_party | 5 | paired | +0.13705 | -0.02212 |
| 6 | cost_aware | 5 | paired | +0.13705 | -0.02212 |
| 6 | diversity_selection | 5 | paired | +0.13539 | +0.02251 |
| 6 | dynamic_selection | 5 | paired | +0.08476 | +0.02393 |
| 6 | equal_weights | 5 | paired | +0.11462 | +0.02809 |
| 6 | exhaustive_selection | 5 | paired | +0.13705 | -0.02212 |
| 6 | forward_selection | 5 | paired | +0.13705 | -0.02212 |
| 6 | learned_weights | 5 | paired | +0.12646 | +0.03812 |
| 6 | stacking | 5 | paired | +0.14906 | +0.03890 |
| 6 | threshold | 5 | paired | +0.13539 | +0.02251 |
| 6 | top_k | 5 | paired | +0.13705 | -0.02212 |
| 7 | – | 9 | paired | +0.01108 | -0.01466 |
| 8 | backward_elimination | 9 | paired | +0.01108 | -0.01466 |
| 8 | best_party | 9 | paired | +0.01108 | -0.01466 |
| 8 | cost_aware | 9 | paired | +0.01108 | -0.01466 |
| 8 | diversity_selection | 9 | paired | +0.01108 | -0.01466 |
| 8 | dynamic_selection | 9 | paired | -0.08850 | -0.01964 |
| 8 | equal_weights | 9 | paired | -0.07087 | -0.01313 |
| 8 | exhaustive_selection | 9 | paired | +0.01108 | -0.01466 |
| 8 | forward_selection | 9 | paired | +0.01108 | -0.01466 |
| 8 | learned_weights | 9 | paired | -0.01546 | -0.00262 |
| 8 | stacking | 9 | paired | -0.00376 | -0.00138 |
| 8 | threshold | 9 | paired | +0.01108 | -0.01466 |
| 8 | top_k | 9 | paired | +0.01108 | -0.01466 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09761 | -0.00525 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.07973 | +0.02573 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02422 | +0.00990 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09761 | -0.00525 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09761 | -0.00525 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09706 | +0.00963 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.04794 | +0.01581 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09761 | -0.00525 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09761 | -0.00525 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09900 | +0.02720 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09126 | +0.01700 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09761 | -0.00525 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09761 | -0.00525 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6449 | 0.5094 | – | – | – |
| 2 | – | – | 348.7675 | – | backward_elimination 0.2838, best_party 0.2668, cost_aware 0.3340, diversity_selection 0.2822, dynamic_selection 0.5858, equal_weights 0.5331, exhaustive_selection 0.2855, forward_selection 0.2895, learned_weights 0.5089, stacking 0.5078, threshold 0.4400, top_k 0.2816 | 95117312 | – |
| 3 | – | – | 0.0369 | 0.3964 | – | 15310848 | – |
| 4 | – | – | 0.0321 | 0.3778 | – | 14716928 | – |
| 5 | – | – | 5.1848 | 0.5103 | – | – | – |
| 6 | – | – | 394.1206 | – | backward_elimination 0.3112, best_party 0.3348, cost_aware 0.3312, diversity_selection 0.4237, dynamic_selection 0.5896, equal_weights 0.5564, exhaustive_selection 0.3551, forward_selection 0.3754, learned_weights 0.6394, stacking 0.6796, threshold 0.4622, top_k 0.3717 | 97935360 | – |
| 7 | – | – | 0.0465 | 0.4158 | – | 13770752 | – |
| 8 | – | – | 308.0995 | – | backward_elimination 0.2811, best_party 0.3349, cost_aware 0.3034, diversity_selection 0.3477, dynamic_selection 0.5997, equal_weights 0.7090, exhaustive_selection 0.3428, forward_selection 0.3526, learned_weights 0.5735, stacking 0.6471, threshold 0.3646, top_k 0.3086 | 93736960 | – |
| 9 | – | – | 267.8726 | 0.6007 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
