# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24863 | 0.70288 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24102 | 0.69108 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.20800 | 0.61566 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25619 | 0.70846 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33435 | 0.72966 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25641 | 0.70859 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23026 | 0.65995 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23294 | 0.66839 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23476 | 0.67421 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.14711 | 0.51100 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24303 | 0.69145 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26125 | 0.68805 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24318 | 0.69191 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24505 | 0.70476 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24505 | 0.70476 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24505 | 0.70476 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24215 | 0.69579 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.22011 | 0.62764 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23491 | 0.66843 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24505 | 0.70476 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24505 | 0.70476 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24517 | 0.70500 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27412 | 0.71309 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.23491 | 0.66843 |
| 9 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24505 | 0.70476 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09315 | -0.04504 |
| 3 | – | 7 | paired | +0.01142 | +0.00761 |
| 4 | backward_elimination | 7 | paired | +0.01142 | +0.00761 |
| 4 | best_party | 7 | paired | +0.01142 | +0.00761 |
| 4 | cost_aware | 7 | paired | +0.01142 | +0.00761 |
| 4 | diversity_selection | 7 | paired | +0.00364 | +0.00190 |
| 4 | dynamic_selection | 7 | paired | -0.00397 | -0.00990 |
| 4 | equal_weights | 7 | paired | -0.03699 | -0.08531 |
| 4 | exhaustive_selection | 7 | paired | +0.01142 | +0.00761 |
| 4 | forward_selection | 7 | paired | +0.01142 | +0.00761 |
| 4 | learned_weights | 7 | paired | +0.01120 | +0.00748 |
| 4 | stacking | 7 | paired | +0.08936 | +0.02868 |
| 4 | threshold | 7 | paired | +0.01142 | +0.00761 |
| 4 | top_k | 7 | paired | +0.01142 | +0.00761 |
| 5 | – | 6 | paired | -0.03565 | -0.05631 |
| 8 | backward_elimination | 1 | paired | -0.09315 | -0.04504 |
| 8 | best_party | 1 | paired | -0.09315 | -0.04504 |
| 8 | cost_aware | 1 | paired | -0.09315 | -0.04504 |
| 8 | diversity_selection | 1 | paired | -0.10339 | -0.06857 |
| 8 | dynamic_selection | 1 | paired | -0.10158 | -0.06275 |
| 8 | equal_weights | 1 | paired | -0.18922 | -0.22595 |
| 8 | exhaustive_selection | 1 | paired | -0.09315 | -0.04504 |
| 8 | forward_selection | 1 | paired | -0.09315 | -0.04504 |
| 8 | learned_weights | 1 | paired | -0.09330 | -0.04551 |
| 8 | stacking | 1 | paired | -0.07508 | -0.04891 |
| 8 | threshold | 1 | paired | -0.09315 | -0.04504 |
| 8 | top_k | 1 | paired | -0.09315 | -0.04504 |
| 9 | backward_elimination | 6 | paired | -0.02085 | -0.01150 |
| 9 | best_party | 6 | paired | -0.02085 | -0.01150 |
| 9 | cost_aware | 6 | paired | -0.02085 | -0.01150 |
| 9 | diversity_selection | 6 | paired | -0.02376 | -0.02047 |
| 9 | dynamic_selection | 6 | paired | -0.04579 | -0.08862 |
| 9 | equal_weights | 6 | paired | -0.03100 | -0.04783 |
| 9 | exhaustive_selection | 6 | paired | -0.02085 | -0.01150 |
| 9 | forward_selection | 6 | paired | -0.02085 | -0.01150 |
| 9 | learned_weights | 6 | paired | -0.02074 | -0.01126 |
| 9 | stacking | 6 | paired | +0.00821 | -0.00317 |
| 9 | threshold | 6 | paired | -0.03100 | -0.04783 |
| 9 | top_k | 6 | paired | -0.02085 | -0.01150 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03428 | -0.01643 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03420 | -0.01631 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03420 | -0.01631 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.00750 | -0.00780 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03420 | -0.01631 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08573 | -0.11970 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03758 | -0.02842 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04117 | -0.02905 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03420 | -0.01631 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03913 | -0.03125 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05045 | -0.05376 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03420 | -0.01631 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03420 | -0.01631 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 193.4346 | 2.6427 | – | – | – |
| 2 | – | – | 0.0506 | 1.6199 | – | 4845568 | – |
| 3 | – | – | 0.0684 | 1.0704 | – | 3440640 | – |
| 4 | – | – | 341.8696 | – | backward_elimination 0.9277, best_party 0.6398, cost_aware 0.5104, diversity_selection 2.9449, dynamic_selection 4.0888, equal_weights 3.3674, exhaustive_selection 1.0085, forward_selection 0.7653, learned_weights 3.2370, stacking 3.8876, threshold 0.9552, top_k 0.8686 | 24047616 | – |
| 5 | – | – | 0.0848 | 1.0018 | – | 3440640 | – |
| 6 | – | – | 196.8443 | 1.8823 | – | – | – |
| 7 | – | – | 199.4334 | 1.9959 | – | – | – |
| 8 | – | – | 181.8961 | – | backward_elimination 1.7895, best_party 1.0777, cost_aware 2.7260, diversity_selection 2.4778, dynamic_selection 2.9235, equal_weights 2.9180, exhaustive_selection 1.9001, forward_selection 1.5688, learned_weights 2.3387, stacking 3.2501, threshold 1.6018, top_k 1.2183 | 25300992 | – |
| 9 | – | – | 468.1499 | – | backward_elimination 0.7815, best_party 1.0218, cost_aware 1.2207, diversity_selection 1.7864, dynamic_selection 4.6641, equal_weights 3.2528, exhaustive_selection 0.6417, forward_selection 0.7161, learned_weights 2.6870, stacking 2.2308, threshold 2.6948, top_k 0.5457 | 24985600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
