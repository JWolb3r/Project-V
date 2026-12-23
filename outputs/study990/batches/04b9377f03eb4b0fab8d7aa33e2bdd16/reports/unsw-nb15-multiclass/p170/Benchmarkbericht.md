# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.15079 | 0.53272 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14980 | 0.53429 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14980 | 0.53429 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.15079 | 0.53272 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14666 | 0.53318 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14860 | 0.53290 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.15079 | 0.53272 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.15079 | 0.53272 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14972 | 0.53517 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19319 | 0.55980 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14747 | 0.53332 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14860 | 0.53290 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.21444 | 0.61550 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20154 | 0.58193 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23259 | 0.63728 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.27033 | 0.64473 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23270 | 0.63735 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 7 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14426 | 0.52080 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.15215 | 0.53809 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14590 | 0.52091 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.25161 | 0.64503 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19501 | 0.58362 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.15731 | 0.54261 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.21749 | -0.39688 |
| 3 | backward_elimination | 7 | paired | -0.09420 | -0.16826 |
| 3 | best_party | 7 | paired | -0.09519 | -0.16669 |
| 3 | cost_aware | 7 | paired | -0.09519 | -0.16669 |
| 3 | diversity_selection | 7 | paired | -0.09420 | -0.16826 |
| 3 | dynamic_selection | 7 | paired | -0.09833 | -0.16779 |
| 3 | equal_weights | 7 | paired | -0.09639 | -0.16807 |
| 3 | exhaustive_selection | 7 | paired | -0.09420 | -0.16826 |
| 3 | forward_selection | 7 | paired | -0.09420 | -0.16826 |
| 3 | learned_weights | 7 | paired | -0.09527 | -0.16580 |
| 3 | stacking | 7 | paired | -0.05180 | -0.14118 |
| 3 | threshold | 7 | paired | -0.09752 | -0.16766 |
| 3 | top_k | 7 | paired | -0.09639 | -0.16807 |
| 4 | backward_elimination | 5 | paired | -0.03321 | -0.07891 |
| 4 | best_party | 5 | paired | -0.03321 | -0.07891 |
| 4 | cost_aware | 5 | paired | -0.03321 | -0.07891 |
| 4 | diversity_selection | 5 | paired | -0.03321 | -0.07891 |
| 4 | dynamic_selection | 5 | paired | -0.05146 | -0.10076 |
| 4 | equal_weights | 5 | paired | -0.06437 | -0.13433 |
| 4 | exhaustive_selection | 5 | paired | -0.03321 | -0.07891 |
| 4 | forward_selection | 5 | paired | -0.03321 | -0.07891 |
| 4 | learned_weights | 5 | paired | -0.03331 | -0.07898 |
| 4 | stacking | 5 | paired | +0.00442 | -0.07153 |
| 4 | threshold | 5 | paired | -0.03321 | -0.07891 |
| 4 | top_k | 5 | paired | -0.03321 | -0.07891 |
| 6 | – | 7 | paired | -0.19658 | -0.38160 |
| 8 | backward_elimination | 1 | paired | -0.14132 | -0.15334 |
| 8 | best_party | 1 | paired | -0.14132 | -0.15334 |
| 8 | cost_aware | 1 | paired | -0.14132 | -0.15334 |
| 8 | diversity_selection | 1 | paired | -0.14132 | -0.15334 |
| 8 | dynamic_selection | 1 | paired | -0.19207 | -0.21616 |
| 8 | equal_weights | 1 | paired | -0.18418 | -0.19887 |
| 8 | exhaustive_selection | 1 | paired | -0.14132 | -0.15334 |
| 8 | forward_selection | 1 | paired | -0.14132 | -0.15334 |
| 8 | learned_weights | 1 | paired | -0.19043 | -0.21605 |
| 8 | stacking | 1 | paired | -0.08472 | -0.09192 |
| 8 | threshold | 1 | paired | -0.14132 | -0.15334 |
| 8 | top_k | 1 | paired | -0.14132 | -0.15334 |
| 9 | – | 1 | paired | -0.17902 | -0.19435 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11498 | -0.16709 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04403 | -0.10154 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08958 | -0.13350 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08958 | -0.13350 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11396 | -0.16157 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08958 | -0.13350 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.10634 | -0.15361 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.19770 | -0.32428 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09068 | -0.13330 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08991 | -0.13298 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09031 | -0.13344 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08958 | -0.13350 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08991 | -0.13298 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 195.8956 | 1.9089 | – | – | – |
| 2 | – | – | 0.0489 | 2.1991 | – | 3203072 | – |
| 3 | – | – | 276.3540 | – | backward_elimination 1.6403, best_party 0.4942, cost_aware 0.4605, diversity_selection 2.0865, dynamic_selection 2.7963, equal_weights 2.3532, exhaustive_selection 2.2605, forward_selection 2.0116, learned_weights 2.7638, stacking 2.4110, threshold 0.9309, top_k 2.8622 | 25546752 | – |
| 4 | – | – | 136.9518 | – | backward_elimination 0.7182, best_party 0.6829, cost_aware 0.5199, diversity_selection 0.6956, dynamic_selection 2.5355, equal_weights 2.5634, exhaustive_selection 0.6473, forward_selection 0.6856, learned_weights 2.1158, stacking 2.4350, threshold 0.5040, top_k 0.7209 | 25071616 | – |
| 5 | – | – | 191.4202 | 2.0280 | – | – | – |
| 6 | – | – | 0.0489 | 2.8947 | – | 2060288 | – |
| 7 | – | – | 191.1384 | 1.9666 | – | – | – |
| 8 | – | – | 425.5394 | – | backward_elimination 0.8168, best_party 0.7242, cost_aware 0.4526, diversity_selection 0.4657, dynamic_selection 2.5554, equal_weights 2.2849, exhaustive_selection 0.6193, forward_selection 0.6032, learned_weights 2.3458, stacking 2.5597, threshold 0.5800, top_k 0.6777 | 26976256 | – |
| 9 | – | – | 0.0385 | 1.5206 | – | 3981312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
