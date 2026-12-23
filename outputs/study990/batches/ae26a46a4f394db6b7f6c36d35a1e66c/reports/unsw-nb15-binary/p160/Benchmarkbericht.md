# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88122 | 0.89078 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88122 | 0.89078 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88118 | 0.89073 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88362 | 0.89217 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84143 | 0.85233 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84143 | 0.85233 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88362 | 0.89217 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87632 | 0.88620 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88362 | 0.89217 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88362 | 0.89217 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88362 | 0.89217 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.84950 | 0.86012 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87327 | 0.88346 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88362 | 0.89217 |
| 2 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88362 | 0.89217 |
| 3 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85932 | 0.86984 |
| 4 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87401 | 0.88318 |
| 5 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 6 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87972 | 0.88874 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87436 | 0.88393 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87436 | 0.88393 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87972 | 0.88874 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87999 | 0.88918 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87972 | 0.88874 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87972 | 0.88874 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87972 | 0.88874 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87485 | 0.88441 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87755 | 0.88671 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87972 | 0.88874 |
| 7 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87972 | 0.88874 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89263 | 0.90134 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00098 | +0.00173 |
| 1 | best_party | 8 | paired | +0.00098 | +0.00173 |
| 1 | cost_aware | 8 | paired | +0.00098 | +0.00173 |
| 1 | diversity_selection | 8 | paired | +0.00819 | +0.00934 |
| 1 | dynamic_selection | 8 | paired | +0.00098 | +0.00173 |
| 1 | equal_weights | 8 | paired | +0.00819 | +0.00934 |
| 1 | exhaustive_selection | 8 | paired | +0.00098 | +0.00173 |
| 1 | forward_selection | 8 | paired | +0.00098 | +0.00173 |
| 1 | learned_weights | 8 | paired | +0.00098 | +0.00173 |
| 1 | stacking | 8 | paired | +0.00814 | +0.00928 |
| 1 | threshold | 8 | paired | +0.00098 | +0.00173 |
| 1 | top_k | 8 | paired | +0.00098 | +0.00173 |
| 2 | backward_elimination | 6 | paired | +0.00668 | +0.00668 |
| 2 | best_party | 6 | paired | -0.03551 | -0.03316 |
| 2 | cost_aware | 6 | paired | -0.03551 | -0.03316 |
| 2 | diversity_selection | 6 | paired | +0.00668 | +0.00668 |
| 2 | dynamic_selection | 6 | paired | -0.00062 | +0.00071 |
| 2 | equal_weights | 6 | paired | +0.00668 | +0.00668 |
| 2 | exhaustive_selection | 6 | paired | +0.00668 | +0.00668 |
| 2 | forward_selection | 6 | paired | +0.00668 | +0.00668 |
| 2 | learned_weights | 6 | paired | -0.02743 | -0.02537 |
| 2 | stacking | 6 | paired | -0.00367 | -0.00203 |
| 2 | threshold | 6 | paired | +0.00668 | +0.00668 |
| 2 | top_k | 6 | paired | +0.00668 | +0.00668 |
| 3 | – | 5 | paired | -0.02009 | -0.01816 |
| 4 | – | 8 | paired | +0.00098 | +0.00173 |
| 7 | backward_elimination | 5 | paired | +0.00030 | +0.00074 |
| 7 | best_party | 5 | paired | -0.00506 | -0.00407 |
| 7 | cost_aware | 5 | paired | -0.00506 | -0.00407 |
| 7 | diversity_selection | 5 | paired | +0.00030 | +0.00074 |
| 7 | dynamic_selection | 5 | paired | +0.00057 | +0.00118 |
| 7 | equal_weights | 5 | paired | +0.00030 | +0.00074 |
| 7 | exhaustive_selection | 5 | paired | +0.00030 | +0.00074 |
| 7 | forward_selection | 5 | paired | +0.00030 | +0.00074 |
| 7 | learned_weights | 5 | paired | -0.00456 | -0.00359 |
| 7 | stacking | 5 | paired | -0.00186 | -0.00129 |
| 7 | threshold | 5 | paired | +0.00030 | +0.00074 |
| 7 | top_k | 5 | paired | +0.00030 | +0.00074 |
| 9 | – | 6 | paired | +0.01570 | +0.01585 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00031 | +0.00121 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00266 | +0.00305 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00114 | -0.00019 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00087 | +0.00199 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00506 | +0.00558 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01034 | -0.00908 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00506 | +0.00558 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00266 | +0.00305 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00266 | +0.00305 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00266 | +0.00305 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01320 | -0.01183 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01320 | -0.01183 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00266 | +0.00305 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 163.0535 | – | backward_elimination 1.4500, best_party 2.0000, cost_aware 1.7364, diversity_selection 2.9997, dynamic_selection 2.6760, equal_weights 2.0307, exhaustive_selection 1.5331, forward_selection 1.0255, learned_weights 2.3176, stacking 2.0372, threshold 1.5811, top_k 1.6355 | 25767936 | – |
| 2 | – | – | 188.0866 | – | backward_elimination 2.3304, best_party 0.6890, cost_aware 0.6975, diversity_selection 2.5863, dynamic_selection 2.3306, equal_weights 2.1001, exhaustive_selection 2.3929, forward_selection 2.5629, learned_weights 2.4374, stacking 2.8010, threshold 2.1921, top_k 1.8316 | 24838144 | – |
| 3 | – | – | 0.1653 | 1.0621 | – | 3416064 | – |
| 4 | – | – | 0.1456 | 1.7979 | – | 3375104 | – |
| 5 | – | – | 144.7537 | 2.3467 | – | – | – |
| 6 | – | – | 150.6007 | 1.6951 | – | – | – |
| 7 | – | – | 288.9762 | – | backward_elimination 1.9208, best_party 1.2802, cost_aware 0.9925, diversity_selection 3.3606, dynamic_selection 2.8921, equal_weights 2.2275, exhaustive_selection 1.9959, forward_selection 2.0359, learned_weights 2.2552, stacking 2.0045, threshold 2.7546, top_k 2.8122 | 24330240 | – |
| 8 | – | – | 174.9959 | 1.6748 | – | – | – |
| 9 | – | – | 0.1021 | 1.3072 | – | 4026368 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
