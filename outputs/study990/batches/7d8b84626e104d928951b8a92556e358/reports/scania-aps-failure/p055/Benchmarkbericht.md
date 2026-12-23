# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.75936 | 0.96506 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77014 | 0.96900 |
| 4 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77508 | 0.96988 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78656 | 0.97144 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77014 | 0.96900 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77014 | 0.96900 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78656 | 0.97144 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80066 | 0.97675 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78415 | 0.97056 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78656 | 0.97144 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78656 | 0.97144 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78337 | 0.97131 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78415 | 0.97056 |
| 6 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78656 | 0.97144 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78782 | 0.97213 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79271 | 0.97325 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79271 | 0.97325 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78782 | 0.97213 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79312 | 0.97531 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78062 | 0.96975 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78782 | 0.97213 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78782 | 0.97213 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79047 | 0.97237 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78062 | 0.96975 |
| 7 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78782 | 0.97213 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79001 | 0.97188 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77508 | 0.96988 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77508 | 0.96988 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79001 | 0.97188 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79593 | 0.97531 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78679 | 0.97075 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79001 | 0.97188 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79001 | 0.97188 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78832 | 0.97150 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78679 | 0.97075 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79001 | 0.97188 |
| 9 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00317 | +0.00094 |
| 3 | – | 5 | paired | +0.00278 | +0.00350 |
| 4 | – | 9 | paired | +0.01348 | +0.00600 |
| 6 | backward_elimination | 5 | paired | +0.01920 | +0.00594 |
| 6 | best_party | 5 | paired | +0.00278 | +0.00350 |
| 6 | cost_aware | 5 | paired | +0.00278 | +0.00350 |
| 6 | diversity_selection | 5 | paired | +0.01920 | +0.00594 |
| 6 | dynamic_selection | 5 | paired | +0.03329 | +0.01125 |
| 6 | equal_weights | 5 | paired | +0.01678 | +0.00506 |
| 6 | exhaustive_selection | 5 | paired | +0.01920 | +0.00594 |
| 6 | forward_selection | 5 | paired | +0.01920 | +0.00594 |
| 6 | learned_weights | 5 | paired | +0.01600 | +0.00581 |
| 6 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 6 | threshold | 5 | paired | +0.01678 | +0.00506 |
| 6 | top_k | 5 | paired | +0.01920 | +0.00594 |
| 7 | backward_elimination | 2 | paired | +0.02530 | +0.00800 |
| 7 | best_party | 2 | paired | +0.03018 | +0.00912 |
| 7 | cost_aware | 2 | paired | +0.03018 | +0.00912 |
| 7 | diversity_selection | 2 | paired | +0.02530 | +0.00800 |
| 7 | dynamic_selection | 2 | paired | +0.03060 | +0.01119 |
| 7 | equal_weights | 2 | paired | +0.01809 | +0.00562 |
| 7 | exhaustive_selection | 2 | paired | +0.02530 | +0.00800 |
| 7 | forward_selection | 2 | paired | +0.02530 | +0.00800 |
| 7 | learned_weights | 2 | paired | +0.02794 | +0.00825 |
| 7 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 7 | threshold | 2 | paired | +0.01809 | +0.00562 |
| 7 | top_k | 2 | paired | +0.02530 | +0.00800 |
| 8 | backward_elimination | 9 | paired | +0.02842 | +0.00800 |
| 8 | best_party | 9 | paired | +0.01348 | +0.00600 |
| 8 | cost_aware | 9 | paired | +0.01348 | +0.00600 |
| 8 | diversity_selection | 9 | paired | +0.02842 | +0.00800 |
| 8 | dynamic_selection | 9 | paired | +0.03434 | +0.01144 |
| 8 | equal_weights | 9 | paired | +0.02520 | +0.00687 |
| 8 | exhaustive_selection | 9 | paired | +0.02842 | +0.00800 |
| 8 | forward_selection | 9 | paired | +0.02842 | +0.00800 |
| 8 | learned_weights | 9 | paired | +0.02672 | +0.00762 |
| 8 | stacking | 9 | paired | -0.26753 | +0.01269 |
| 8 | threshold | 9 | paired | +0.02520 | +0.00687 |
| 8 | top_k | 9 | paired | +0.02842 | +0.00800 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01548 | +0.00621 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01548 | +0.00621 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00437 | +0.00348 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03274 | +0.01129 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02002 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02002 | +0.00585 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02355 | +0.00723 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0443 | 0.2003 | – | 4734976 | – |
| 2 | – | – | 1.6060 | 0.3848 | – | – | – |
| 3 | – | – | 0.0426 | 0.1624 | – | 4825088 | – |
| 4 | – | – | 0.0485 | 0.1305 | – | 5001216 | – |
| 5 | – | – | 1.4217 | 0.3231 | – | – | – |
| 6 | – | – | 1.6097 | – | backward_elimination 0.2718, best_party 0.0860, cost_aware 0.0936, diversity_selection 0.1835, dynamic_selection 0.3298, equal_weights 0.4285, exhaustive_selection 0.1405, forward_selection 0.1128, learned_weights 0.4164, stacking 0.3317, threshold 0.3091, top_k 0.1208 | 23900160 | – |
| 7 | – | – | 1.2715 | – | backward_elimination 0.1559, best_party 0.1469, cost_aware 0.0734, diversity_selection 0.1428, dynamic_selection 0.3358, equal_weights 0.3344, exhaustive_selection 0.1069, forward_selection 0.1265, learned_weights 0.3230, stacking 0.3794, threshold 0.3295, top_k 0.1403 | 24698880 | – |
| 8 | – | – | 1.1998 | – | backward_elimination 0.2077, best_party 0.0865, cost_aware 0.0895, diversity_selection 0.2735, dynamic_selection 0.3110, equal_weights 0.4129, exhaustive_selection 0.3429, forward_selection 0.2998, learned_weights 0.3583, stacking 0.3651, threshold 0.4232, top_k 0.1722 | 23724032 | – |
| 9 | – | – | 2.0142 | 0.4497 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
