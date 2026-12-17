# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69222 | 0.69366 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56198 | 0.56373 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69238 | 0.69375 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69238 | 0.69375 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65330 | 0.67558 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69512 | 0.69729 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69222 | 0.69366 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69222 | 0.69366 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69236 | 0.69373 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69469 | 0.69623 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56198 | 0.56373 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69512 | 0.69729 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.73194 | 0.74652 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.73470 | 0.77961 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71114 | 0.72955 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71114 | 0.72955 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.74090 | 0.77308 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69335 | 0.69548 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.73194 | 0.74652 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71114 | 0.72955 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.74518 | 0.77141 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.74459 | 0.76879 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60752 | 0.60785 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72883 | 0.74239 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60752 | 0.60785 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69736 | 0.69961 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60962 | 0.60963 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69122 | 0.69316 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69736 | 0.69961 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.67236 | 0.69258 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69736 | 0.69961 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69736 | 0.69961 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69736 | 0.69961 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70315 | 0.70645 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70927 | 0.71301 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61753 | 0.61769 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69736 | 0.69961 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45610 | 0.47134 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 8 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45595 | 0.47122 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.07049 | +0.07184 |
| 2 | best_party | 8 | paired | -0.05975 | -0.05809 |
| 2 | cost_aware | 8 | paired | +0.07065 | +0.07193 |
| 2 | diversity_selection | 8 | paired | +0.07065 | +0.07193 |
| 2 | dynamic_selection | 8 | paired | +0.03157 | +0.05376 |
| 2 | equal_weights | 8 | paired | +0.07338 | +0.07547 |
| 2 | exhaustive_selection | 8 | paired | +0.07049 | +0.07184 |
| 2 | forward_selection | 8 | paired | +0.07049 | +0.07184 |
| 2 | learned_weights | 8 | paired | +0.07063 | +0.07192 |
| 2 | stacking | 8 | paired | +0.07296 | +0.07441 |
| 2 | threshold | 8 | paired | -0.05975 | -0.05809 |
| 2 | top_k | 8 | paired | +0.07338 | +0.07547 |
| 3 | backward_elimination | 7 | paired | +0.11022 | +0.12472 |
| 3 | best_party | 7 | paired | +0.11299 | +0.15781 |
| 3 | cost_aware | 7 | paired | +0.08943 | +0.10775 |
| 3 | diversity_selection | 7 | paired | +0.08943 | +0.10775 |
| 3 | dynamic_selection | 7 | paired | +0.11919 | +0.15128 |
| 3 | equal_weights | 7 | paired | +0.07164 | +0.07368 |
| 3 | exhaustive_selection | 7 | paired | +0.11022 | +0.12472 |
| 3 | forward_selection | 7 | paired | +0.08943 | +0.10775 |
| 3 | learned_weights | 7 | paired | +0.12346 | +0.14961 |
| 3 | stacking | 7 | paired | +0.12288 | +0.14699 |
| 3 | threshold | 7 | paired | -0.01420 | -0.01395 |
| 3 | top_k | 7 | paired | +0.10711 | +0.12059 |
| 4 | – | 7 | paired | -0.01420 | -0.01395 |
| 5 | backward_elimination | 1 | paired | +0.07529 | +0.07747 |
| 5 | best_party | 1 | paired | -0.01244 | -0.01251 |
| 5 | cost_aware | 1 | paired | +0.06916 | +0.07102 |
| 5 | diversity_selection | 1 | paired | +0.07529 | +0.07747 |
| 5 | dynamic_selection | 1 | paired | +0.05030 | +0.07044 |
| 5 | equal_weights | 1 | paired | +0.07529 | +0.07747 |
| 5 | exhaustive_selection | 1 | paired | +0.07529 | +0.07747 |
| 5 | forward_selection | 1 | paired | +0.07529 | +0.07747 |
| 5 | learned_weights | 1 | paired | +0.08109 | +0.08430 |
| 5 | stacking | 1 | paired | +0.08721 | +0.09087 |
| 5 | threshold | 1 | paired | -0.00453 | -0.00445 |
| 5 | top_k | 1 | paired | +0.07529 | +0.07747 |
| 6 | – | 1 | paired | -0.16596 | -0.15080 |
| 9 | – | 8 | paired | -0.16578 | -0.15060 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09435 | +0.10409 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.11531 | -0.10512 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09173 | +0.10194 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07840 | +0.08569 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07846 | +0.08572 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02616 | -0.02550 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01360 | +0.02907 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08534 | +0.09134 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06702 | +0.09183 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08526 | +0.09118 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07642 | +0.08357 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07344 | +0.07554 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08534 | +0.09134 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0053 | 3.0911 | – | – | – |
| 2 | – | – | 1.4512 | – | backward_elimination 4.4290, best_party 0.6037, cost_aware 3.2566, diversity_selection 3.1187, dynamic_selection 4.4493, equal_weights 4.0036, exhaustive_selection 4.1685, forward_selection 4.5086, learned_weights 4.6263, stacking 4.4473, threshold 0.5606, top_k 4.0535 | 26062848 | – |
| 3 | – | – | 1.5647 | – | backward_elimination 1.7537, best_party 0.3804, cost_aware 0.7792, diversity_selection 0.8623, dynamic_selection 4.5275, equal_weights 4.1361, exhaustive_selection 1.9132, forward_selection 0.9500, learned_weights 3.7298, stacking 4.4915, threshold 2.5461, top_k 3.3175 | 25190400 | – |
| 4 | – | – | 0.0626 | 2.5879 | – | 4124672 | – |
| 5 | – | – | 1.7876 | – | backward_elimination 3.4730, best_party 0.5381, cost_aware 2.9599, diversity_selection 4.6412, dynamic_selection 3.9475, equal_weights 4.1520, exhaustive_selection 4.2224, forward_selection 3.7030, learned_weights 3.8866, stacking 3.8977, threshold 0.9534, top_k 3.8831 | 23687168 | – |
| 6 | – | – | 0.0682 | 2.8158 | – | 4026368 | – |
| 7 | – | – | 0.9887 | 3.1344 | – | – | – |
| 8 | – | – | 0.7208 | 2.5822 | – | – | – |
| 9 | – | – | 0.0663 | 1.9257 | – | 3158016 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
