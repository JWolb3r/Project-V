# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.29224 | 0.30573 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37109 | 0.44016 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.08853 | 0.12349 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32411 | 0.39050 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23468 | 0.54326 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32810 | 0.39732 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31655 | 0.35948 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.29224 | 0.30573 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31655 | 0.35948 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31655 | 0.35948 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34187 | 0.42426 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.11401 | 0.13439 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31655 | 0.35948 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31655 | 0.35948 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.27691 | 0.28514 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23448 | 0.54254 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.29224 | 0.30573 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31655 | 0.35948 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33893 | 0.39421 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32149 | 0.39964 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33893 | 0.39421 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33893 | 0.39421 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36787 | 0.44769 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.13859 | 0.14934 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33893 | 0.39421 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33893 | 0.39421 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23386 | 0.24060 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24967 | 0.53905 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32149 | 0.39964 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.33893 | 0.39421 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32149 | 0.39964 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | +0.08809 | +0.09779 |
| 4 | backward_elimination | 3 | paired | +0.11546 | +0.17921 |
| 4 | best_party | 3 | paired | +0.11546 | +0.17921 |
| 4 | cost_aware | 3 | paired | +0.11546 | +0.17921 |
| 4 | diversity_selection | 3 | paired | +0.11546 | +0.17921 |
| 4 | dynamic_selection | 3 | paired | +0.15844 | +0.22205 |
| 4 | equal_weights | 3 | paired | -0.12412 | -0.09462 |
| 4 | exhaustive_selection | 3 | paired | +0.11546 | +0.17921 |
| 4 | forward_selection | 3 | paired | +0.11546 | +0.17921 |
| 4 | learned_weights | 3 | paired | +0.11147 | +0.17240 |
| 4 | stacking | 3 | paired | +0.02203 | +0.32516 |
| 4 | threshold | 3 | paired | +0.11546 | +0.17921 |
| 4 | top_k | 3 | paired | +0.11546 | +0.17921 |
| 5 | – | 3 | paired | +0.11546 | +0.17921 |
| 6 | backward_elimination | 9 | paired | +0.11239 | +0.15153 |
| 6 | best_party | 9 | paired | +0.08809 | +0.09779 |
| 6 | cost_aware | 9 | paired | +0.11239 | +0.15153 |
| 6 | diversity_selection | 9 | paired | +0.11239 | +0.15153 |
| 6 | dynamic_selection | 9 | paired | +0.13771 | +0.21632 |
| 6 | equal_weights | 9 | paired | -0.09015 | -0.07355 |
| 6 | exhaustive_selection | 9 | paired | +0.11239 | +0.15153 |
| 6 | forward_selection | 9 | paired | +0.11239 | +0.15153 |
| 6 | learned_weights | 9 | paired | +0.07275 | +0.07720 |
| 6 | stacking | 9 | paired | +0.03032 | +0.33460 |
| 6 | threshold | 9 | paired | +0.08809 | +0.09779 |
| 6 | top_k | 9 | paired | +0.11239 | +0.15153 |
| 7 | backward_elimination | 1 | paired | +0.09474 | +0.15130 |
| 7 | best_party | 1 | paired | +0.07729 | +0.15673 |
| 7 | cost_aware | 1 | paired | +0.09474 | +0.15130 |
| 7 | diversity_selection | 1 | paired | +0.09474 | +0.15130 |
| 7 | dynamic_selection | 1 | paired | +0.12367 | +0.20479 |
| 7 | equal_weights | 1 | paired | -0.10560 | -0.09356 |
| 7 | exhaustive_selection | 1 | paired | +0.09474 | +0.15130 |
| 7 | forward_selection | 1 | paired | +0.09474 | +0.15130 |
| 7 | learned_weights | 1 | paired | -0.01034 | -0.00230 |
| 7 | stacking | 1 | paired | +0.00547 | +0.29614 |
| 7 | threshold | 1 | paired | +0.07729 | +0.15673 |
| 7 | top_k | 1 | paired | +0.09474 | +0.15130 |
| 8 | – | 1 | paired | +0.07729 | +0.15673 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.10753 | +0.16068 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01928 | +0.31863 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.09361 | +0.14458 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10662 | -0.08724 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.10753 | +0.16068 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.10753 | +0.16068 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.10753 | +0.16068 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.13994 | +0.21438 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.10753 | +0.16068 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.10753 | +0.16068 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.09361 | +0.14458 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.09361 | +0.14458 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05796 | +0.08243 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.0182 | 1.0915 | – | – | – |
| 2 | – | – | 0.0324 | 0.4266 | – | 27979776 | – |
| 3 | – | – | 4.6112 | 0.9613 | – | – | – |
| 4 | – | – | 1.9946 | – | backward_elimination 0.5156, best_party 0.3923, cost_aware 0.4317, diversity_selection 0.3649, dynamic_selection 2.0638, equal_weights 2.0728, exhaustive_selection 0.4252, forward_selection 0.4173, learned_weights 2.1790, stacking 2.2934, threshold 0.4349, top_k 0.6065 | 93085696 | – |
| 5 | – | – | 0.0379 | 0.4608 | – | 26857472 | – |
| 6 | – | – | 2.0646 | – | backward_elimination 0.8728, best_party 0.4594, cost_aware 0.9352, diversity_selection 0.8755, dynamic_selection 2.3664, equal_weights 2.3703, exhaustive_selection 0.9572, forward_selection 0.8962, learned_weights 2.2746, stacking 2.3361, threshold 0.6700, top_k 0.9962 | 90267648 | – |
| 7 | – | – | 1.8903 | – | backward_elimination 0.9166, best_party 0.5284, cost_aware 0.9165, diversity_selection 0.9051, dynamic_selection 2.1816, equal_weights 2.2334, exhaustive_selection 0.8230, forward_selection 0.9011, learned_weights 2.2727, stacking 2.2502, threshold 0.4129, top_k 0.7902 | 99799040 | – |
| 8 | – | – | 0.0390 | 0.5059 | – | 24190976 | – |
| 9 | – | – | 4.2146 | 0.8962 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
