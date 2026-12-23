# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61163 | 0.61188 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70294 | 0.70474 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.45443 | 0.46998 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58459 | 0.58531 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70318 | 0.70499 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58490 | 0.58561 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61216 | 0.61240 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61243 | 0.61266 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61243 | 0.61266 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61216 | 0.61240 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64805 | 0.64826 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61216 | 0.61240 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61216 | 0.61240 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61216 | 0.61240 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.42651 | 0.44496 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65169 | 0.65200 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61243 | 0.61266 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61216 | 0.61240 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61198 | 0.61221 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61163 | 0.61188 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61163 | 0.61188 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61198 | 0.61221 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66370 | 0.66424 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61198 | 0.61221 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61198 | 0.61221 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61198 | 0.61221 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47268 | 0.48321 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66904 | 0.66977 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61163 | 0.61188 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61198 | 0.61221 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61243 | 0.61266 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01010 | -0.00994 |
| 3 | – | 2 | paired | -0.03716 | -0.03653 |
| 4 | backward_elimination | 2 | paired | -0.03716 | -0.03653 |
| 4 | best_party | 2 | paired | -0.03716 | -0.03653 |
| 4 | cost_aware | 2 | paired | -0.03716 | -0.03653 |
| 4 | diversity_selection | 2 | paired | -0.03716 | -0.03653 |
| 4 | dynamic_selection | 2 | paired | +0.08088 | +0.08259 |
| 4 | equal_weights | 2 | paired | -0.16763 | -0.15217 |
| 4 | exhaustive_selection | 2 | paired | -0.03716 | -0.03653 |
| 4 | forward_selection | 2 | paired | -0.03716 | -0.03653 |
| 4 | learned_weights | 2 | paired | -0.03747 | -0.03683 |
| 4 | stacking | 2 | paired | +0.08112 | +0.08285 |
| 4 | threshold | 2 | paired | -0.03716 | -0.03653 |
| 4 | top_k | 2 | paired | -0.03716 | -0.03653 |
| 5 | backward_elimination | 8 | paired | -0.00955 | -0.00940 |
| 5 | best_party | 8 | paired | -0.00928 | -0.00914 |
| 5 | cost_aware | 8 | paired | -0.00928 | -0.00914 |
| 5 | diversity_selection | 8 | paired | -0.00955 | -0.00940 |
| 5 | dynamic_selection | 8 | paired | +0.02634 | +0.02646 |
| 5 | equal_weights | 8 | paired | -0.00955 | -0.00940 |
| 5 | exhaustive_selection | 8 | paired | -0.00955 | -0.00940 |
| 5 | forward_selection | 8 | paired | -0.00955 | -0.00940 |
| 5 | learned_weights | 8 | paired | -0.19521 | -0.17684 |
| 5 | stacking | 8 | paired | +0.02997 | +0.03020 |
| 5 | threshold | 8 | paired | -0.00928 | -0.00914 |
| 5 | top_k | 8 | paired | -0.00955 | -0.00940 |
| 6 | backward_elimination | 9 | paired | -0.00976 | -0.00960 |
| 6 | best_party | 9 | paired | -0.01010 | -0.00994 |
| 6 | cost_aware | 9 | paired | -0.01010 | -0.00994 |
| 6 | diversity_selection | 9 | paired | -0.00976 | -0.00960 |
| 6 | dynamic_selection | 9 | paired | +0.04196 | +0.04242 |
| 6 | equal_weights | 9 | paired | -0.00976 | -0.00960 |
| 6 | exhaustive_selection | 9 | paired | -0.00976 | -0.00960 |
| 6 | forward_selection | 9 | paired | -0.00976 | -0.00960 |
| 6 | learned_weights | 9 | paired | -0.14905 | -0.13861 |
| 6 | stacking | 9 | paired | +0.04731 | +0.04795 |
| 6 | threshold | 9 | paired | -0.01010 | -0.00994 |
| 6 | top_k | 9 | paired | -0.00976 | -0.00960 |
| 7 | – | 8 | paired | -0.00928 | -0.00914 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01882 | -0.01851 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01885 | -0.01854 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01882 | -0.01851 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01885 | -0.01854 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12724 | -0.11743 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01885 | -0.01854 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.04973 | +0.05049 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01882 | -0.01851 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01882 | -0.01851 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01885 | -0.01854 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06231 | -0.05706 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01882 | -0.01851 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.05280 | +0.05367 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0556 | 2.8753 | – | 4083712 | – |
| 2 | – | – | 1.1554 | 3.1750 | – | – | – |
| 3 | – | – | 0.0371 | 1.0514 | – | 4993024 | – |
| 4 | – | – | 0.8716 | – | backward_elimination 0.9427, best_party 0.7643, cost_aware 0.6916, diversity_selection 0.9213, dynamic_selection 3.8399, equal_weights 3.4950, exhaustive_selection 0.9826, forward_selection 0.9990, learned_weights 3.7812, stacking 3.2184, threshold 1.0365, top_k 0.7674 | 23756800 | – |
| 5 | – | – | 0.9210 | – | backward_elimination 2.6981, best_party 2.6160, cost_aware 2.2852, diversity_selection 3.2507, dynamic_selection 3.3039, equal_weights 3.0693, exhaustive_selection 3.3145, forward_selection 2.7213, learned_weights 3.6613, stacking 3.0144, threshold 2.4137, top_k 2.8509 | 23805952 | – |
| 6 | – | – | 0.8271 | – | backward_elimination 3.7697, best_party 2.5101, cost_aware 2.2149, diversity_selection 3.3805, dynamic_selection 3.8772, equal_weights 3.1445, exhaustive_selection 3.3746, forward_selection 3.4092, learned_weights 2.7687, stacking 3.8715, threshold 2.2968, top_k 2.8326 | 27045888 | – |
| 7 | – | – | 0.0792 | 2.5373 | – | 4067328 | – |
| 8 | – | – | 1.0340 | 2.7783 | – | – | – |
| 9 | – | – | 0.8379 | 3.0463 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
