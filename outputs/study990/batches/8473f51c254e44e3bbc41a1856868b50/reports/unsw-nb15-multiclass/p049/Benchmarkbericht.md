# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18744 | 0.48122 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20676 | 0.51193 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18923 | 0.50765 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18923 | 0.50765 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20676 | 0.51193 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19426 | 0.51358 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18603 | 0.44536 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20676 | 0.51193 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20676 | 0.51193 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18923 | 0.50765 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25020 | 0.62944 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18923 | 0.50765 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19877 | 0.51241 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20344 | 0.51565 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19982 | 0.51682 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19982 | 0.51682 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20344 | 0.51565 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19771 | 0.51852 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.16473 | 0.36643 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20344 | 0.51565 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20344 | 0.51565 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19981 | 0.51680 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24126 | 0.63683 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19982 | 0.51682 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19852 | 0.51055 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 6 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18923 | 0.50765 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19953 | 0.49977 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18744 | 0.48122 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18744 | 0.48122 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19188 | 0.49389 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18669 | 0.52086 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.17359 | 0.47206 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19953 | 0.49977 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19188 | 0.49389 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.17950 | 0.47183 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25034 | 0.62759 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.17970 | 0.51126 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18744 | 0.48122 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19982 | 0.51682 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02592 | -0.04451 |
| 3 | backward_elimination | 9 | paired | -0.00452 | -0.01698 |
| 3 | best_party | 9 | paired | -0.02206 | -0.02126 |
| 3 | cost_aware | 9 | paired | -0.02206 | -0.02126 |
| 3 | diversity_selection | 9 | paired | -0.00452 | -0.01698 |
| 3 | dynamic_selection | 9 | paired | -0.01703 | -0.01534 |
| 3 | equal_weights | 9 | paired | -0.02526 | -0.08356 |
| 3 | exhaustive_selection | 9 | paired | -0.00452 | -0.01698 |
| 3 | forward_selection | 9 | paired | -0.00452 | -0.01698 |
| 3 | learned_weights | 9 | paired | -0.02206 | -0.02126 |
| 3 | stacking | 9 | paired | +0.03892 | +0.10053 |
| 3 | threshold | 9 | paired | -0.02206 | -0.02126 |
| 3 | top_k | 9 | paired | -0.01251 | -0.01650 |
| 4 | backward_elimination | 5 | paired | -0.00845 | -0.00959 |
| 4 | best_party | 5 | paired | -0.01208 | -0.00841 |
| 4 | cost_aware | 5 | paired | -0.01208 | -0.00841 |
| 4 | diversity_selection | 5 | paired | -0.00845 | -0.00959 |
| 4 | dynamic_selection | 5 | paired | -0.01419 | -0.00671 |
| 4 | equal_weights | 5 | paired | -0.04717 | -0.15880 |
| 4 | exhaustive_selection | 5 | paired | -0.00845 | -0.00959 |
| 4 | forward_selection | 5 | paired | -0.00845 | -0.00959 |
| 4 | learned_weights | 5 | paired | -0.01208 | -0.00843 |
| 4 | stacking | 5 | paired | +0.02936 | +0.11160 |
| 4 | threshold | 5 | paired | -0.01208 | -0.00841 |
| 4 | top_k | 5 | paired | -0.01338 | -0.01469 |
| 6 | – | 9 | paired | -0.02206 | -0.02126 |
| 7 | backward_elimination | 1 | paired | -0.01383 | -0.02596 |
| 7 | best_party | 1 | paired | -0.02592 | -0.04451 |
| 7 | cost_aware | 1 | paired | -0.02592 | -0.04451 |
| 7 | diversity_selection | 1 | paired | -0.02148 | -0.03184 |
| 7 | dynamic_selection | 1 | paired | -0.02666 | -0.00487 |
| 7 | equal_weights | 1 | paired | -0.03977 | -0.05367 |
| 7 | exhaustive_selection | 1 | paired | -0.01383 | -0.02596 |
| 7 | forward_selection | 1 | paired | -0.02148 | -0.03184 |
| 7 | learned_weights | 1 | paired | -0.03386 | -0.05390 |
| 7 | stacking | 1 | paired | +0.03698 | +0.10186 |
| 7 | threshold | 1 | paired | -0.03366 | -0.01447 |
| 7 | top_k | 1 | paired | -0.02592 | -0.04451 |
| 8 | – | 5 | paired | -0.01208 | -0.00841 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01149 | -0.01947 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01727 | -0.02523 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02002 | -0.02473 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00893 | -0.01751 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03740 | -0.09867 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03508 | +0.10466 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01929 | -0.00897 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02002 | -0.02473 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00893 | -0.01751 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02260 | -0.01472 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02267 | -0.02787 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02002 | -0.02473 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01149 | -0.01947 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0299 | 9.5934 | – | – | – |
| 2 | – | – | 0.3229 | 4.9075 | – | 3268608 | – |
| 3 | – | – | 2.0226 | – | backward_elimination 7.4081, best_party 3.4632, cost_aware 4.4836, diversity_selection 7.4035, dynamic_selection 10.5129, equal_weights 10.2728, exhaustive_selection 7.0080, forward_selection 7.3784, learned_weights 11.2898, stacking 9.8441, threshold 3.6995, top_k 6.3675 | 25145344 | – |
| 4 | – | – | 1.2192 | – | backward_elimination 7.2216, best_party 4.2292, cost_aware 4.1418, diversity_selection 7.4930, dynamic_selection 10.5600, equal_weights 12.0680, exhaustive_selection 6.3055, forward_selection 7.8995, learned_weights 12.6234, stacking 13.0969, threshold 4.6475, top_k 8.1117 | 23695360 | – |
| 5 | – | – | 0.9188 | 8.8814 | – | – | – |
| 6 | – | – | 0.1317 | 5.0848 | – | 3371008 | – |
| 7 | – | – | 1.5040 | – | backward_elimination 7.9586, best_party 3.8525, cost_aware 4.1032, diversity_selection 7.9857, dynamic_selection 12.5745, equal_weights 10.6246, exhaustive_selection 6.9584, forward_selection 6.6745, learned_weights 10.4168, stacking 10.3819, threshold 7.3896, top_k 3.5478 | 23871488 | – |
| 8 | – | – | 0.0975 | 4.2777 | – | 5144576 | – |
| 9 | – | – | 0.8343 | 8.6965 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
