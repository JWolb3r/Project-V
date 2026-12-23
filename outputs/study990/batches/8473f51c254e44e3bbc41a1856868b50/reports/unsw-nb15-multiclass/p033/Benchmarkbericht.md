# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21476 | 0.52703 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20541 | 0.52503 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20541 | 0.52503 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21476 | 0.52703 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20670 | 0.52575 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21476 | 0.52703 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21476 | 0.52703 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21476 | 0.52703 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20541 | 0.52503 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22586 | 0.63468 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20541 | 0.52503 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21476 | 0.52703 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21255 | 0.52897 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20379 | 0.52724 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20379 | 0.52724 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21255 | 0.52897 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20513 | 0.52787 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21255 | 0.52897 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21255 | 0.52897 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21255 | 0.52897 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20381 | 0.52724 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24335 | 0.62142 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20379 | 0.52724 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21255 | 0.52897 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20541 | 0.52503 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21305 | 0.52706 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20674 | 0.52594 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20674 | 0.52594 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21305 | 0.52706 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20782 | 0.52643 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21305 | 0.52706 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21305 | 0.52706 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21305 | 0.52706 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20674 | 0.52594 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21808 | 0.63664 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20674 | 0.52594 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21305 | 0.52706 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.01607 | 0.00983 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.01737 | 0.01015 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00140 | +0.00130 |
| 1 | best_party | 2 | paired | -0.00795 | -0.00070 |
| 1 | cost_aware | 2 | paired | -0.00795 | -0.00070 |
| 1 | diversity_selection | 2 | paired | +0.00140 | +0.00130 |
| 1 | dynamic_selection | 2 | paired | -0.00666 | +0.00002 |
| 1 | equal_weights | 2 | paired | +0.00140 | +0.00130 |
| 1 | exhaustive_selection | 2 | paired | +0.00140 | +0.00130 |
| 1 | forward_selection | 2 | paired | +0.00140 | +0.00130 |
| 1 | learned_weights | 2 | paired | -0.00795 | -0.00070 |
| 1 | stacking | 2 | paired | +0.01250 | +0.10895 |
| 1 | threshold | 2 | paired | -0.00795 | -0.00070 |
| 1 | top_k | 2 | paired | +0.00140 | +0.00130 |
| 3 | backward_elimination | 9 | paired | +0.00126 | +0.00006 |
| 3 | best_party | 9 | paired | -0.00749 | -0.00168 |
| 3 | cost_aware | 9 | paired | -0.00749 | -0.00168 |
| 3 | diversity_selection | 9 | paired | +0.00126 | +0.00006 |
| 3 | dynamic_selection | 9 | paired | -0.00615 | -0.00104 |
| 3 | equal_weights | 9 | paired | +0.00126 | +0.00006 |
| 3 | exhaustive_selection | 9 | paired | +0.00126 | +0.00006 |
| 3 | forward_selection | 9 | paired | +0.00126 | +0.00006 |
| 3 | learned_weights | 9 | paired | -0.00748 | -0.00168 |
| 3 | stacking | 9 | paired | +0.03206 | +0.09251 |
| 3 | threshold | 9 | paired | -0.00749 | -0.00168 |
| 3 | top_k | 9 | paired | +0.00126 | +0.00006 |
| 4 | – | 2 | paired | -0.00795 | -0.00070 |
| 6 | backward_elimination | 5 | paired | +0.00116 | +0.00183 |
| 6 | best_party | 5 | paired | -0.00516 | +0.00070 |
| 6 | cost_aware | 5 | paired | -0.00516 | +0.00070 |
| 6 | diversity_selection | 5 | paired | +0.00116 | +0.00183 |
| 6 | dynamic_selection | 5 | paired | -0.00407 | +0.00120 |
| 6 | equal_weights | 5 | paired | +0.00116 | +0.00183 |
| 6 | exhaustive_selection | 5 | paired | +0.00116 | +0.00183 |
| 6 | forward_selection | 5 | paired | +0.00116 | +0.00183 |
| 6 | learned_weights | 5 | paired | -0.00516 | +0.00070 |
| 6 | stacking | 5 | paired | +0.00619 | +0.11141 |
| 6 | threshold | 5 | paired | -0.00516 | +0.00070 |
| 6 | top_k | 5 | paired | +0.00116 | +0.00183 |
| 7 | – | 5 | paired | -0.19583 | -0.51540 |
| 8 | – | 9 | paired | -0.19391 | -0.51876 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00127 | +0.00106 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00563 | +0.00006 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00127 | +0.00106 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00687 | -0.00056 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00687 | -0.00056 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00687 | -0.00056 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00127 | +0.00106 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00127 | +0.00106 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00127 | +0.00106 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13256 | -0.34495 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01692 | +0.10429 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00127 | +0.00106 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00686 | -0.00056 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1901 | – | backward_elimination 9.6562, best_party 6.4557, cost_aware 5.3602, diversity_selection 10.9708, dynamic_selection 10.7063, equal_weights 9.6537, exhaustive_selection 10.2196, forward_selection 11.8618, learned_weights 10.1867, stacking 11.3169, threshold 5.4868, top_k 10.1169 | 23891968 | – |
| 2 | – | – | 1.1071 | 8.9165 | – | – | – |
| 3 | – | – | 1.2748 | – | backward_elimination 10.3711, best_party 5.5786, cost_aware 4.7767, diversity_selection 9.2697, dynamic_selection 10.5525, equal_weights 9.4500, exhaustive_selection 12.1143, forward_selection 12.3966, learned_weights 10.2385, stacking 11.8410, threshold 5.7383, top_k 11.4664 | 25985024 | – |
| 4 | – | – | 0.1070 | 6.5076 | – | 4988928 | – |
| 5 | – | – | 1.0997 | 8.9173 | – | – | – |
| 6 | – | – | 1.3458 | – | backward_elimination 11.4201, best_party 5.9859, cost_aware 7.1718, diversity_selection 11.0316, dynamic_selection 12.2415, equal_weights 10.5899, exhaustive_selection 10.9843, forward_selection 10.1983, learned_weights 9.9632, stacking 12.0071, threshold 7.3960, top_k 10.9804 | 24494080 | – |
| 7 | – | – | 0.1297 | 5.9206 | – | 3817472 | – |
| 8 | – | – | 0.1530 | 5.2117 | – | 5124096 | – |
| 9 | – | – | 1.1747 | 8.3066 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
