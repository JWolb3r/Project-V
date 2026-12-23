# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87175 | 0.88147 |
| 2 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87149 | 0.88165 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90859 | 0.91784 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87149 | 0.88165 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90859 | 0.91784 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90859 | 0.91784 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89165 | 0.90200 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85648 | 0.86622 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90859 | 0.91784 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90859 | 0.91784 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87344 | 0.88371 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88399 | 0.89328 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89072 | 0.90027 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89072 | 0.90027 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88586 | 0.89483 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86903 | 0.87785 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86903 | 0.87785 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88586 | 0.89483 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89132 | 0.90122 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88495 | 0.89505 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88586 | 0.89483 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88586 | 0.89483 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87862 | 0.88737 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89078 | 0.89974 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88779 | 0.89779 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88373 | 0.89235 |
| 5 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88582 | 0.89701 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82118 | 0.83032 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82118 | 0.83032 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88582 | 0.89701 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87874 | 0.88929 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88376 | 0.89438 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88582 | 0.89701 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88582 | 0.89701 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87986 | 0.89039 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87689 | 0.88794 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87324 | 0.88381 |
| 7 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88058 | 0.89106 |
| 8 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85208 | 0.86378 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00519 | -0.00402 |
| 2 | – | 5 | paired | -0.00793 | -0.00635 |
| 3 | backward_elimination | 5 | paired | +0.02917 | +0.02984 |
| 3 | best_party | 5 | paired | -0.00793 | -0.00635 |
| 3 | cost_aware | 5 | paired | +0.02917 | +0.02984 |
| 3 | diversity_selection | 5 | paired | +0.02917 | +0.02984 |
| 3 | dynamic_selection | 5 | paired | +0.01223 | +0.01400 |
| 3 | equal_weights | 5 | paired | -0.02294 | -0.02178 |
| 3 | exhaustive_selection | 5 | paired | +0.02917 | +0.02984 |
| 3 | forward_selection | 5 | paired | +0.02917 | +0.02984 |
| 3 | learned_weights | 5 | paired | -0.00597 | -0.00429 |
| 3 | stacking | 5 | paired | +0.00458 | +0.00528 |
| 3 | threshold | 5 | paired | +0.01130 | +0.01227 |
| 3 | top_k | 5 | paired | +0.01130 | +0.01227 |
| 4 | backward_elimination | 6 | paired | +0.00892 | +0.00934 |
| 4 | best_party | 6 | paired | -0.00791 | -0.00764 |
| 4 | cost_aware | 6 | paired | -0.00791 | -0.00764 |
| 4 | diversity_selection | 6 | paired | +0.00892 | +0.00934 |
| 4 | dynamic_selection | 6 | paired | +0.01438 | +0.01573 |
| 4 | equal_weights | 6 | paired | +0.00801 | +0.00956 |
| 4 | exhaustive_selection | 6 | paired | +0.00892 | +0.00934 |
| 4 | forward_selection | 6 | paired | +0.00892 | +0.00934 |
| 4 | learned_weights | 6 | paired | +0.00168 | +0.00188 |
| 4 | stacking | 6 | paired | +0.01384 | +0.01425 |
| 4 | threshold | 6 | paired | +0.01085 | +0.01230 |
| 4 | top_k | 6 | paired | +0.00679 | +0.00686 |
| 7 | backward_elimination | 9 | paired | +0.01278 | +0.01556 |
| 7 | best_party | 9 | paired | -0.05185 | -0.05113 |
| 7 | cost_aware | 9 | paired | -0.05185 | -0.05113 |
| 7 | diversity_selection | 9 | paired | +0.01278 | +0.01556 |
| 7 | dynamic_selection | 9 | paired | +0.00571 | +0.00784 |
| 7 | equal_weights | 9 | paired | +0.01073 | +0.01293 |
| 7 | exhaustive_selection | 9 | paired | +0.01278 | +0.01556 |
| 7 | forward_selection | 9 | paired | +0.01278 | +0.01556 |
| 7 | learned_weights | 9 | paired | +0.00683 | +0.00894 |
| 7 | stacking | 9 | paired | +0.00386 | +0.00649 |
| 7 | threshold | 9 | paired | +0.00020 | +0.00237 |
| 7 | top_k | 9 | paired | +0.00755 | +0.00961 |
| 8 | – | 9 | paired | -0.02095 | -0.01767 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00140 | +0.00024 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01077 | +0.01252 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02256 | -0.02171 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01696 | +0.01825 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01696 | +0.01825 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01696 | +0.01825 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00743 | +0.00867 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01136 | -0.00935 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00085 | +0.00217 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00745 | +0.00898 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00855 | +0.00958 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01020 | -0.00964 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01696 | +0.01825 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0473 | 2.5775 | – | 2670592 | – |
| 2 | – | – | 0.0417 | 1.9263 | – | 2879488 | – |
| 3 | – | – | 506.0697 | – | backward_elimination 1.7286, best_party 1.4719, cost_aware 2.3023, diversity_selection 1.5021, dynamic_selection 4.4804, equal_weights 3.7294, exhaustive_selection 1.9874, forward_selection 1.7509, learned_weights 5.3366, stacking 3.5668, threshold 2.3855, top_k 2.6333 | 23298048 | – |
| 4 | – | – | 579.3781 | – | backward_elimination 3.1295, best_party 0.6240, cost_aware 0.6803, diversity_selection 2.3743, dynamic_selection 3.1560, equal_weights 3.2402, exhaustive_selection 2.0775, forward_selection 2.6591, learned_weights 3.1228, stacking 3.4102, threshold 2.6771, top_k 1.9849 | 24457216 | – |
| 5 | – | – | 169.8440 | 2.3331 | – | – | – |
| 6 | – | – | 162.7493 | 2.3996 | – | – | – |
| 7 | – | – | 448.1115 | – | backward_elimination 4.5256, best_party 0.5326, cost_aware 0.5429, diversity_selection 3.5105, dynamic_selection 2.9719, equal_weights 4.6808, exhaustive_selection 3.2390, forward_selection 2.7356, learned_weights 4.2684, stacking 3.3115, threshold 2.8683, top_k 1.5177 | 25571328 | – |
| 8 | – | – | 0.0464 | 1.7924 | – | 4210688 | – |
| 9 | – | – | 159.8839 | 1.3132 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
