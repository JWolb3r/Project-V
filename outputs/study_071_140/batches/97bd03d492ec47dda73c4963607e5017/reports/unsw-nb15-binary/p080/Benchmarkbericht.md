# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86239 | 0.87127 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88669 | 0.89495 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88364 | 0.89225 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88364 | 0.89225 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88669 | 0.89495 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89077 | 0.89930 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88901 | 0.89747 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88669 | 0.89495 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88669 | 0.89495 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88364 | 0.89225 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89255 | 0.90080 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88901 | 0.89747 |
| 2 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88669 | 0.89495 |
| 3 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86304 | 0.87185 |
| 4 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 5 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89149 | 0.90041 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90234 | 0.91102 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90234 | 0.91102 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89076 | 0.89950 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89274 | 0.90167 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89076 | 0.89950 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89149 | 0.90041 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89149 | 0.90041 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89366 | 0.90242 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89503 | 0.90387 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89076 | 0.89950 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89149 | 0.90041 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89289 | 0.90100 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88249 | 0.89126 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88249 | 0.89126 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89289 | 0.90100 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89617 | 0.90479 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89334 | 0.90201 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89289 | 0.90100 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89289 | 0.90100 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88249 | 0.89126 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89656 | 0.90473 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89334 | 0.90201 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89289 | 0.90100 |
| 8 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85995 | 0.86886 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02981 | -0.02906 |
| 2 | backward_elimination | 4 | paired | -0.00550 | -0.00539 |
| 2 | best_party | 4 | paired | -0.00855 | -0.00809 |
| 2 | cost_aware | 4 | paired | -0.00855 | -0.00809 |
| 2 | diversity_selection | 4 | paired | -0.00550 | -0.00539 |
| 2 | dynamic_selection | 4 | paired | -0.00142 | -0.00104 |
| 2 | equal_weights | 4 | paired | -0.00318 | -0.00287 |
| 2 | exhaustive_selection | 4 | paired | -0.00550 | -0.00539 |
| 2 | forward_selection | 4 | paired | -0.00550 | -0.00539 |
| 2 | learned_weights | 4 | paired | -0.00855 | -0.00809 |
| 2 | stacking | 4 | paired | +0.00036 | +0.00046 |
| 2 | threshold | 4 | paired | -0.00318 | -0.00287 |
| 2 | top_k | 4 | paired | -0.00550 | -0.00539 |
| 3 | – | 9 | paired | -0.02991 | -0.02930 |
| 6 | backward_elimination | 5 | paired | -0.00159 | -0.00086 |
| 6 | best_party | 5 | paired | +0.00926 | +0.00976 |
| 6 | cost_aware | 5 | paired | +0.00926 | +0.00976 |
| 6 | diversity_selection | 5 | paired | -0.00232 | -0.00177 |
| 6 | dynamic_selection | 5 | paired | -0.00033 | +0.00040 |
| 6 | equal_weights | 5 | paired | -0.00232 | -0.00177 |
| 6 | exhaustive_selection | 5 | paired | -0.00159 | -0.00086 |
| 6 | forward_selection | 5 | paired | -0.00159 | -0.00086 |
| 6 | learned_weights | 5 | paired | +0.00058 | +0.00116 |
| 6 | stacking | 5 | paired | +0.00196 | +0.00261 |
| 6 | threshold | 5 | paired | -0.00232 | -0.00177 |
| 6 | top_k | 5 | paired | -0.00159 | -0.00086 |
| 7 | backward_elimination | 9 | paired | -0.00006 | -0.00015 |
| 7 | best_party | 9 | paired | -0.01047 | -0.00990 |
| 7 | cost_aware | 9 | paired | -0.01047 | -0.00990 |
| 7 | diversity_selection | 9 | paired | -0.00006 | -0.00015 |
| 7 | dynamic_selection | 9 | paired | +0.00321 | +0.00364 |
| 7 | equal_weights | 9 | paired | +0.00038 | +0.00086 |
| 7 | exhaustive_selection | 9 | paired | -0.00006 | -0.00015 |
| 7 | forward_selection | 9 | paired | -0.00006 | -0.00015 |
| 7 | learned_weights | 9 | paired | -0.01047 | -0.00990 |
| 7 | stacking | 9 | paired | +0.00361 | +0.00358 |
| 7 | threshold | 9 | paired | +0.00038 | +0.00086 |
| 7 | top_k | 9 | paired | -0.00006 | -0.00015 |
| 8 | – | 5 | paired | -0.03313 | -0.03241 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00239 | -0.00213 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00325 | -0.00274 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00239 | -0.00213 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00239 | -0.00213 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03095 | -0.03026 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00325 | -0.00274 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00171 | -0.00126 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00197 | +0.00221 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00263 | -0.00244 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00615 | -0.00561 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00239 | -0.00213 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00048 | +0.00100 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00171 | -0.00126 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0196 | 0.6900 | – | – | – |
| 2 | – | – | 8.7352 | – | backward_elimination 1.5122, best_party 0.7101, cost_aware 0.7125, diversity_selection 1.3556, dynamic_selection 2.0006, equal_weights 2.0456, exhaustive_selection 1.4890, forward_selection 1.3915, learned_weights 2.0757, stacking 2.0456, threshold 2.0521, top_k 1.4563 | – | – |
| 3 | – | – | 0.0225 | 0.7468 | – | – | – |
| 4 | – | – | 3.7988 | 0.9745 | – | – | – |
| 5 | – | – | 3.8622 | 0.9202 | – | – | – |
| 6 | – | – | 8.7658 | – | backward_elimination 1.5272, best_party 0.6524, cost_aware 0.6824, diversity_selection 2.2056, dynamic_selection 2.0712, equal_weights 2.1642, exhaustive_selection 1.4623, forward_selection 1.4065, learned_weights 2.1217, stacking 2.1264, threshold 2.1572, top_k 1.4551 | – | – |
| 7 | – | – | 8.8856 | – | backward_elimination 1.3720, best_party 0.6536, cost_aware 0.6919, diversity_selection 1.4045, dynamic_selection 2.0855, equal_weights 2.0973, exhaustive_selection 1.3041, forward_selection 1.3246, learned_weights 2.1402, stacking 2.0709, threshold 2.1397, top_k 1.4221 | – | – |
| 8 | – | – | 0.0191 | 0.6819 | – | – | – |
| 9 | – | – | 3.8026 | 0.8854 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
