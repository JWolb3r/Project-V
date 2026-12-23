# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 1 | bank-marketing | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 1 | bank-marketing | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 1 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 1 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51200 | 0.88698 |
| 1 | bank-marketing | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.53240 | 0.88809 |
| 1 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 1 | bank-marketing | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 1 | bank-marketing | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58504 | 0.89218 |
| 1 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61343 | 0.88986 |
| 1 | bank-marketing | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 1 | bank-marketing | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 2 | bank-marketing | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61471 | 0.89174 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51654 | 0.88411 |
| 5 | bank-marketing | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48746 | 0.88190 |
| 6 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51118 | 0.88698 |
| 7 | bank-marketing | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55114 | 0.88964 |
| 7 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59313 | 0.89097 |
| 7 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61809 | 0.89119 |
| 7 | bank-marketing | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 7 | bank-marketing | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61457 | 0.89163 |
| 8 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48130 | 0.88411 |
| 8 | bank-marketing | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54281 | 0.88909 |
| 8 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58247 | 0.89207 |
| 8 | bank-marketing | linear_svm | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61300 | 0.89119 |
| 8 | bank-marketing | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 8 | bank-marketing | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62470 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00278 | +0.00022 |
| 1 | best_party | 3 | paired | -0.00278 | +0.00022 |
| 1 | cost_aware | 3 | paired | -0.00278 | +0.00022 |
| 1 | diversity_selection | 3 | paired | -0.00278 | +0.00022 |
| 1 | dynamic_selection | 3 | paired | -0.10549 | -0.00453 |
| 1 | equal_weights | 3 | paired | -0.08510 | -0.00343 |
| 1 | exhaustive_selection | 3 | paired | -0.00278 | +0.00022 |
| 1 | forward_selection | 3 | paired | -0.00278 | +0.00022 |
| 1 | learned_weights | 3 | paired | -0.03246 | +0.00066 |
| 1 | stacking | 3 | paired | -0.00406 | -0.00166 |
| 1 | threshold | 3 | paired | -0.00278 | +0.00022 |
| 1 | top_k | 3 | paired | -0.00278 | +0.00022 |
| 2 | – | 3 | paired | -0.00278 | +0.00022 |
| 4 | – | 6 | paired | -0.09684 | -0.00697 |
| 5 | – | 9 | paired | -0.13529 | -0.00907 |
| 7 | backward_elimination | 6 | paired | +0.00119 | +0.00055 |
| 7 | best_party | 6 | paired | +0.00119 | +0.00055 |
| 7 | cost_aware | 6 | paired | +0.00119 | +0.00055 |
| 7 | diversity_selection | 6 | paired | +0.00119 | +0.00055 |
| 7 | dynamic_selection | 6 | paired | -0.10219 | -0.00409 |
| 7 | equal_weights | 6 | paired | -0.06224 | -0.00144 |
| 7 | exhaustive_selection | 6 | paired | +0.00119 | +0.00055 |
| 7 | forward_selection | 6 | paired | +0.00119 | +0.00055 |
| 7 | learned_weights | 6 | paired | -0.02025 | -0.00011 |
| 7 | stacking | 6 | paired | +0.00471 | +0.00011 |
| 7 | threshold | 6 | paired | +0.00119 | +0.00055 |
| 7 | top_k | 6 | paired | +0.00119 | +0.00055 |
| 8 | backward_elimination | 9 | paired | +0.00195 | +0.00077 |
| 8 | best_party | 9 | paired | +0.00195 | +0.00077 |
| 8 | cost_aware | 9 | paired | +0.00195 | +0.00077 |
| 8 | diversity_selection | 9 | paired | +0.00195 | +0.00077 |
| 8 | dynamic_selection | 9 | paired | -0.14145 | -0.00686 |
| 8 | equal_weights | 9 | paired | -0.07994 | -0.00188 |
| 8 | exhaustive_selection | 9 | paired | +0.00195 | +0.00077 |
| 8 | forward_selection | 9 | paired | +0.00195 | +0.00077 |
| 8 | learned_weights | 9 | paired | -0.04028 | +0.00111 |
| 8 | stacking | 9 | paired | -0.00975 | +0.00022 |
| 8 | threshold | 9 | paired | +0.00195 | +0.00077 |
| 8 | top_k | 9 | paired | +0.00195 | +0.00077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07576 | -0.00225 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07830 | -0.00527 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00304 | -0.00044 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00012 | +0.00052 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11638 | -0.00516 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03099 | +0.00055 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2633 | – | backward_elimination 0.0175, best_party 0.0169, cost_aware 0.0162, diversity_selection 0.0156, dynamic_selection 0.0297, equal_weights 0.0287, exhaustive_selection 0.0156, forward_selection 0.0155, learned_weights 0.0283, stacking 0.0278, threshold 0.0159, top_k 0.0162 | – | – |
| 2 | – | – | 0.0036 | 0.0199 | – | – | – |
| 3 | – | – | 0.2044 | 0.0212 | – | – | – |
| 4 | – | – | 0.0033 | 0.0197 | – | – | – |
| 5 | – | – | 0.0035 | 0.0200 | – | – | – |
| 6 | – | – | 0.2079 | 0.0223 | – | – | – |
| 7 | – | – | 0.2627 | – | backward_elimination 0.0153, best_party 0.0142, cost_aware 0.0142, diversity_selection 0.0145, dynamic_selection 0.0288, equal_weights 0.0281, exhaustive_selection 0.0145, forward_selection 0.0140, learned_weights 0.0279, stacking 0.0282, threshold 0.0144, top_k 0.0145 | – | – |
| 8 | – | – | 0.2575 | – | backward_elimination 0.0148, best_party 0.0152, cost_aware 0.0150, diversity_selection 0.0151, dynamic_selection 0.0302, equal_weights 0.0290, exhaustive_selection 0.0146, forward_selection 0.0146, learned_weights 0.0303, stacking 0.0289, threshold 0.0150, top_k 0.0152 | – | – |
| 9 | – | – | 0.2063 | 0.0202 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
