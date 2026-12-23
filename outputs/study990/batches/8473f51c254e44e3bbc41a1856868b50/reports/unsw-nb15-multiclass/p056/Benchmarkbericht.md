# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.16598 | 0.31058 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23677 | 0.49573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22236 | 0.46298 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24340 | 0.46994 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23677 | 0.49573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23591 | 0.53766 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21215 | 0.41987 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23677 | 0.49573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23677 | 0.49573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23739 | 0.46229 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31492 | 0.69501 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22236 | 0.46298 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23677 | 0.49573 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20106 | 0.40778 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21186 | 0.49867 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21186 | 0.49867 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19491 | 0.41756 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23434 | 0.52710 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.18666 | 0.39567 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20106 | 0.40778 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21186 | 0.49867 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22504 | 0.50530 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31326 | 0.67642 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21186 | 0.49867 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21186 | 0.49867 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.15094 | 0.27547 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20578 | 0.43778 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20482 | 0.46054 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20482 | 0.46054 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20578 | 0.43778 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24242 | 0.53516 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20373 | 0.41663 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20578 | 0.43778 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20578 | 0.43778 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19209 | 0.38908 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31206 | 0.69389 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.18483 | 0.34849 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.18483 | 0.34849 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20368 | 0.40141 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.04592 | -0.21465 |
| 3 | backward_elimination | 1 | paired | +0.02341 | -0.03000 |
| 3 | best_party | 1 | paired | +0.00900 | -0.06275 |
| 3 | cost_aware | 1 | paired | +0.03004 | -0.05579 |
| 3 | diversity_selection | 1 | paired | +0.02341 | -0.03000 |
| 3 | dynamic_selection | 1 | paired | +0.02256 | +0.01193 |
| 3 | equal_weights | 1 | paired | -0.00121 | -0.10586 |
| 3 | exhaustive_selection | 1 | paired | +0.02341 | -0.03000 |
| 3 | forward_selection | 1 | paired | +0.02341 | -0.03000 |
| 3 | learned_weights | 1 | paired | +0.02403 | -0.06344 |
| 3 | stacking | 1 | paired | +0.10156 | +0.16928 |
| 3 | threshold | 1 | paired | +0.00900 | -0.06275 |
| 3 | top_k | 1 | paired | +0.02341 | -0.03000 |
| 4 | backward_elimination | 9 | paired | -0.01022 | -0.12113 |
| 4 | best_party | 9 | paired | +0.00057 | -0.03024 |
| 4 | cost_aware | 9 | paired | +0.00057 | -0.03024 |
| 4 | diversity_selection | 9 | paired | -0.01637 | -0.11135 |
| 4 | dynamic_selection | 9 | paired | +0.02305 | -0.00181 |
| 4 | equal_weights | 9 | paired | -0.02462 | -0.13324 |
| 4 | exhaustive_selection | 9 | paired | -0.01022 | -0.12113 |
| 4 | forward_selection | 9 | paired | +0.00057 | -0.03024 |
| 4 | learned_weights | 9 | paired | +0.01376 | -0.02361 |
| 4 | stacking | 9 | paired | +0.10198 | +0.14751 |
| 4 | threshold | 9 | paired | +0.00057 | -0.03024 |
| 4 | top_k | 9 | paired | +0.00057 | -0.03024 |
| 5 | – | 9 | paired | -0.06034 | -0.25344 |
| 7 | backward_elimination | 6 | paired | -0.00612 | -0.08746 |
| 7 | best_party | 6 | paired | -0.00708 | -0.06470 |
| 7 | cost_aware | 6 | paired | -0.00708 | -0.06470 |
| 7 | diversity_selection | 6 | paired | -0.00612 | -0.08746 |
| 7 | dynamic_selection | 6 | paired | +0.03052 | +0.00993 |
| 7 | equal_weights | 6 | paired | -0.00817 | -0.10860 |
| 7 | exhaustive_selection | 6 | paired | -0.00612 | -0.08746 |
| 7 | forward_selection | 6 | paired | -0.00612 | -0.08746 |
| 7 | learned_weights | 6 | paired | -0.01981 | -0.13616 |
| 7 | stacking | 6 | paired | +0.10016 | +0.16866 |
| 7 | threshold | 6 | paired | -0.02707 | -0.17675 |
| 7 | top_k | 6 | paired | -0.02707 | -0.17675 |
| 8 | – | 1 | paired | -0.00968 | -0.12432 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00784 | -0.05024 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00236 | -0.07953 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00031 | -0.07627 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00599 | -0.07440 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00083 | -0.05256 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02538 | +0.00668 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01133 | -0.11590 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03865 | -0.19747 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10123 | +0.16182 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00583 | -0.08991 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00103 | -0.07900 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00236 | -0.07953 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00596 | -0.04924 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9607 | 8.2409 | – | – | – |
| 2 | – | – | 0.1649 | 1.5545 | – | 3219456 | – |
| 3 | – | – | 2.0899 | – | backward_elimination 3.6966, best_party 0.9184, cost_aware 1.8400, diversity_selection 3.2870, dynamic_selection 11.3849, equal_weights 11.6427, exhaustive_selection 2.8940, forward_selection 3.3501, learned_weights 10.3521, stacking 11.4316, threshold 1.1824, top_k 3.1371 | 24289280 | – |
| 4 | – | – | 2.7507 | – | backward_elimination 9.0009, best_party 0.9548, cost_aware 0.9279, diversity_selection 7.8484, dynamic_selection 11.2340, equal_weights 9.9764, exhaustive_selection 8.7531, forward_selection 0.8648, learned_weights 11.8803, stacking 9.2041, threshold 0.8610, top_k 0.8386 | 25255936 | – |
| 5 | – | – | 0.0460 | 1.0605 | – | 3833856 | – |
| 6 | – | – | 1.0914 | 8.1228 | – | – | – |
| 7 | – | – | 2.3870 | – | backward_elimination 8.4835, best_party 1.2089, cost_aware 0.9819, diversity_selection 9.5007, dynamic_selection 9.6459, equal_weights 9.9045, exhaustive_selection 8.4581, forward_selection 7.7281, learned_weights 10.4816, stacking 11.2901, threshold 2.4966, top_k 1.7002 | 24084480 | – |
| 8 | – | – | 0.1381 | 0.8999 | – | 4431872 | – |
| 9 | – | – | 1.1152 | 6.7691 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
