# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60403 | 0.71682 |
| 3 | telco-customer-churn | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65752 | 0.75586 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67415 | 0.78424 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69261 | 0.77786 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69261 | 0.77786 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67415 | 0.78424 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57409 | 0.76934 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61219 | 0.77289 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67415 | 0.78424 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69261 | 0.77786 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67589 | 0.78353 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70154 | 0.79489 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67415 | 0.78424 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67415 | 0.78424 |
| 5 | telco-customer-churn | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65689 | 0.75515 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65689 | 0.75515 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65689 | 0.75515 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65689 | 0.75515 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65353 | 0.77289 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57312 | 0.77005 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61524 | 0.77644 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65689 | 0.75515 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65689 | 0.75515 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65784 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68593 | 0.78921 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64090 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65689 | 0.75515 |
| 7 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 8 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67487 | 0.76650 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66404 | 0.75373 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66404 | 0.75373 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66404 | 0.75373 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60637 | 0.77786 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64366 | 0.78424 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66404 | 0.75373 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66404 | 0.75373 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67482 | 0.78495 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70741 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68168 | 0.79134 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66404 | 0.75373 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10581 | -0.07523 |
| 3 | – | 8 | paired | -0.06122 | -0.04471 |
| 4 | backward_elimination | 8 | paired | -0.04459 | -0.01632 |
| 4 | best_party | 8 | paired | -0.02613 | -0.02271 |
| 4 | cost_aware | 8 | paired | -0.02613 | -0.02271 |
| 4 | diversity_selection | 8 | paired | -0.04459 | -0.01632 |
| 4 | dynamic_selection | 8 | paired | -0.14465 | -0.03123 |
| 4 | equal_weights | 8 | paired | -0.10655 | -0.02768 |
| 4 | exhaustive_selection | 8 | paired | -0.04459 | -0.01632 |
| 4 | forward_selection | 8 | paired | -0.02613 | -0.02271 |
| 4 | learned_weights | 8 | paired | -0.04284 | -0.01703 |
| 4 | stacking | 8 | paired | -0.01720 | -0.00568 |
| 4 | threshold | 8 | paired | -0.04459 | -0.01632 |
| 4 | top_k | 8 | paired | -0.04459 | -0.01632 |
| 5 | – | 7 | paired | -0.05315 | -0.03903 |
| 6 | backward_elimination | 7 | paired | -0.05315 | -0.03903 |
| 6 | best_party | 7 | paired | -0.05315 | -0.03903 |
| 6 | cost_aware | 7 | paired | -0.05315 | -0.03903 |
| 6 | diversity_selection | 7 | paired | -0.05651 | -0.02129 |
| 6 | dynamic_selection | 7 | paired | -0.13692 | -0.02413 |
| 6 | equal_weights | 7 | paired | -0.09480 | -0.01774 |
| 6 | exhaustive_selection | 7 | paired | -0.05315 | -0.03903 |
| 6 | forward_selection | 7 | paired | -0.05315 | -0.03903 |
| 6 | learned_weights | 7 | paired | -0.05220 | -0.01065 |
| 6 | stacking | 7 | paired | -0.02411 | -0.00497 |
| 6 | threshold | 7 | paired | -0.06914 | -0.01065 |
| 6 | top_k | 7 | paired | -0.05315 | -0.03903 |
| 9 | backward_elimination | 1 | paired | -0.03497 | -0.02555 |
| 9 | best_party | 1 | paired | -0.04580 | -0.03833 |
| 9 | cost_aware | 1 | paired | -0.04580 | -0.03833 |
| 9 | diversity_selection | 1 | paired | -0.04580 | -0.03833 |
| 9 | dynamic_selection | 1 | paired | -0.10347 | -0.01419 |
| 9 | equal_weights | 1 | paired | -0.06617 | -0.00781 |
| 9 | exhaustive_selection | 1 | paired | -0.04580 | -0.03833 |
| 9 | forward_selection | 1 | paired | -0.04580 | -0.03833 |
| 9 | learned_weights | 1 | paired | -0.03502 | -0.00710 |
| 9 | stacking | 1 | paired | -0.00243 | +0.00071 |
| 9 | threshold | 1 | paired | -0.02816 | -0.00071 |
| 9 | top_k | 1 | paired | -0.04580 | -0.03833 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01458 | -0.00331 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04423 | -0.02697 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04785 | -0.03123 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04729 | -0.00923 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04169 | -0.03336 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04785 | -0.03123 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04336 | -0.01159 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07339 | -0.05299 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04169 | -0.03336 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12835 | -0.02318 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08917 | -0.01774 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04169 | -0.03336 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04897 | -0.02531 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3491 | 0.0357 | – | – | – |
| 2 | – | – | 0.0225 | 0.0225 | – | – | – |
| 3 | – | – | 0.0164 | 0.0204 | – | – | – |
| 4 | – | – | 0.9373 | – | backward_elimination 0.0469, best_party 0.0163, cost_aware 0.0162, diversity_selection 0.0508, dynamic_selection 0.0776, equal_weights 0.0738, exhaustive_selection 0.0713, forward_selection 0.0185, learned_weights 0.0874, stacking 0.0706, threshold 0.0493, top_k 0.0452 | – | – |
| 5 | – | – | 0.0292 | 0.0244 | – | – | – |
| 6 | – | – | 1.0234 | – | backward_elimination 0.0206, best_party 0.0200, cost_aware 0.0207, diversity_selection 0.0347, dynamic_selection 0.0708, equal_weights 0.0719, exhaustive_selection 0.0175, forward_selection 0.0177, learned_weights 0.0732, stacking 0.0729, threshold 0.0550, top_k 0.0173 | – | – |
| 7 | – | – | 0.3731 | 0.0287 | – | – | – |
| 8 | – | – | 0.2621 | 0.0235 | – | – | – |
| 9 | – | – | 1.2625 | – | backward_elimination 0.0126, best_party 0.0118, cost_aware 0.0118, diversity_selection 0.0117, dynamic_selection 0.0676, equal_weights 0.0743, exhaustive_selection 0.0136, forward_selection 0.0132, learned_weights 0.0780, stacking 0.0789, threshold 0.0787, top_k 0.0217 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
