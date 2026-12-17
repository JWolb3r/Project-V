# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24455 | 0.52559 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.01567 | 0.00935 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.21071 | 0.51996 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20901 | 0.51982 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20901 | 0.51982 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.21071 | 0.51996 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20460 | 0.52081 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.06477 | 0.12317 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.21071 | 0.51996 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.21071 | 0.51996 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20901 | 0.51981 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23573 | 0.61805 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20901 | 0.51982 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20901 | 0.51982 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.01396 | 0.00910 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24506 | 0.52878 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24455 | 0.52559 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24455 | 0.52559 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24439 | 0.52538 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.18481 | 0.55036 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24366 | 0.52842 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24506 | 0.52878 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24506 | 0.52878 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24426 | 0.52581 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22198 | 0.63482 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24455 | 0.52559 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24506 | 0.52878 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22966 | 0.52661 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22966 | 0.52661 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22966 | 0.52661 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22842 | 0.52883 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.19575 | 0.55260 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.09101 | 0.27812 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22966 | 0.52661 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22966 | 0.52661 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22917 | 0.52680 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24355 | 0.63146 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22966 | 0.52661 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22966 | 0.52661 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.03265 | +0.00035 |
| 3 | – | 9 | paired | -0.19562 | -0.51956 |
| 4 | backward_elimination | 2 | paired | -0.00265 | -0.00577 |
| 4 | best_party | 2 | paired | -0.00435 | -0.00591 |
| 4 | cost_aware | 2 | paired | -0.00435 | -0.00591 |
| 4 | diversity_selection | 2 | paired | -0.00265 | -0.00577 |
| 4 | dynamic_selection | 2 | paired | -0.00876 | -0.00492 |
| 4 | equal_weights | 2 | paired | -0.14859 | -0.40256 |
| 4 | exhaustive_selection | 2 | paired | -0.00265 | -0.00577 |
| 4 | forward_selection | 2 | paired | -0.00265 | -0.00577 |
| 4 | learned_weights | 2 | paired | -0.00435 | -0.00592 |
| 4 | stacking | 2 | paired | +0.02237 | +0.09232 |
| 4 | threshold | 2 | paired | -0.00435 | -0.00591 |
| 4 | top_k | 2 | paired | -0.00435 | -0.00591 |
| 5 | – | 2 | paired | -0.19940 | -0.51663 |
| 6 | backward_elimination | 7 | paired | +0.03316 | +0.00354 |
| 6 | best_party | 7 | paired | +0.03265 | +0.00035 |
| 6 | cost_aware | 7 | paired | +0.03265 | +0.00035 |
| 6 | diversity_selection | 7 | paired | +0.03250 | +0.00014 |
| 6 | dynamic_selection | 7 | paired | -0.02709 | +0.02512 |
| 6 | equal_weights | 7 | paired | +0.03176 | +0.00319 |
| 6 | exhaustive_selection | 7 | paired | +0.03316 | +0.00354 |
| 6 | forward_selection | 7 | paired | +0.03316 | +0.00354 |
| 6 | learned_weights | 7 | paired | +0.03236 | +0.00058 |
| 6 | stacking | 7 | paired | +0.01008 | +0.10959 |
| 6 | threshold | 7 | paired | +0.03265 | +0.00035 |
| 6 | top_k | 7 | paired | +0.03316 | +0.00354 |
| 8 | backward_elimination | 9 | paired | +0.01837 | -0.00230 |
| 8 | best_party | 9 | paired | +0.01837 | -0.00230 |
| 8 | cost_aware | 9 | paired | +0.01837 | -0.00230 |
| 8 | diversity_selection | 9 | paired | +0.01713 | -0.00008 |
| 8 | dynamic_selection | 9 | paired | -0.01553 | +0.02369 |
| 8 | equal_weights | 9 | paired | -0.12028 | -0.25080 |
| 8 | exhaustive_selection | 9 | paired | +0.01837 | -0.00230 |
| 8 | forward_selection | 9 | paired | +0.01837 | -0.00230 |
| 8 | learned_weights | 9 | paired | +0.01788 | -0.00211 |
| 8 | stacking | 9 | paired | +0.03226 | +0.10254 |
| 8 | threshold | 9 | paired | +0.01837 | -0.00230 |
| 8 | top_k | 9 | paired | +0.01837 | -0.00230 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02157 | +0.10148 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01566 | -0.00190 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01530 | -0.00248 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01713 | +0.01463 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01573 | -0.00156 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12079 | -0.34528 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01556 | -0.00262 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07904 | -0.21672 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01630 | -0.00151 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01556 | -0.00262 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01630 | -0.00151 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01630 | -0.00151 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01556 | -0.00262 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1230 | 4.9706 | – | 5402624 | – |
| 2 | – | – | 1.2596 | 9.9783 | – | – | – |
| 3 | – | – | 0.1562 | 3.8200 | – | 5103616 | – |
| 4 | – | – | 1.6170 | – | backward_elimination 8.3674, best_party 4.5729, cost_aware 4.1372, diversity_selection 7.7814, dynamic_selection 11.0223, equal_weights 11.8869, exhaustive_selection 7.6362, forward_selection 6.4957, learned_weights 8.4340, stacking 11.3142, threshold 3.9553, top_k 3.8525 | 25182208 | – |
| 5 | – | – | 0.0920 | 3.5146 | – | 4304896 | – |
| 6 | – | – | 1.6273 | – | backward_elimination 7.6119, best_party 4.1793, cost_aware 3.9016, diversity_selection 7.2442, dynamic_selection 12.0334, equal_weights 11.6236, exhaustive_selection 6.0784, forward_selection 7.0975, learned_weights 10.4862, stacking 10.1559, threshold 4.5880, top_k 8.1257 | 24002560 | – |
| 7 | – | – | 1.4712 | 10.1673 | – | – | – |
| 8 | – | – | 1.6202 | – | backward_elimination 4.2437, best_party 2.8951, cost_aware 3.8368, diversity_selection 6.4940, dynamic_selection 10.7597, equal_weights 11.8336, exhaustive_selection 3.7730, forward_selection 4.1522, learned_weights 10.6711, stacking 13.0143, threshold 3.4651, top_k 3.9504 | 25174016 | – |
| 9 | – | – | 1.0856 | 9.7516 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
