# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35519 | 0.68590 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34133 | 0.69471 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47963 | 0.75136 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41307 | 0.74697 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 1 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.36584 | 0.69483 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35124 | 0.69702 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48004 | 0.75096 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41630 | 0.75452 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 3 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 4 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49013 | 0.74996 |
| 5 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 6 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 7 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48538 | 0.74986 |
| 8 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35865 | 0.69083 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34547 | 0.69105 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49139 | 0.75913 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.42293 | 0.75549 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |
| 9 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49532 | 0.75908 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.09870 | +0.03103 |
| 1 | best_party | 5 | paired | +0.09870 | +0.03103 |
| 1 | cost_aware | 5 | paired | +0.09870 | +0.03103 |
| 1 | diversity_selection | 5 | paired | +0.09870 | +0.03103 |
| 1 | dynamic_selection | 5 | paired | -0.03149 | -0.03293 |
| 1 | equal_weights | 5 | paired | -0.04534 | -0.02412 |
| 1 | exhaustive_selection | 5 | paired | +0.09870 | +0.03103 |
| 1 | forward_selection | 5 | paired | +0.09870 | +0.03103 |
| 1 | learned_weights | 5 | paired | +0.09296 | +0.03253 |
| 1 | stacking | 5 | paired | +0.02640 | +0.02813 |
| 1 | threshold | 5 | paired | +0.09870 | +0.03103 |
| 1 | top_k | 5 | paired | +0.09870 | +0.03103 |
| 3 | backward_elimination | 2 | paired | +0.09884 | +0.03116 |
| 3 | best_party | 2 | paired | +0.09884 | +0.03116 |
| 3 | cost_aware | 2 | paired | +0.09884 | +0.03116 |
| 3 | diversity_selection | 2 | paired | +0.09884 | +0.03116 |
| 3 | dynamic_selection | 2 | paired | -0.02545 | -0.02397 |
| 3 | equal_weights | 2 | paired | -0.04005 | -0.02178 |
| 3 | exhaustive_selection | 2 | paired | +0.09884 | +0.03116 |
| 3 | forward_selection | 2 | paired | +0.09884 | +0.03116 |
| 3 | learned_weights | 2 | paired | +0.08874 | +0.03216 |
| 3 | stacking | 2 | paired | +0.02501 | +0.03572 |
| 3 | threshold | 2 | paired | +0.09884 | +0.03116 |
| 3 | top_k | 2 | paired | +0.09884 | +0.03116 |
| 4 | – | 2 | paired | +0.09884 | +0.03116 |
| 7 | – | 5 | paired | +0.09870 | +0.03103 |
| 8 | – | 6 | paired | +0.11077 | +0.04082 |
| 9 | backward_elimination | 6 | paired | +0.11077 | +0.04082 |
| 9 | best_party | 6 | paired | +0.11077 | +0.04082 |
| 9 | cost_aware | 6 | paired | +0.11077 | +0.04082 |
| 9 | diversity_selection | 6 | paired | +0.11077 | +0.04082 |
| 9 | dynamic_selection | 6 | paired | -0.02590 | -0.02744 |
| 9 | equal_weights | 6 | paired | -0.03909 | -0.02722 |
| 9 | exhaustive_selection | 6 | paired | +0.11077 | +0.04082 |
| 9 | forward_selection | 6 | paired | +0.11077 | +0.04082 |
| 9 | learned_weights | 6 | paired | +0.10684 | +0.04086 |
| 9 | stacking | 6 | paired | +0.03838 | +0.03723 |
| 9 | threshold | 6 | paired | +0.11077 | +0.04082 |
| 9 | top_k | 6 | paired | +0.11077 | +0.04082 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02761 | -0.02811 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04149 | -0.02437 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.09618 | +0.03518 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02993 | +0.03369 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10277 | +0.03433 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7410 | – | backward_elimination 170.7758, best_party 169.0293, cost_aware 172.0508, diversity_selection 174.1319, dynamic_selection 204.9779, equal_weights 198.0014, exhaustive_selection 171.2982, forward_selection 170.0528, learned_weights 202.2568, stacking 196.7659, threshold 169.4195, top_k 168.5037 | 26501120 | – |
| 2 | – | – | 0.4395 | 152.7050 | – | – | – |
| 3 | – | – | 1.3854 | – | backward_elimination 169.2457, best_party 165.7183, cost_aware 132.2503, diversity_selection 118.8785, dynamic_selection 178.3224, equal_weights 202.1800, exhaustive_selection 151.4659, forward_selection 145.5304, learned_weights 176.8454, stacking 167.5623, threshold 131.4644, top_k 135.0322 | 24399872 | – |
| 4 | – | – | 0.1904 | 143.4327 | – | 3387392 | – |
| 5 | – | – | 0.6104 | 195.9540 | – | – | – |
| 6 | – | – | 0.6343 | 196.2192 | – | – | – |
| 7 | – | – | 0.2251 | 173.7413 | – | 2514944 | – |
| 8 | – | – | 0.2273 | 171.8069 | – | 3829760 | – |
| 9 | – | – | 1.8125 | – | backward_elimination 120.4145, best_party 113.6165, cost_aware 97.3275, diversity_selection 82.4520, dynamic_selection 100.5721, equal_weights 102.9611, exhaustive_selection 80.9005, forward_selection 74.6890, learned_weights 94.4986, stacking 93.0226, threshold 77.0864, top_k 75.7199 | 23793664 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
