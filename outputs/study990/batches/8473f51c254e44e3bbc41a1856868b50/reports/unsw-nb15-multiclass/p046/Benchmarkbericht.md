# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21119 | 0.47175 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21069 | 0.45329 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21069 | 0.45329 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21119 | 0.47175 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22506 | 0.52133 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21119 | 0.47175 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21069 | 0.45329 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21069 | 0.45329 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21035 | 0.45541 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23289 | 0.64653 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21069 | 0.45329 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21069 | 0.45329 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21373 | 0.44843 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21373 | 0.44843 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21373 | 0.44843 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.20824 | 0.46798 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21547 | 0.51448 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.20824 | 0.46798 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21373 | 0.44843 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21373 | 0.44843 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21269 | 0.44891 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.24529 | 0.64769 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21373 | 0.44843 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21373 | 0.44843 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15878 | 0.30523 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22454 | 0.45538 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22189 | 0.46382 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22189 | 0.46382 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22454 | 0.45538 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23129 | 0.50607 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.20101 | 0.42073 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22454 | 0.45538 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22454 | 0.45538 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21090 | 0.43068 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.25613 | 0.64228 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22189 | 0.46382 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22189 | 0.46382 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.17676 | 0.34303 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.19409 | 0.43033 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.00071 | -0.05348 |
| 2 | best_party | 7 | paired | -0.00121 | -0.07194 |
| 2 | cost_aware | 7 | paired | -0.00121 | -0.07194 |
| 2 | diversity_selection | 7 | paired | -0.00071 | -0.05348 |
| 2 | dynamic_selection | 7 | paired | +0.01316 | -0.00391 |
| 2 | equal_weights | 7 | paired | -0.00071 | -0.05348 |
| 2 | exhaustive_selection | 7 | paired | -0.00121 | -0.07194 |
| 2 | forward_selection | 7 | paired | -0.00121 | -0.07194 |
| 2 | learned_weights | 7 | paired | -0.00154 | -0.06982 |
| 2 | stacking | 7 | paired | +0.02099 | +0.12130 |
| 2 | threshold | 7 | paired | -0.00121 | -0.07194 |
| 2 | top_k | 7 | paired | -0.00121 | -0.07194 |
| 3 | backward_elimination | 1 | paired | +0.00037 | -0.07730 |
| 3 | best_party | 1 | paired | +0.00037 | -0.07730 |
| 3 | cost_aware | 1 | paired | +0.00037 | -0.07730 |
| 3 | diversity_selection | 1 | paired | -0.00512 | -0.05775 |
| 3 | dynamic_selection | 1 | paired | +0.00211 | -0.01125 |
| 3 | equal_weights | 1 | paired | -0.00512 | -0.05775 |
| 3 | exhaustive_selection | 1 | paired | +0.00037 | -0.07730 |
| 3 | forward_selection | 1 | paired | +0.00037 | -0.07730 |
| 3 | learned_weights | 1 | paired | -0.00066 | -0.07682 |
| 3 | stacking | 1 | paired | +0.03194 | +0.12196 |
| 3 | threshold | 1 | paired | +0.00037 | -0.07730 |
| 3 | top_k | 1 | paired | +0.00037 | -0.07730 |
| 4 | – | 9 | paired | -0.05251 | -0.22368 |
| 5 | backward_elimination | 9 | paired | +0.01326 | -0.07353 |
| 5 | best_party | 9 | paired | +0.01060 | -0.06510 |
| 5 | cost_aware | 9 | paired | +0.01060 | -0.06510 |
| 5 | diversity_selection | 9 | paired | +0.01326 | -0.07353 |
| 5 | dynamic_selection | 9 | paired | +0.02001 | -0.02284 |
| 5 | equal_weights | 9 | paired | -0.01027 | -0.10818 |
| 5 | exhaustive_selection | 9 | paired | +0.01326 | -0.07353 |
| 5 | forward_selection | 9 | paired | +0.01326 | -0.07353 |
| 5 | learned_weights | 9 | paired | -0.00039 | -0.09823 |
| 5 | stacking | 9 | paired | +0.04484 | +0.11337 |
| 5 | threshold | 9 | paired | +0.01060 | -0.06510 |
| 5 | top_k | 9 | paired | +0.01060 | -0.06510 |
| 6 | – | 1 | paired | -0.03660 | -0.18270 |
| 8 | – | 7 | paired | -0.01781 | -0.09491 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00325 | -0.07145 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01176 | -0.01267 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00325 | -0.07145 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00414 | -0.07426 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00248 | -0.06159 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00430 | -0.06811 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00414 | -0.07426 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03259 | +0.11887 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00325 | -0.07145 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00087 | -0.08162 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00325 | -0.07145 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03564 | -0.16710 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00537 | -0.07314 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1742 | 8.7843 | – | – | – |
| 2 | – | – | 1.9338 | – | backward_elimination 8.3675, best_party 1.7898, cost_aware 1.7242, diversity_selection 10.1603, dynamic_selection 9.7083, equal_weights 10.9102, exhaustive_selection 2.2036, forward_selection 1.5493, learned_weights 8.0604, stacking 9.4002, threshold 1.6325, top_k 1.8218 | 25223168 | – |
| 3 | – | – | 1.7088 | – | backward_elimination 1.7954, best_party 1.7915, cost_aware 1.5261, diversity_selection 9.9832, dynamic_selection 10.0937, equal_weights 9.8076, exhaustive_selection 1.2756, forward_selection 1.5786, learned_weights 8.7913, stacking 9.3009, threshold 1.6284, top_k 1.6186 | 23949312 | – |
| 4 | – | – | 0.1345 | 5.4617 | – | 3907584 | – |
| 5 | – | – | 2.0804 | – | backward_elimination 2.5796, best_party 1.4639, cost_aware 1.5498, diversity_selection 2.5785, dynamic_selection 9.6533, equal_weights 8.9572, exhaustive_selection 2.8387, forward_selection 2.6083, learned_weights 9.3839, stacking 10.5797, threshold 1.6797, top_k 1.8748 | 25489408 | – |
| 6 | – | – | 0.1559 | 1.4938 | – | 6168576 | – |
| 7 | – | – | 1.0870 | 8.7369 | – | – | – |
| 8 | – | – | 0.1457 | 6.0467 | – | 2830336 | – |
| 9 | – | – | 0.9389 | 9.3714 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
