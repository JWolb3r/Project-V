# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34084 | 0.38935 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.10586 | 0.10812 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40970 | 0.51378 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41111 | 0.51669 |
| 3 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16936 | 0.16963 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51836 | 0.79817 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51836 | 0.79817 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51836 | 0.79817 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51836 | 0.79817 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50079 | 0.71223 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15297 | 0.15297 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51836 | 0.79817 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51836 | 0.79817 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49960 | 0.71294 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49750 | 0.70847 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51836 | 0.79817 |
| 6 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15046 | 0.15046 |
| 7 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22242 | 0.22763 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52148 | 0.86542 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15041 | 0.15043 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50190 | 0.89035 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 8 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50116 | 0.89139 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.27382 | +0.37914 |
| 2 | best_party | 1 | paired | +0.27382 | +0.37914 |
| 2 | cost_aware | 1 | paired | +0.27382 | +0.37914 |
| 2 | diversity_selection | 1 | paired | +0.27382 | +0.37914 |
| 2 | dynamic_selection | 1 | paired | +0.20355 | +0.25179 |
| 2 | equal_weights | 1 | paired | -0.03143 | -0.02943 |
| 2 | exhaustive_selection | 1 | paired | +0.27382 | +0.37914 |
| 2 | forward_selection | 1 | paired | +0.27382 | +0.37914 |
| 2 | learned_weights | 1 | paired | +0.27241 | +0.37623 |
| 2 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 2 | threshold | 1 | paired | +0.27382 | +0.37914 |
| 2 | top_k | 1 | paired | +0.27382 | +0.37914 |
| 3 | – | 1 | paired | +0.03207 | +0.03208 |
| 5 | backward_elimination | 9 | paired | +0.37529 | +0.65499 |
| 5 | best_party | 9 | paired | +0.37529 | +0.65499 |
| 5 | cost_aware | 9 | paired | +0.37529 | +0.65499 |
| 5 | diversity_selection | 9 | paired | +0.37529 | +0.65499 |
| 5 | dynamic_selection | 9 | paired | +0.35773 | +0.56905 |
| 5 | equal_weights | 9 | paired | +0.00990 | +0.00979 |
| 5 | exhaustive_selection | 9 | paired | +0.37529 | +0.65499 |
| 5 | forward_selection | 9 | paired | +0.37529 | +0.65499 |
| 5 | learned_weights | 9 | paired | +0.35654 | +0.56976 |
| 5 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 5 | threshold | 9 | paired | +0.35443 | +0.56529 |
| 5 | top_k | 9 | paired | +0.37529 | +0.65499 |
| 6 | – | 9 | paired | +0.00739 | +0.00728 |
| 7 | – | 4 | paired | +0.08749 | +0.09232 |
| 8 | backward_elimination | 4 | paired | +0.36623 | +0.75608 |
| 8 | best_party | 4 | paired | +0.36623 | +0.75608 |
| 8 | cost_aware | 4 | paired | +0.36623 | +0.75608 |
| 8 | diversity_selection | 4 | paired | +0.36623 | +0.75608 |
| 8 | dynamic_selection | 4 | paired | +0.38656 | +0.73011 |
| 8 | equal_weights | 4 | paired | +0.01549 | +0.01512 |
| 8 | exhaustive_selection | 4 | paired | +0.36623 | +0.75608 |
| 8 | forward_selection | 4 | paired | +0.36623 | +0.75608 |
| 8 | learned_weights | 4 | paired | +0.36698 | +0.75504 |
| 8 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 8 | threshold | 4 | paired | +0.36623 | +0.75608 |
| 8 | top_k | 4 | paired | +0.36623 | +0.75608 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33149 | +0.56683 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33845 | +0.59674 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.04232 | +0.04389 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33845 | +0.59674 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33197 | +0.56701 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33845 | +0.59674 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33845 | +0.59674 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33845 | +0.59674 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33845 | +0.59674 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.31594 | +0.51698 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.33845 | +0.59674 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00201 | -0.00151 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.3450 | 2.1922 | – | – | – |
| 2 | – | – | 3.5698 | – | backward_elimination 0.2218, best_party 0.1922, cost_aware 0.2226, diversity_selection 0.1935, dynamic_selection 1.3970, equal_weights 1.2772, exhaustive_selection 0.2456, forward_selection 0.2053, learned_weights 1.2242, stacking 1.1993, threshold 0.1713, top_k 0.2245 | 15159296 | – |
| 3 | – | – | 0.0948 | 0.7700 | – | 5783552 | – |
| 4 | – | – | 10.5448 | 2.5269 | – | – | – |
| 5 | – | – | 2.8166 | – | backward_elimination 0.2031, best_party 0.2555, cost_aware 0.2720, diversity_selection 0.2071, dynamic_selection 1.5067, equal_weights 1.4446, exhaustive_selection 0.2568, forward_selection 0.2643, learned_weights 1.4512, stacking 1.4784, threshold 0.4955, top_k 0.1884 | 32833536 | – |
| 6 | – | – | 0.1788 | 0.8247 | – | 6619136 | – |
| 7 | – | – | 0.1880 | 1.0363 | – | 9273344 | – |
| 8 | – | – | 4.3466 | – | backward_elimination 0.1825, best_party 0.1464, cost_aware 0.1528, diversity_selection 0.1517, dynamic_selection 1.1060, equal_weights 0.9656, exhaustive_selection 0.1604, forward_selection 0.1554, learned_weights 0.9811, stacking 1.0117, threshold 0.1563, top_k 0.1524 | 26046464 | – |
| 9 | – | – | 5.1364 | 1.5309 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
