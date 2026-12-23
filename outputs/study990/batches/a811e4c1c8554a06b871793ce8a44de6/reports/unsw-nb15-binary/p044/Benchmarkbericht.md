# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76564 | 0.79714 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48680 | 0.64903 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76564 | 0.79714 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76564 | 0.79714 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51136 | 0.60514 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48007 | 0.48734 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76564 | 0.79714 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76564 | 0.79714 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76411 | 0.78663 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.78106 | 0.80566 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46536 | 0.47899 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48680 | 0.64903 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29062 | 0.33899 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70454 | 0.70850 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77677 | 0.82833 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77215 | 0.78194 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.76746 | 0.77614 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73404 | 0.73885 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70454 | 0.70850 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.70960 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64640 | 0.64833 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64640 | 0.64833 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.70960 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69999 | 0.70575 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.70960 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.70960 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.70960 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70695 | 0.71060 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70743 | 0.71114 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64640 | 0.64833 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.70960 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64640 | 0.64833 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.14391 | +0.17532 |
| 1 | best_party | 9 | paired | -0.13493 | +0.02722 |
| 1 | cost_aware | 9 | paired | +0.14391 | +0.17532 |
| 1 | diversity_selection | 9 | paired | +0.14391 | +0.17532 |
| 1 | dynamic_selection | 9 | paired | -0.11037 | -0.01668 |
| 1 | equal_weights | 9 | paired | -0.14166 | -0.13448 |
| 1 | exhaustive_selection | 9 | paired | +0.14391 | +0.17532 |
| 1 | forward_selection | 9 | paired | +0.14391 | +0.17532 |
| 1 | learned_weights | 9 | paired | +0.14238 | +0.16482 |
| 1 | stacking | 9 | paired | +0.15933 | +0.18385 |
| 1 | threshold | 9 | paired | -0.15637 | -0.14282 |
| 1 | top_k | 9 | paired | -0.13493 | +0.02722 |
| 3 | – | 9 | paired | -0.33111 | -0.28283 |
| 4 | backward_elimination | 2 | paired | +0.11198 | +0.11670 |
| 4 | best_party | 2 | paired | +0.08248 | +0.08636 |
| 4 | cost_aware | 2 | paired | +0.11198 | +0.11670 |
| 4 | diversity_selection | 2 | paired | +0.11198 | +0.11670 |
| 4 | dynamic_selection | 2 | paired | +0.15471 | +0.20619 |
| 4 | equal_weights | 2 | paired | +0.11198 | +0.11670 |
| 4 | exhaustive_selection | 2 | paired | +0.11198 | +0.11670 |
| 4 | forward_selection | 2 | paired | +0.11198 | +0.11670 |
| 4 | learned_weights | 2 | paired | +0.15009 | +0.15980 |
| 4 | stacking | 2 | paired | +0.14540 | +0.15400 |
| 4 | threshold | 2 | paired | +0.11198 | +0.11670 |
| 4 | top_k | 2 | paired | +0.11198 | +0.11670 |
| 5 | – | 2 | paired | +0.08248 | +0.08636 |
| 6 | backward_elimination | 8 | paired | +0.08458 | +0.08780 |
| 6 | best_party | 8 | paired | +0.02468 | +0.02653 |
| 6 | cost_aware | 8 | paired | +0.02468 | +0.02653 |
| 6 | diversity_selection | 8 | paired | +0.08458 | +0.08780 |
| 6 | dynamic_selection | 8 | paired | +0.07827 | +0.08395 |
| 6 | equal_weights | 8 | paired | +0.08458 | +0.08780 |
| 6 | exhaustive_selection | 8 | paired | +0.08458 | +0.08780 |
| 6 | forward_selection | 8 | paired | +0.08458 | +0.08780 |
| 6 | learned_weights | 8 | paired | +0.08523 | +0.08880 |
| 6 | stacking | 8 | paired | +0.08572 | +0.08934 |
| 6 | threshold | 8 | paired | +0.02468 | +0.02653 |
| 6 | top_k | 8 | paired | +0.08458 | +0.08780 |
| 7 | – | 8 | paired | +0.02468 | +0.02653 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00926 | +0.04670 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09352 | +0.10618 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02054 | +0.07724 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11349 | +0.12661 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04087 | +0.09116 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00657 | +0.00013 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11349 | +0.12661 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11349 | +0.12661 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11349 | +0.12661 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13015 | +0.14239 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07465 | -0.05665 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01830 | +0.02334 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12590 | +0.13781 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0113 | – | backward_elimination 0.9506, best_party 0.4376, cost_aware 1.1136, diversity_selection 1.0147, dynamic_selection 3.0192, equal_weights 3.7941, exhaustive_selection 1.0880, forward_selection 1.2849, learned_weights 3.7434, stacking 3.3954, threshold 3.2366, top_k 0.4462 | 25501696 | – |
| 2 | – | – | 1.0332 | 3.2982 | – | – | – |
| 3 | – | – | 0.0528 | 0.8024 | – | 3813376 | – |
| 4 | – | – | 1.0713 | – | backward_elimination 3.3948, best_party 0.6343, cost_aware 3.7923, diversity_selection 3.1627, dynamic_selection 3.3911, equal_weights 3.4308, exhaustive_selection 2.8850, forward_selection 3.0748, learned_weights 3.3430, stacking 3.0640, threshold 3.2116, top_k 3.2949 | 25423872 | – |
| 5 | – | – | 0.0397 | 0.7429 | – | 2695168 | – |
| 6 | – | – | 0.9958 | – | backward_elimination 3.8138, best_party 0.4446, cost_aware 0.4393, diversity_selection 3.6904, dynamic_selection 3.4648, equal_weights 3.5099, exhaustive_selection 3.5255, forward_selection 3.9018, learned_weights 3.5119, stacking 4.2148, threshold 0.4273, top_k 3.2663 | 25112576 | – |
| 7 | – | – | 0.0359 | 0.6192 | – | 5251072 | – |
| 8 | – | – | 1.0706 | 3.3256 | – | – | – |
| 9 | – | – | 1.0209 | 3.1896 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
