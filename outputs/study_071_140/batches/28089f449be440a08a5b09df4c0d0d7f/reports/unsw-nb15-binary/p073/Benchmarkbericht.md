# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89542 | 0.90371 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89345 | 0.90160 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89935 | 0.90787 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89460 | 0.90285 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 2 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89058 | 0.89872 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89482 | 0.90307 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90546 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90235 | 0.91153 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89371 | 0.90193 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 3 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |
| 4 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 5 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 6 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89570 | 0.90399 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89084 | 0.89900 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89084 | 0.89900 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89570 | 0.90399 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89398 | 0.90222 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90083 | 0.90926 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89570 | 0.90399 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89570 | 0.90399 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89084 | 0.89900 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89462 | 0.90291 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89084 | 0.89900 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89570 | 0.90399 |
| 8 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |
| 9 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89062 | 0.89873 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00238 | -0.00244 |
| 2 | backward_elimination | 8 | paired | -0.00238 | -0.00244 |
| 2 | best_party | 8 | paired | -0.00238 | -0.00244 |
| 2 | cost_aware | 8 | paired | -0.00238 | -0.00244 |
| 2 | diversity_selection | 8 | paired | +0.00246 | +0.00256 |
| 2 | dynamic_selection | 8 | paired | +0.00049 | +0.00045 |
| 2 | equal_weights | 8 | paired | +0.00639 | +0.00671 |
| 2 | exhaustive_selection | 8 | paired | -0.00238 | -0.00244 |
| 2 | forward_selection | 8 | paired | -0.00238 | -0.00244 |
| 2 | learned_weights | 8 | paired | -0.00238 | -0.00244 |
| 2 | stacking | 8 | paired | +0.00164 | +0.00169 |
| 2 | threshold | 8 | paired | -0.00238 | -0.00244 |
| 2 | top_k | 8 | paired | -0.00238 | -0.00244 |
| 3 | backward_elimination | 4 | paired | -0.00157 | -0.00160 |
| 3 | best_party | 4 | paired | -0.00157 | -0.00160 |
| 3 | cost_aware | 4 | paired | -0.00157 | -0.00160 |
| 3 | diversity_selection | 4 | paired | +0.00263 | +0.00274 |
| 3 | dynamic_selection | 4 | paired | +0.00453 | +0.00513 |
| 3 | equal_weights | 4 | paired | +0.01016 | +0.01120 |
| 3 | exhaustive_selection | 4 | paired | -0.00157 | -0.00160 |
| 3 | forward_selection | 4 | paired | -0.00157 | -0.00160 |
| 3 | learned_weights | 4 | paired | -0.00157 | -0.00160 |
| 3 | stacking | 4 | paired | +0.00152 | +0.00159 |
| 3 | threshold | 4 | paired | -0.00157 | -0.00160 |
| 3 | top_k | 4 | paired | -0.00157 | -0.00160 |
| 6 | – | 5 | paired | -0.48810 | -0.22064 |
| 7 | backward_elimination | 5 | paired | +0.00262 | +0.00273 |
| 7 | best_party | 5 | paired | -0.00224 | -0.00227 |
| 7 | cost_aware | 5 | paired | -0.00224 | -0.00227 |
| 7 | diversity_selection | 5 | paired | +0.00262 | +0.00273 |
| 7 | dynamic_selection | 5 | paired | +0.00090 | +0.00096 |
| 7 | equal_weights | 5 | paired | +0.00775 | +0.00799 |
| 7 | exhaustive_selection | 5 | paired | +0.00262 | +0.00273 |
| 7 | forward_selection | 5 | paired | +0.00262 | +0.00273 |
| 7 | learned_weights | 5 | paired | -0.00224 | -0.00227 |
| 7 | stacking | 5 | paired | +0.00154 | +0.00164 |
| 7 | threshold | 5 | paired | -0.00224 | -0.00227 |
| 7 | top_k | 5 | paired | +0.00262 | +0.00273 |
| 9 | – | 4 | paired | -0.00157 | -0.00160 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00044 | -0.00044 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00257 | +0.00267 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00206 | -0.00210 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00044 | -0.00044 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00044 | -0.00044 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00810 | +0.00863 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00197 | +0.00218 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00044 | -0.00044 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00206 | -0.00210 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00206 | -0.00210 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16402 | -0.07489 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00206 | -0.00210 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00157 | +0.00164 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0231 | 0.7338 | – | – | – |
| 2 | – | – | 6.7068 | – | backward_elimination 0.7303, best_party 0.6894, cost_aware 0.7054, diversity_selection 1.0914, dynamic_selection 1.5520, equal_weights 1.5487, exhaustive_selection 0.6805, forward_selection 0.6790, learned_weights 1.5486, stacking 1.5599, threshold 0.6935, top_k 0.6847 | – | – |
| 3 | – | – | 6.9320 | – | backward_elimination 0.6953, best_party 0.7085, cost_aware 0.6893, diversity_selection 1.0697, dynamic_selection 1.7229, equal_weights 2.1124, exhaustive_selection 0.7000, forward_selection 0.7254, learned_weights 1.8361, stacking 1.7400, threshold 0.7568, top_k 0.7468 | – | – |
| 4 | – | – | 3.7402 | 0.8564 | – | – | – |
| 5 | – | – | 3.7475 | 0.7825 | – | – | – |
| 6 | – | – | 0.0125 | 0.4991 | – | – | – |
| 7 | – | – | 6.1091 | – | backward_elimination 1.0701, best_party 0.7108, cost_aware 0.7317, diversity_selection 1.0661, dynamic_selection 1.4590, equal_weights 1.4574, exhaustive_selection 1.0582, forward_selection 1.0708, learned_weights 1.4603, stacking 1.4408, threshold 0.7160, top_k 1.0585 | – | – |
| 8 | – | – | 3.7414 | 0.7969 | – | – | – |
| 9 | – | – | 0.0242 | 0.7468 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
