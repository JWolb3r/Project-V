# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20865 | 0.49274 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19349 | 0.43243 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19349 | 0.43243 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20865 | 0.49274 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24081 | 0.53876 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12069 | 0.25760 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20865 | 0.49274 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20865 | 0.49274 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19337 | 0.43243 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27230 | 0.64716 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19349 | 0.43243 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20865 | 0.49274 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21846 | 0.51190 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21279 | 0.50782 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21279 | 0.50782 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21846 | 0.51190 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.22763 | 0.51565 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21342 | 0.47356 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21846 | 0.51190 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21846 | 0.51190 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21280 | 0.50783 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25073 | 0.66599 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21279 | 0.50782 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21141 | 0.50816 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.04016 | 0.04711 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12726 | 0.25705 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20906 | 0.48394 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21189 | 0.50464 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21189 | 0.50464 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21189 | 0.50464 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.22941 | 0.51980 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20906 | 0.48394 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21189 | 0.50464 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21189 | 0.50464 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21109 | 0.49546 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.25407 | 0.66509 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21189 | 0.50464 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21189 | 0.50464 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21279 | 0.50782 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00263 | -0.03617 |
| 1 | best_party | 9 | paired | -0.01780 | -0.09648 |
| 1 | cost_aware | 9 | paired | -0.01780 | -0.09648 |
| 1 | diversity_selection | 9 | paired | -0.00263 | -0.03617 |
| 1 | dynamic_selection | 9 | paired | +0.02953 | +0.00984 |
| 1 | equal_weights | 9 | paired | -0.09060 | -0.27131 |
| 1 | exhaustive_selection | 9 | paired | -0.00263 | -0.03617 |
| 1 | forward_selection | 9 | paired | -0.00263 | -0.03617 |
| 1 | learned_weights | 9 | paired | -0.01792 | -0.09648 |
| 1 | stacking | 9 | paired | +0.06102 | +0.11825 |
| 1 | threshold | 9 | paired | -0.01780 | -0.09648 |
| 1 | top_k | 9 | paired | -0.00263 | -0.03617 |
| 2 | backward_elimination | 8 | paired | +0.00656 | -0.01333 |
| 2 | best_party | 8 | paired | +0.00089 | -0.01741 |
| 2 | cost_aware | 8 | paired | +0.00089 | -0.01741 |
| 2 | diversity_selection | 8 | paired | +0.00656 | -0.01333 |
| 2 | dynamic_selection | 8 | paired | +0.01573 | -0.00959 |
| 2 | equal_weights | 8 | paired | +0.00152 | -0.05168 |
| 2 | exhaustive_selection | 8 | paired | +0.00656 | -0.01333 |
| 2 | forward_selection | 8 | paired | +0.00656 | -0.01333 |
| 2 | learned_weights | 8 | paired | +0.00090 | -0.01741 |
| 2 | stacking | 8 | paired | +0.03883 | +0.14076 |
| 2 | threshold | 8 | paired | +0.00089 | -0.01741 |
| 2 | top_k | 8 | paired | -0.00048 | -0.01708 |
| 4 | – | 9 | paired | -0.17113 | -0.48180 |
| 5 | – | 3 | paired | -0.08610 | -0.26868 |
| 6 | backward_elimination | 3 | paired | -0.00430 | -0.04179 |
| 6 | best_party | 3 | paired | -0.00147 | -0.02109 |
| 6 | cost_aware | 3 | paired | -0.00147 | -0.02109 |
| 6 | diversity_selection | 3 | paired | -0.00147 | -0.02109 |
| 6 | dynamic_selection | 3 | paired | +0.01606 | -0.00593 |
| 6 | equal_weights | 3 | paired | -0.00430 | -0.04179 |
| 6 | exhaustive_selection | 3 | paired | -0.00147 | -0.02109 |
| 6 | forward_selection | 3 | paired | -0.00147 | -0.02109 |
| 6 | learned_weights | 3 | paired | -0.00227 | -0.03027 |
| 6 | stacking | 3 | paired | +0.04072 | +0.13936 |
| 6 | threshold | 3 | paired | -0.00147 | -0.02109 |
| 6 | top_k | 3 | paired | -0.00147 | -0.02109 |
| 7 | – | 8 | paired | +0.00089 | -0.01741 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02044 | -0.00189 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00082 | -0.02353 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00612 | -0.04499 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04685 | +0.13279 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03112 | -0.12159 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00612 | -0.04499 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00082 | -0.02353 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00012 | -0.03043 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00612 | -0.04499 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00082 | -0.02353 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00643 | -0.04805 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00153 | -0.02478 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08544 | -0.25596 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1861 | – | backward_elimination 7.4334, best_party 6.1228, cost_aware 4.9563, diversity_selection 7.9569, dynamic_selection 10.0410, equal_weights 8.5854, exhaustive_selection 8.0649, forward_selection 7.5429, learned_weights 9.7196, stacking 10.9290, threshold 7.9271, top_k 8.7642 | 25137152 | – |
| 2 | – | – | 2.2148 | – | backward_elimination 8.9400, best_party 7.0745, cost_aware 6.6776, diversity_selection 8.9989, dynamic_selection 9.7576, equal_weights 9.3814, exhaustive_selection 7.9306, forward_selection 7.5589, learned_weights 9.0208, stacking 9.7367, threshold 6.8863, top_k 8.2227 | 24989696 | – |
| 3 | – | – | 1.5000 | 10.1426 | – | – | – |
| 4 | – | – | 0.1431 | 1.3512 | – | 4550656 | – |
| 5 | – | – | 0.1366 | 1.7076 | – | 4358144 | – |
| 6 | – | – | 1.8120 | – | backward_elimination 9.2933, best_party 6.1389, cost_aware 7.8114, diversity_selection 7.8801, dynamic_selection 9.9171, equal_weights 10.3288, exhaustive_selection 7.8824, forward_selection 7.4587, learned_weights 9.5215, stacking 10.8180, threshold 7.3784, top_k 6.9710 | 24539136 | – |
| 7 | – | – | 0.1256 | 7.6014 | – | 4161536 | – |
| 8 | – | – | 1.5001 | 9.7113 | – | – | – |
| 9 | – | – | 1.5485 | 9.4475 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
