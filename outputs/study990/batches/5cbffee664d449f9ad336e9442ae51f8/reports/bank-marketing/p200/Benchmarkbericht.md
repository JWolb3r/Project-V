# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48476 | 0.88378 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50132 | 0.88422 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52914 | 0.88577 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55559 | 0.88555 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 3 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 3 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 3 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 3 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 3 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49842 | 0.88510 |
| 3 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52254 | 0.88610 |
| 3 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 3 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 3 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57558 | 0.88787 |
| 3 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59280 | 0.88765 |
| 3 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 3 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 4 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63550 | 0.88356 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62548 | 0.88599 |
| 7 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 9 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 9 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 9 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 9 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50024 | 0.88533 |
| 9 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52424 | 0.88632 |
| 9 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 9 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 9 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54773 | 0.88577 |
| 9 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.57637 | 0.88687 |
| 9 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |
| 9 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62133 | 0.88522 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.01157 | -0.00055 |
| 2 | best_party | 8 | paired | +0.01157 | -0.00055 |
| 2 | cost_aware | 8 | paired | +0.01157 | -0.00055 |
| 2 | diversity_selection | 8 | paired | +0.01157 | -0.00055 |
| 2 | dynamic_selection | 8 | paired | -0.12915 | -0.00276 |
| 2 | equal_weights | 8 | paired | -0.11259 | -0.00232 |
| 2 | exhaustive_selection | 8 | paired | +0.01157 | -0.00055 |
| 2 | forward_selection | 8 | paired | +0.01157 | -0.00055 |
| 2 | learned_weights | 8 | paired | -0.08477 | -0.00077 |
| 2 | stacking | 8 | paired | -0.05832 | -0.00100 |
| 2 | threshold | 8 | paired | +0.01157 | -0.00055 |
| 2 | top_k | 8 | paired | +0.01157 | -0.00055 |
| 3 | backward_elimination | 5 | paired | +0.00911 | -0.00354 |
| 3 | best_party | 5 | paired | +0.00911 | -0.00354 |
| 3 | cost_aware | 5 | paired | +0.00911 | -0.00354 |
| 3 | diversity_selection | 5 | paired | +0.00911 | -0.00354 |
| 3 | dynamic_selection | 5 | paired | -0.12797 | -0.00199 |
| 3 | equal_weights | 5 | paired | -0.10385 | -0.00100 |
| 3 | exhaustive_selection | 5 | paired | +0.00911 | -0.00354 |
| 3 | forward_selection | 5 | paired | +0.00911 | -0.00354 |
| 3 | learned_weights | 5 | paired | -0.05082 | +0.00077 |
| 3 | stacking | 5 | paired | -0.03360 | +0.00055 |
| 3 | threshold | 5 | paired | +0.00911 | -0.00354 |
| 3 | top_k | 5 | paired | +0.00911 | -0.00354 |
| 4 | – | 5 | paired | +0.00911 | -0.00354 |
| 6 | – | 8 | paired | +0.01157 | -0.00055 |
| 7 | – | 1 | paired | +0.00650 | +0.00033 |
| 9 | backward_elimination | 1 | paired | +0.00650 | +0.00033 |
| 9 | best_party | 1 | paired | +0.00650 | +0.00033 |
| 9 | cost_aware | 1 | paired | +0.00650 | +0.00033 |
| 9 | diversity_selection | 1 | paired | +0.00650 | +0.00033 |
| 9 | dynamic_selection | 1 | paired | -0.11460 | +0.00044 |
| 9 | equal_weights | 1 | paired | -0.09060 | +0.00144 |
| 9 | exhaustive_selection | 1 | paired | +0.00650 | +0.00033 |
| 9 | forward_selection | 1 | paired | +0.00650 | +0.00033 |
| 9 | learned_weights | 1 | paired | -0.06710 | +0.00088 |
| 9 | stacking | 1 | paired | -0.03846 | +0.00199 |
| 9 | threshold | 1 | paired | +0.00650 | +0.00033 |
| 9 | top_k | 1 | paired | +0.00650 | +0.00033 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.10235 | -0.00063 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12391 | -0.00144 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04346 | +0.00052 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06756 | +0.00029 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00906 | -0.00125 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1846 | 1.4132 | – | – | – |
| 2 | – | – | 0.2535 | – | backward_elimination 1.2271, best_party 0.9511, cost_aware 1.1372, diversity_selection 1.0834, dynamic_selection 2.1803, equal_weights 2.0785, exhaustive_selection 1.1154, forward_selection 1.1771, learned_weights 2.2017, stacking 1.9881, threshold 1.1112, top_k 1.0642 | 5783552 | – |
| 3 | – | – | 0.3556 | – | backward_elimination 1.1172, best_party 1.0292, cost_aware 1.1483, diversity_selection 1.0029, dynamic_selection 2.1804, equal_weights 2.2473, exhaustive_selection 1.2311, forward_selection 1.1805, learned_weights 2.2605, stacking 1.7775, threshold 0.8954, top_k 0.8318 | 4972544 | – |
| 4 | – | – | 0.0295 | 1.1044 | – | 28672 | – |
| 5 | – | – | 0.1809 | 1.5809 | – | – | – |
| 6 | – | – | 0.0318 | 1.3298 | – | 36864 | – |
| 7 | – | – | 0.0275 | 1.2602 | – | 1142784 | – |
| 8 | – | – | 0.1403 | 1.2403 | – | – | – |
| 9 | – | – | 0.3909 | – | backward_elimination 0.9373, best_party 1.3888, cost_aware 1.0870, diversity_selection 1.3219, dynamic_selection 1.6148, equal_weights 1.8040, exhaustive_selection 1.3072, forward_selection 1.1380, learned_weights 1.9096, stacking 2.1981, threshold 1.1664, top_k 0.9105 | 5185536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
