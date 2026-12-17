# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21563 | 0.52380 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21257 | 0.52590 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21257 | 0.52590 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21563 | 0.52380 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23246 | 0.54063 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21563 | 0.52380 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21563 | 0.52380 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21563 | 0.52380 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21257 | 0.52590 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.22968 | 0.63487 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21257 | 0.52590 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21563 | 0.52380 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21467 | 0.52264 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23100 | 0.53908 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21467 | 0.52264 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.22975 | 0.63465 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21294 | 0.52548 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 6 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.09824 | 0.13416 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.09582 | 0.13251 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21574 | 0.52658 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21267 | 0.52806 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21267 | 0.52806 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21574 | 0.52658 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23166 | 0.54135 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21574 | 0.52658 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21574 | 0.52658 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21574 | 0.52658 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21271 | 0.52809 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.25123 | 0.62186 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21267 | 0.52806 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.21574 | 0.52658 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | +0.00374 | -0.00144 |
| 2 | best_party | 5 | paired | +0.00067 | +0.00067 |
| 2 | cost_aware | 5 | paired | +0.00067 | +0.00067 |
| 2 | diversity_selection | 5 | paired | +0.00374 | -0.00144 |
| 2 | dynamic_selection | 5 | paired | +0.02057 | +0.01539 |
| 2 | equal_weights | 5 | paired | +0.00374 | -0.00144 |
| 2 | exhaustive_selection | 5 | paired | +0.00374 | -0.00144 |
| 2 | forward_selection | 5 | paired | +0.00374 | -0.00144 |
| 2 | learned_weights | 5 | paired | +0.00067 | +0.00067 |
| 2 | stacking | 5 | paired | +0.01778 | +0.10963 |
| 2 | threshold | 5 | paired | +0.00067 | +0.00067 |
| 2 | top_k | 5 | paired | +0.00374 | -0.00144 |
| 3 | – | 1 | paired | -0.00042 | -0.00025 |
| 4 | backward_elimination | 1 | paired | -0.00042 | -0.00025 |
| 4 | best_party | 1 | paired | -0.00042 | -0.00025 |
| 4 | cost_aware | 1 | paired | -0.00042 | -0.00025 |
| 4 | diversity_selection | 1 | paired | +0.00131 | -0.00309 |
| 4 | dynamic_selection | 1 | paired | +0.01764 | +0.01335 |
| 4 | equal_weights | 1 | paired | +0.00131 | -0.00309 |
| 4 | exhaustive_selection | 1 | paired | -0.00042 | -0.00025 |
| 4 | forward_selection | 1 | paired | -0.00042 | -0.00025 |
| 4 | learned_weights | 1 | paired | -0.00042 | -0.00025 |
| 4 | stacking | 1 | paired | +0.01640 | +0.10892 |
| 4 | threshold | 1 | paired | -0.00042 | -0.00025 |
| 4 | top_k | 1 | paired | -0.00042 | -0.00025 |
| 6 | – | 9 | paired | -0.11305 | -0.39476 |
| 7 | – | 5 | paired | -0.11608 | -0.39273 |
| 8 | backward_elimination | 9 | paired | +0.00445 | -0.00233 |
| 8 | best_party | 9 | paired | +0.00138 | -0.00085 |
| 8 | cost_aware | 9 | paired | +0.00138 | -0.00085 |
| 8 | diversity_selection | 9 | paired | +0.00445 | -0.00233 |
| 8 | dynamic_selection | 9 | paired | +0.02037 | +0.01243 |
| 8 | equal_weights | 9 | paired | +0.00445 | -0.00233 |
| 8 | exhaustive_selection | 9 | paired | +0.00445 | -0.00233 |
| 8 | forward_selection | 9 | paired | +0.00445 | -0.00233 |
| 8 | learned_weights | 9 | paired | +0.00143 | -0.00082 |
| 8 | stacking | 9 | paired | +0.03994 | +0.09295 |
| 8 | threshold | 9 | paired | +0.00138 | -0.00085 |
| 8 | top_k | 9 | paired | +0.00445 | -0.00233 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02471 | +0.10383 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00054 | -0.00014 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00259 | -0.00134 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01953 | +0.01372 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00054 | -0.00014 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00259 | -0.00134 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07652 | -0.26258 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00317 | -0.00229 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00259 | -0.00134 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00317 | -0.00229 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00054 | -0.00014 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00056 | -0.00013 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00259 | -0.00134 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1847 | 9.8341 | – | – | – |
| 2 | – | – | 1.2932 | – | backward_elimination 10.0134, best_party 7.9394, cost_aware 8.9668, diversity_selection 10.9173, dynamic_selection 9.2962, equal_weights 9.4994, exhaustive_selection 11.9681, forward_selection 10.4843, learned_weights 10.0895, stacking 9.7687, threshold 8.4373, top_k 10.1290 | 24383488 | – |
| 3 | – | – | 0.1106 | 8.2493 | – | 5292032 | – |
| 4 | – | – | 1.2761 | – | backward_elimination 8.3272, best_party 7.6419, cost_aware 8.2592, diversity_selection 8.6742, dynamic_selection 9.2973, equal_weights 8.8221, exhaustive_selection 9.4208, forward_selection 9.0863, learned_weights 9.8547, stacking 10.3116, threshold 8.8028, top_k 8.9582 | 22843392 | – |
| 5 | – | – | 1.2673 | 8.7481 | – | – | – |
| 6 | – | – | 0.0943 | 1.6412 | – | 3506176 | – |
| 7 | – | – | 0.1338 | 1.5563 | – | 4431872 | – |
| 8 | – | – | 1.3707 | – | backward_elimination 11.0430, best_party 8.6929, cost_aware 9.1648, diversity_selection 10.7516, dynamic_selection 10.0252, equal_weights 10.3919, exhaustive_selection 9.8034, forward_selection 8.6814, learned_weights 8.9080, stacking 10.4470, threshold 8.5802, top_k 10.4605 | 25960448 | – |
| 9 | – | – | 1.1382 | 8.6178 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
