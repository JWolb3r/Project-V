# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89724 | 0.90556 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89502 | 0.90331 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89819 | 0.90645 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89502 | 0.90331 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |
| 2 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 4 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89742 | 0.90579 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89636 | 0.90479 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89660 | 0.90496 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89636 | 0.90479 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89308 | 0.90134 |
| 6 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89126 | 0.90023 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89610 | 0.90436 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89367 | 0.90192 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89800 | 0.90610 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89367 | 0.90192 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89553 | 0.90355 |
| 8 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89547 | 0.90536 |
| 9 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89578 | 0.90398 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00279 | +0.00282 |
| 1 | best_party | 2 | paired | +0.00279 | +0.00282 |
| 1 | cost_aware | 2 | paired | +0.00279 | +0.00282 |
| 1 | diversity_selection | 2 | paired | +0.00279 | +0.00282 |
| 1 | dynamic_selection | 2 | paired | +0.00425 | +0.00439 |
| 1 | equal_weights | 2 | paired | +0.00204 | +0.00215 |
| 1 | exhaustive_selection | 2 | paired | +0.00279 | +0.00282 |
| 1 | forward_selection | 2 | paired | +0.00279 | +0.00282 |
| 1 | learned_weights | 2 | paired | +0.00279 | +0.00282 |
| 1 | stacking | 2 | paired | +0.00520 | +0.00528 |
| 1 | threshold | 2 | paired | +0.00204 | +0.00215 |
| 1 | top_k | 2 | paired | +0.00279 | +0.00282 |
| 5 | backward_elimination | 3 | paired | +0.00068 | +0.00080 |
| 5 | best_party | 3 | paired | +0.00068 | +0.00080 |
| 5 | cost_aware | 3 | paired | +0.00068 | +0.00080 |
| 5 | diversity_selection | 3 | paired | +0.00068 | +0.00080 |
| 5 | dynamic_selection | 3 | paired | +0.00502 | +0.00526 |
| 5 | equal_weights | 3 | paired | +0.00396 | +0.00425 |
| 5 | exhaustive_selection | 3 | paired | +0.00068 | +0.00080 |
| 5 | forward_selection | 3 | paired | +0.00068 | +0.00080 |
| 5 | learned_weights | 3 | paired | +0.00068 | +0.00080 |
| 5 | stacking | 3 | paired | +0.00420 | +0.00442 |
| 5 | threshold | 3 | paired | +0.00396 | +0.00425 |
| 5 | top_k | 3 | paired | +0.00068 | +0.00080 |
| 6 | – | 4 | paired | -0.00155 | -0.00078 |
| 7 | backward_elimination | 4 | paired | +0.00272 | +0.00254 |
| 7 | best_party | 4 | paired | +0.00272 | +0.00254 |
| 7 | cost_aware | 4 | paired | +0.00272 | +0.00254 |
| 7 | diversity_selection | 4 | paired | +0.00272 | +0.00254 |
| 7 | dynamic_selection | 4 | paired | +0.00329 | +0.00335 |
| 7 | equal_weights | 4 | paired | +0.00086 | +0.00091 |
| 7 | exhaustive_selection | 4 | paired | +0.00272 | +0.00254 |
| 7 | forward_selection | 4 | paired | +0.00272 | +0.00254 |
| 7 | learned_weights | 4 | paired | +0.00272 | +0.00254 |
| 7 | stacking | 4 | paired | +0.00519 | +0.00509 |
| 7 | threshold | 4 | paired | +0.00086 | +0.00091 |
| 7 | top_k | 4 | paired | +0.00272 | +0.00254 |
| 8 | – | 3 | paired | +0.00307 | +0.00482 |
| 9 | – | 2 | paired | +0.00279 | +0.00282 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00144 | +0.00229 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00419 | +0.00433 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00229 | +0.00244 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00229 | +0.00244 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00206 | +0.00205 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00487 | +0.00493 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.8538 | – | backward_elimination 2.7091, best_party 2.5498, cost_aware 2.3962, diversity_selection 2.2242, dynamic_selection 4.3544, equal_weights 6.1046, exhaustive_selection 2.3923, forward_selection 2.1829, learned_weights 4.9105, stacking 4.5404, threshold 4.3588, top_k 2.0883 | 25198592 | – |
| 2 | – | – | 10.2804 | 3.0715 | – | – | – |
| 3 | – | – | 11.5410 | 3.6745 | – | – | – |
| 4 | – | – | 10.5157 | 3.3042 | – | – | – |
| 5 | – | – | 14.5473 | – | backward_elimination 2.1372, best_party 2.3631, cost_aware 2.2658, diversity_selection 2.3124, dynamic_selection 4.4723, equal_weights 4.3475, exhaustive_selection 2.1272, forward_selection 2.5139, learned_weights 4.2223, stacking 3.9596, threshold 4.2856, top_k 2.0545 | 23576576 | – |
| 6 | – | – | 0.1020 | 2.5426 | – | 4124672 | – |
| 7 | – | – | 14.6300 | – | backward_elimination 2.0257, best_party 2.0759, cost_aware 2.0742, diversity_selection 2.0577, dynamic_selection 4.0302, equal_weights 4.0103, exhaustive_selection 2.0078, forward_selection 1.9614, learned_weights 4.2125, stacking 4.0554, threshold 4.3098, top_k 2.0342 | 25137152 | – |
| 8 | – | – | 0.0985 | 3.2242 | – | 3903488 | – |
| 9 | – | – | 0.1171 | 3.1215 | – | 3969024 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
