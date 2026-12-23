# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61160 | 0.61185 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64078 | 0.64080 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72159 | 0.73337 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.64078 | 0.64080 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.71222 | 0.72689 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72267 | 0.73846 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78942 | 0.82218 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57779 | 0.57808 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78942 | 0.82218 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78942 | 0.82218 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70134 | 0.78952 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70580 | 0.70863 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78942 | 0.82218 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78942 | 0.82218 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.74321 | 0.74936 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.74381 | 0.75001 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.61361 | 0.61382 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.70580 | 0.70863 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72133 | 0.73753 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62104 | 0.62113 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72908 | 0.73798 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72908 | 0.73798 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72908 | 0.73798 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73422 | 0.74355 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.62104 | 0.62113 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72908 | 0.73798 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72908 | 0.73798 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72972 | 0.73844 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.73306 | 0.74340 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72908 | 0.73798 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.72908 | 0.73798 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57779 | 0.57808 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.01013 | -0.00997 |
| 3 | backward_elimination | 1 | paired | +0.01871 | +0.01866 |
| 3 | best_party | 1 | paired | +0.09927 | +0.11539 |
| 3 | cost_aware | 1 | paired | +0.09927 | +0.11539 |
| 3 | diversity_selection | 1 | paired | +0.09927 | +0.11539 |
| 3 | dynamic_selection | 1 | paired | +0.09953 | +0.11123 |
| 3 | equal_weights | 1 | paired | +0.01871 | +0.01866 |
| 3 | exhaustive_selection | 1 | paired | +0.09927 | +0.11539 |
| 3 | forward_selection | 1 | paired | +0.09927 | +0.11539 |
| 3 | learned_weights | 1 | paired | +0.09016 | +0.10474 |
| 3 | stacking | 1 | paired | +0.10060 | +0.11632 |
| 3 | threshold | 1 | paired | +0.09927 | +0.11539 |
| 3 | top_k | 1 | paired | +0.09927 | +0.11539 |
| 4 | backward_elimination | 8 | paired | +0.16770 | +0.20038 |
| 4 | best_party | 8 | paired | -0.04392 | -0.04372 |
| 4 | cost_aware | 8 | paired | +0.16770 | +0.20038 |
| 4 | diversity_selection | 8 | paired | +0.16770 | +0.20038 |
| 4 | dynamic_selection | 8 | paired | +0.07962 | +0.16772 |
| 4 | equal_weights | 8 | paired | +0.08409 | +0.08683 |
| 4 | exhaustive_selection | 8 | paired | +0.16770 | +0.20038 |
| 4 | forward_selection | 8 | paired | +0.16770 | +0.20038 |
| 4 | learned_weights | 8 | paired | +0.12149 | +0.12756 |
| 4 | stacking | 8 | paired | +0.12210 | +0.12821 |
| 4 | threshold | 8 | paired | -0.00810 | -0.00798 |
| 4 | top_k | 8 | paired | +0.08409 | +0.08683 |
| 5 | – | 1 | paired | +0.09927 | +0.11539 |
| 6 | backward_elimination | 9 | paired | -0.00069 | -0.00069 |
| 6 | best_party | 9 | paired | +0.10735 | +0.11617 |
| 6 | cost_aware | 9 | paired | +0.10735 | +0.11617 |
| 6 | diversity_selection | 9 | paired | +0.10735 | +0.11617 |
| 6 | dynamic_selection | 9 | paired | +0.11249 | +0.12173 |
| 6 | equal_weights | 9 | paired | -0.00069 | -0.00069 |
| 6 | exhaustive_selection | 9 | paired | +0.10735 | +0.11617 |
| 6 | forward_selection | 9 | paired | +0.10735 | +0.11617 |
| 6 | learned_weights | 9 | paired | +0.10799 | +0.11662 |
| 6 | stacking | 9 | paired | +0.11132 | +0.12158 |
| 6 | threshold | 9 | paired | +0.10735 | +0.11617 |
| 6 | top_k | 9 | paired | +0.10735 | +0.11617 |
| 7 | – | 8 | paired | -0.04392 | -0.04372 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.12478 | +0.14398 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.06617 | +0.07452 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03404 | +0.03493 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.01507 | +0.02057 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.12478 | +0.14398 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.11134 | +0.12203 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.09690 | +0.10613 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.05423 | +0.06261 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.12478 | +0.14398 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.10655 | +0.11631 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.09722 | +0.13356 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.12478 | +0.14398 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.06191 | +0.07278 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1785 | 2.7256 | – | – | – |
| 2 | – | – | 0.0431 | 2.1879 | – | 3579904 | – |
| 3 | – | – | 1.0256 | – | backward_elimination 3.5658, best_party 0.8148, cost_aware 0.6308, diversity_selection 0.6588, dynamic_selection 3.0632, equal_weights 3.3640, exhaustive_selection 0.5432, forward_selection 0.6021, learned_weights 3.1920, stacking 3.4169, threshold 0.5591, top_k 0.6576 | 24178688 | – |
| 4 | – | – | 1.3148 | – | backward_elimination 1.2126, best_party 0.5564, cost_aware 1.0246, diversity_selection 1.0806, dynamic_selection 3.6135, equal_weights 3.4131, exhaustive_selection 1.0442, forward_selection 1.0133, learned_weights 3.3405, stacking 4.3067, threshold 2.6896, top_k 3.0893 | 23986176 | – |
| 5 | – | – | 0.1062 | 1.0623 | – | 3502080 | – |
| 6 | – | – | 1.0940 | – | backward_elimination 3.2893, best_party 0.5357, cost_aware 0.6128, diversity_selection 0.4780, dynamic_selection 3.6185, equal_weights 3.0766, exhaustive_selection 0.8004, forward_selection 0.6619, learned_weights 3.9306, stacking 3.7723, threshold 0.5426, top_k 0.6683 | 25792512 | – |
| 7 | – | – | 0.0743 | 0.7721 | – | 4292608 | – |
| 8 | – | – | 0.9698 | 3.2233 | – | – | – |
| 9 | – | – | 1.0032 | 3.2872 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
