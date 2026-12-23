# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47997 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48267 | 0.91900 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50552 | 0.91789 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50578 | 0.91773 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48267 | 0.91900 |
| 1 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50719 | 0.91745 |
| 5 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 6 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47917 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50291 | 0.91865 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |
| 8 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.50319 | 0.91851 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00086 | +0.00002 |
| 1 | best_party | 2 | paired | -0.00086 | +0.00002 |
| 1 | cost_aware | 2 | paired | -0.00086 | +0.00002 |
| 1 | diversity_selection | 2 | paired | -0.00086 | +0.00002 |
| 1 | dynamic_selection | 2 | paired | -0.02808 | +0.00184 |
| 1 | equal_weights | 2 | paired | -0.02538 | +0.00156 |
| 1 | exhaustive_selection | 2 | paired | -0.00086 | +0.00002 |
| 1 | forward_selection | 2 | paired | -0.00086 | +0.00002 |
| 1 | learned_weights | 2 | paired | -0.00253 | +0.00046 |
| 1 | stacking | 2 | paired | -0.00228 | +0.00029 |
| 1 | threshold | 2 | paired | -0.02538 | +0.00156 |
| 1 | top_k | 2 | paired | -0.00086 | +0.00002 |
| 3 | backward_elimination | 5 | paired | -0.02870 | +0.00332 |
| 3 | best_party | 5 | paired | -0.02870 | +0.00332 |
| 3 | cost_aware | 5 | paired | -0.02870 | +0.00332 |
| 3 | diversity_selection | 5 | paired | -0.02870 | +0.00332 |
| 3 | dynamic_selection | 5 | paired | -0.02870 | +0.00332 |
| 3 | equal_weights | 5 | paired | -0.02870 | +0.00332 |
| 3 | exhaustive_selection | 5 | paired | -0.02870 | +0.00332 |
| 3 | forward_selection | 5 | paired | -0.02870 | +0.00332 |
| 3 | learned_weights | 5 | paired | -0.02870 | +0.00332 |
| 3 | stacking | 5 | paired | -0.02870 | +0.00332 |
| 3 | threshold | 5 | paired | -0.02870 | +0.00332 |
| 3 | top_k | 5 | paired | -0.02870 | +0.00332 |
| 4 | – | 2 | paired | -0.00086 | +0.00002 |
| 7 | backward_elimination | 6 | paired | -0.00286 | +0.00031 |
| 7 | best_party | 6 | paired | -0.00286 | +0.00031 |
| 7 | cost_aware | 6 | paired | -0.00286 | +0.00031 |
| 7 | diversity_selection | 6 | paired | -0.00286 | +0.00031 |
| 7 | dynamic_selection | 6 | paired | -0.02708 | +0.00107 |
| 7 | equal_weights | 6 | paired | -0.02709 | +0.00106 |
| 7 | exhaustive_selection | 6 | paired | -0.00286 | +0.00031 |
| 7 | forward_selection | 6 | paired | -0.00286 | +0.00031 |
| 7 | learned_weights | 6 | paired | -0.02688 | +0.00107 |
| 7 | stacking | 6 | paired | -0.00314 | +0.00046 |
| 7 | threshold | 6 | paired | -0.02709 | +0.00106 |
| 7 | top_k | 6 | paired | -0.00286 | +0.00031 |
| 8 | – | 5 | paired | -0.02870 | +0.00332 |
| 9 | – | 6 | paired | -0.00286 | +0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01937 | +0.00162 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02795 | +0.00208 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02706 | +0.00198 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02706 | +0.00198 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01137 | +0.00135 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01081 | +0.00121 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 661.2799 | – | backward_elimination 0.4765, best_party 0.6451, cost_aware 0.7367, diversity_selection 0.5279, dynamic_selection 1.2782, equal_weights 1.2145, exhaustive_selection 0.5911, forward_selection 0.7189, learned_weights 1.3923, stacking 1.2978, threshold 1.2012, top_k 0.5781 | 21901312 | – |
| 2 | – | – | 536.9282 | 1.6937 | – | – | – |
| 3 | – | – | 15.4238 | – | backward_elimination 0.7646, best_party 0.4649, cost_aware 0.5947, diversity_selection 0.6981, dynamic_selection 1.5503, equal_weights 1.1652, exhaustive_selection 0.6056, forward_selection 0.9229, learned_weights 1.1746, stacking 1.5171, threshold 1.3693, top_k 0.4926 | 30052352 | – |
| 4 | – | – | 0.1139 | 0.7611 | – | 7053312 | – |
| 5 | – | – | 522.4574 | 1.2841 | – | – | – |
| 6 | – | – | 571.6135 | 2.1072 | – | – | – |
| 7 | – | – | 754.7907 | – | backward_elimination 0.4715, best_party 0.6846, cost_aware 0.9651, diversity_selection 0.4994, dynamic_selection 1.1045, equal_weights 1.1105, exhaustive_selection 1.1220, forward_selection 0.8811, learned_weights 0.9076, stacking 0.9022, threshold 1.0418, top_k 0.5388 | 34701312 | – |
| 8 | – | – | 0.1802 | 1.1995 | – | 7725056 | – |
| 9 | – | – | 0.2145 | 0.9095 | – | 8458240 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
