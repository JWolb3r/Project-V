# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16955 | 0.45590 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.17200 | 0.36597 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18401 | 0.49675 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18401 | 0.49675 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18451 | 0.52131 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.15331 | 0.36738 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19002 | 0.50395 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18401 | 0.49675 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16528 | 0.42800 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25408 | 0.63307 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.17200 | 0.36597 |
| 1 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.17200 | 0.36597 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13426 | 0.25823 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.12105 | 0.24315 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16215 | 0.38114 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.17943 | 0.45248 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18844 | 0.48352 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19010 | 0.49418 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19010 | 0.49418 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18620 | 0.51396 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.17090 | 0.42543 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19010 | 0.49418 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19010 | 0.49418 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18557 | 0.45911 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26253 | 0.63594 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.17943 | 0.45248 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19010 | 0.49418 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19102 | 0.49899 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18929 | 0.49604 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18929 | 0.49604 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19083 | 0.49736 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19353 | 0.51530 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16343 | 0.39999 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19102 | 0.49899 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19102 | 0.49899 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18931 | 0.49605 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24269 | 0.64229 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18929 | 0.49604 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19102 | 0.49899 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.04174 | -0.07301 |
| 1 | best_party | 9 | paired | -0.03929 | -0.16295 |
| 1 | cost_aware | 9 | paired | -0.02728 | -0.03216 |
| 1 | diversity_selection | 9 | paired | -0.02728 | -0.03216 |
| 1 | dynamic_selection | 9 | paired | -0.02678 | -0.00760 |
| 1 | equal_weights | 9 | paired | -0.05797 | -0.16153 |
| 1 | exhaustive_selection | 9 | paired | -0.02126 | -0.02496 |
| 1 | forward_selection | 9 | paired | -0.02728 | -0.03216 |
| 1 | learned_weights | 9 | paired | -0.04600 | -0.10091 |
| 1 | stacking | 9 | paired | +0.04279 | +0.10416 |
| 1 | threshold | 9 | paired | -0.03929 | -0.16295 |
| 1 | top_k | 9 | paired | -0.03929 | -0.16295 |
| 3 | – | 9 | paired | -0.07702 | -0.27068 |
| 4 | – | 2 | paired | -0.09231 | -0.28258 |
| 5 | – | 7 | paired | -0.04974 | -0.14409 |
| 6 | backward_elimination | 2 | paired | -0.03393 | -0.07325 |
| 6 | best_party | 2 | paired | -0.02492 | -0.04221 |
| 6 | cost_aware | 2 | paired | -0.02326 | -0.03155 |
| 6 | diversity_selection | 2 | paired | -0.02326 | -0.03155 |
| 6 | dynamic_selection | 2 | paired | -0.02716 | -0.01177 |
| 6 | equal_weights | 2 | paired | -0.04245 | -0.10030 |
| 6 | exhaustive_selection | 2 | paired | -0.02326 | -0.03155 |
| 6 | forward_selection | 2 | paired | -0.02326 | -0.03155 |
| 6 | learned_weights | 2 | paired | -0.02779 | -0.06662 |
| 6 | stacking | 2 | paired | +0.04917 | +0.11021 |
| 6 | threshold | 2 | paired | -0.03393 | -0.07325 |
| 6 | top_k | 2 | paired | -0.02326 | -0.03155 |
| 8 | backward_elimination | 7 | paired | -0.02088 | -0.02625 |
| 8 | best_party | 7 | paired | -0.02261 | -0.02919 |
| 8 | cost_aware | 7 | paired | -0.02261 | -0.02919 |
| 8 | diversity_selection | 7 | paired | -0.02107 | -0.02787 |
| 8 | dynamic_selection | 7 | paired | -0.01837 | -0.00993 |
| 8 | equal_weights | 7 | paired | -0.04847 | -0.12525 |
| 8 | exhaustive_selection | 7 | paired | -0.02088 | -0.02625 |
| 8 | forward_selection | 7 | paired | -0.02088 | -0.02625 |
| 8 | learned_weights | 7 | paired | -0.02259 | -0.02918 |
| 8 | stacking | 7 | paired | +0.03079 | +0.11706 |
| 8 | threshold | 7 | paired | -0.02261 | -0.02919 |
| 8 | top_k | 7 | paired | -0.02088 | -0.02625 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03218 | -0.05750 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02380 | -0.02999 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02410 | -0.00977 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03194 | -0.08846 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02387 | -0.03053 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03213 | -0.06557 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04963 | -0.12903 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02438 | -0.03097 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04092 | +0.11047 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07303 | -0.23245 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02781 | -0.07358 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02180 | -0.02759 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02894 | -0.07812 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3554 | – | backward_elimination 8.4982, best_party 2.5575, cost_aware 5.4454, diversity_selection 6.6017, dynamic_selection 13.7849, equal_weights 13.9789, exhaustive_selection 5.3119, forward_selection 5.5144, learned_weights 13.7054, stacking 14.9491, threshold 3.0308, top_k 2.7262 | 25780224 | – |
| 2 | – | – | 1.1904 | 9.0781 | – | – | – |
| 3 | – | – | 0.1174 | 2.9259 | – | 3805184 | – |
| 4 | – | – | 0.1577 | 3.0928 | – | 4128768 | – |
| 5 | – | – | 0.1878 | 2.8208 | – | 4145152 | – |
| 6 | – | – | 2.2808 | – | backward_elimination 10.0275, best_party 2.4281, cost_aware 6.1354, diversity_selection 5.4084, dynamic_selection 13.8865, equal_weights 13.5081, exhaustive_selection 4.6230, forward_selection 5.4763, learned_weights 16.3874, stacking 13.4133, threshold 10.1978, top_k 5.5514 | 24625152 | – |
| 7 | – | – | 1.2118 | 8.4143 | – | – | – |
| 8 | – | – | 2.1251 | – | backward_elimination 5.3446, best_party 2.9730, cost_aware 2.2507, diversity_selection 5.4904, dynamic_selection 12.4362, equal_weights 12.4417, exhaustive_selection 5.1399, forward_selection 5.6329, learned_weights 17.2687, stacking 12.9089, threshold 3.0396, top_k 5.4172 | 25456640 | – |
| 9 | – | – | 1.3124 | 8.8882 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
