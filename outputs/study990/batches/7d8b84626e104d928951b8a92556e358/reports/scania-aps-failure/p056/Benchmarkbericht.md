# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79001 | 0.97188 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77508 | 0.96988 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77508 | 0.96988 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79001 | 0.97188 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79593 | 0.97531 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78679 | 0.97075 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79001 | 0.97188 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79001 | 0.97188 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78832 | 0.97150 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78679 | 0.97075 |
| 1 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79001 | 0.97188 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78782 | 0.97213 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79271 | 0.97325 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79271 | 0.97325 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78782 | 0.97213 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79312 | 0.97531 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78062 | 0.96975 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78782 | 0.97213 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78782 | 0.97213 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79047 | 0.97237 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78062 | 0.96975 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78782 | 0.97213 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.75936 | 0.96506 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77508 | 0.96988 |
| 7 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78656 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77014 | 0.96900 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77014 | 0.96900 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78656 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80066 | 0.97675 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78415 | 0.97056 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78656 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78656 | 0.97144 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78337 | 0.97131 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78415 | 0.97056 |
| 8 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78656 | 0.97144 |
| 9 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77014 | 0.96900 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.02842 | +0.00800 |
| 1 | best_party | 7 | paired | +0.01348 | +0.00600 |
| 1 | cost_aware | 7 | paired | +0.01348 | +0.00600 |
| 1 | diversity_selection | 7 | paired | +0.02842 | +0.00800 |
| 1 | dynamic_selection | 7 | paired | +0.03434 | +0.01144 |
| 1 | equal_weights | 7 | paired | +0.02520 | +0.00687 |
| 1 | exhaustive_selection | 7 | paired | +0.02842 | +0.00800 |
| 1 | forward_selection | 7 | paired | +0.02842 | +0.00800 |
| 1 | learned_weights | 7 | paired | +0.02672 | +0.00762 |
| 1 | stacking | 7 | paired | -0.26753 | +0.01269 |
| 1 | threshold | 7 | paired | +0.02520 | +0.00687 |
| 1 | top_k | 7 | paired | +0.02842 | +0.00800 |
| 2 | backward_elimination | 3 | paired | +0.02530 | +0.00800 |
| 2 | best_party | 3 | paired | +0.03018 | +0.00912 |
| 2 | cost_aware | 3 | paired | +0.03018 | +0.00912 |
| 2 | diversity_selection | 3 | paired | +0.02530 | +0.00800 |
| 2 | dynamic_selection | 3 | paired | +0.03060 | +0.01119 |
| 2 | equal_weights | 3 | paired | +0.01809 | +0.00562 |
| 2 | exhaustive_selection | 3 | paired | +0.02530 | +0.00800 |
| 2 | forward_selection | 3 | paired | +0.02530 | +0.00800 |
| 2 | learned_weights | 3 | paired | +0.02794 | +0.00825 |
| 2 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 2 | threshold | 3 | paired | +0.01809 | +0.00562 |
| 2 | top_k | 3 | paired | +0.02530 | +0.00800 |
| 4 | – | 3 | paired | -0.00317 | +0.00094 |
| 6 | – | 7 | paired | +0.01348 | +0.00600 |
| 8 | backward_elimination | 5 | paired | +0.01920 | +0.00594 |
| 8 | best_party | 5 | paired | +0.00278 | +0.00350 |
| 8 | cost_aware | 5 | paired | +0.00278 | +0.00350 |
| 8 | diversity_selection | 5 | paired | +0.01920 | +0.00594 |
| 8 | dynamic_selection | 5 | paired | +0.03329 | +0.01125 |
| 8 | equal_weights | 5 | paired | +0.01678 | +0.00506 |
| 8 | exhaustive_selection | 5 | paired | +0.01920 | +0.00594 |
| 8 | forward_selection | 5 | paired | +0.01920 | +0.00594 |
| 8 | learned_weights | 5 | paired | +0.01600 | +0.00581 |
| 8 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 8 | threshold | 5 | paired | +0.01678 | +0.00506 |
| 8 | top_k | 5 | paired | +0.01920 | +0.00594 |
| 9 | – | 5 | paired | +0.00278 | +0.00350 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00437 | +0.00348 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03274 | +0.01129 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02002 | +0.00585 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02355 | +0.00723 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02002 | +0.00585 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01548 | +0.00621 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01548 | +0.00621 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02430 | +0.00731 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9762 | – | backward_elimination 0.2702, best_party 0.0902, cost_aware 0.1057, diversity_selection 0.3421, dynamic_selection 0.5245, equal_weights 0.4970, exhaustive_selection 0.3595, forward_selection 0.2092, learned_weights 0.3699, stacking 0.5115, threshold 0.2943, top_k 0.2095 | 23752704 | – |
| 2 | – | – | 1.1229 | – | backward_elimination 0.1228, best_party 0.0729, cost_aware 0.0842, diversity_selection 0.1544, dynamic_selection 0.4050, equal_weights 0.3842, exhaustive_selection 0.1183, forward_selection 0.1445, learned_weights 0.3101, stacking 0.3963, threshold 0.3727, top_k 0.1696 | 24322048 | – |
| 3 | – | – | 1.6306 | 0.3579 | – | – | – |
| 4 | – | – | 0.0391 | 0.1389 | – | 4505600 | – |
| 5 | – | – | 1.5058 | 0.3254 | – | – | – |
| 6 | – | – | 0.0329 | 0.1175 | – | 5623808 | – |
| 7 | – | – | 1.7922 | 0.3361 | – | – | – |
| 8 | – | – | 1.0622 | – | backward_elimination 0.1584, best_party 0.0633, cost_aware 0.0661, diversity_selection 0.1354, dynamic_selection 0.3554, equal_weights 0.3744, exhaustive_selection 0.1861, forward_selection 0.1570, learned_weights 0.3664, stacking 0.3710, threshold 0.4008, top_k 0.1254 | 23797760 | – |
| 9 | – | – | 0.0315 | 0.1292 | – | 5447680 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
