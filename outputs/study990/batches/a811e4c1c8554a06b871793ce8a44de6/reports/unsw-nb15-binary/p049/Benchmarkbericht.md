# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69559 | 0.69672 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25168 | 0.32523 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61327 | 0.61347 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69607 | 0.69721 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24953 | 0.32392 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69668 | 0.69784 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24953 | 0.32392 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62513 | 0.62518 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69692 | 0.69809 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62514 | 0.62519 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61339 | 0.61360 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70180 | 0.70316 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25187 | 0.32535 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56900 | 0.57082 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70203 | 0.70339 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56907 | 0.57089 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | +0.00342 | +0.00339 |
| 3 | backward_elimination | 1 | paired | -0.00867 | -0.00854 |
| 3 | best_party | 1 | paired | -0.00867 | -0.00854 |
| 3 | cost_aware | 1 | paired | -0.00867 | -0.00854 |
| 3 | diversity_selection | 1 | paired | -0.00867 | -0.00854 |
| 3 | dynamic_selection | 1 | paired | +0.07353 | +0.07458 |
| 3 | equal_weights | 1 | paired | -0.37038 | -0.29691 |
| 3 | exhaustive_selection | 1 | paired | -0.00867 | -0.00854 |
| 3 | forward_selection | 1 | paired | -0.00867 | -0.00854 |
| 3 | learned_weights | 1 | paired | -0.00879 | -0.00867 |
| 3 | stacking | 1 | paired | +0.07401 | +0.07507 |
| 3 | threshold | 1 | paired | -0.00867 | -0.00854 |
| 3 | top_k | 1 | paired | -0.00867 | -0.00854 |
| 4 | backward_elimination | 8 | paired | -0.37219 | -0.29788 |
| 4 | best_party | 8 | paired | +0.00342 | +0.00339 |
| 4 | cost_aware | 8 | paired | +0.00342 | +0.00339 |
| 4 | diversity_selection | 8 | paired | +0.00342 | +0.00339 |
| 4 | dynamic_selection | 8 | paired | +0.07496 | +0.07604 |
| 4 | equal_weights | 8 | paired | -0.37219 | -0.29788 |
| 4 | exhaustive_selection | 8 | paired | +0.00342 | +0.00339 |
| 4 | forward_selection | 8 | paired | +0.00342 | +0.00339 |
| 4 | learned_weights | 8 | paired | +0.00342 | +0.00338 |
| 4 | stacking | 8 | paired | +0.07520 | +0.07629 |
| 4 | threshold | 8 | paired | +0.00342 | +0.00339 |
| 4 | top_k | 8 | paired | +0.00342 | +0.00339 |
| 5 | – | 9 | paired | -0.05266 | -0.05093 |
| 6 | – | 1 | paired | -0.00867 | -0.00854 |
| 7 | backward_elimination | 9 | paired | -0.05266 | -0.05093 |
| 7 | best_party | 9 | paired | -0.05266 | -0.05093 |
| 7 | cost_aware | 9 | paired | -0.05266 | -0.05093 |
| 7 | diversity_selection | 9 | paired | -0.05266 | -0.05093 |
| 7 | dynamic_selection | 9 | paired | +0.08007 | +0.08134 |
| 7 | equal_weights | 9 | paired | -0.36986 | -0.29646 |
| 7 | exhaustive_selection | 9 | paired | -0.05266 | -0.05093 |
| 7 | forward_selection | 9 | paired | -0.05266 | -0.05093 |
| 7 | learned_weights | 9 | paired | -0.05274 | -0.05100 |
| 7 | stacking | 9 | paired | +0.08030 | +0.08157 |
| 7 | threshold | 9 | paired | -0.05266 | -0.05093 |
| 7 | top_k | 9 | paired | -0.05266 | -0.05093 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.14451 | -0.11912 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07619 | +0.07732 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01937 | -0.01876 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.07650 | +0.07764 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.37081 | -0.29708 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01930 | -0.01870 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9580 | 3.2515 | – | – | – |
| 2 | – | – | 0.0398 | 2.0499 | – | 4333568 | – |
| 3 | – | – | 0.9202 | – | backward_elimination 1.7940, best_party 1.6072, cost_aware 1.7192, diversity_selection 2.1826, dynamic_selection 4.8285, equal_weights 4.7992, exhaustive_selection 1.7843, forward_selection 1.4280, learned_weights 5.5090, stacking 5.1095, threshold 1.8594, top_k 1.9462 | 24264704 | – |
| 4 | – | – | 1.0295 | – | backward_elimination 4.6169, best_party 1.8398, cost_aware 1.5731, diversity_selection 1.7887, dynamic_selection 5.3792, equal_weights 5.8177, exhaustive_selection 1.4320, forward_selection 1.9630, learned_weights 4.8974, stacking 4.8249, threshold 2.5348, top_k 1.8690 | 23724032 | – |
| 5 | – | – | 0.0644 | 1.6279 | – | 3489792 | – |
| 6 | – | – | 0.0400 | 2.6670 | – | 3661824 | – |
| 7 | – | – | 0.9475 | – | backward_elimination 1.6733, best_party 1.9738, cost_aware 1.7839, diversity_selection 1.8096, dynamic_selection 5.4932, equal_weights 6.0569, exhaustive_selection 1.6792, forward_selection 1.8379, learned_weights 4.7133, stacking 4.7086, threshold 1.8925, top_k 1.7741 | 26214400 | – |
| 8 | – | – | 1.2943 | 3.0985 | – | – | – |
| 9 | – | – | 0.9832 | 2.8728 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
