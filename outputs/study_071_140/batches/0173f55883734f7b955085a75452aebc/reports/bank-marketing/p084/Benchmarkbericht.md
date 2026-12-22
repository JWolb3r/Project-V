# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 2 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 2 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 2 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 2 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 2 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 2 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51562 | 0.88632 |
| 2 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62322 | 0.88942 |
| 2 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54981 | 0.89052 |
| 2 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 3 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46926 | 0.88090 |
| 4 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46991 | 0.88311 |
| 5 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47088 | 0.88322 |
| 5 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59403 | 0.89074 |
| 5 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62296 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.61065 | 0.89097 |
| 6 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59905 | 0.89119 |
| 7 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 8 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59000 | 0.88765 |
| 8 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59000 | 0.88765 |
| 8 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59000 | 0.88765 |
| 8 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59000 | 0.88765 |
| 8 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59000 | 0.88765 |
| 8 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59000 | 0.88765 |
| 8 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55814 | 0.88975 |
| 8 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.63438 | 0.89262 |
| 8 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56479 | 0.89108 |
| 8 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.59000 | 0.88765 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.02081 | -0.00343 |
| 2 | best_party | 9 | paired | -0.02081 | -0.00343 |
| 2 | cost_aware | 9 | paired | -0.02081 | -0.00343 |
| 2 | diversity_selection | 9 | paired | -0.02081 | -0.00343 |
| 2 | dynamic_selection | 9 | paired | -0.15093 | -0.01161 |
| 2 | equal_weights | 9 | paired | -0.15093 | -0.01161 |
| 2 | exhaustive_selection | 9 | paired | -0.02081 | -0.00343 |
| 2 | forward_selection | 9 | paired | -0.02081 | -0.00343 |
| 2 | learned_weights | 9 | paired | -0.10424 | -0.00829 |
| 2 | stacking | 9 | paired | +0.00336 | -0.00520 |
| 2 | threshold | 9 | paired | -0.07005 | -0.00409 |
| 2 | top_k | 9 | paired | -0.02081 | -0.00343 |
| 3 | – | 1 | paired | -0.13863 | -0.01128 |
| 4 | – | 7 | paired | -0.13156 | -0.00752 |
| 5 | backward_elimination | 7 | paired | +0.01016 | +0.00044 |
| 5 | best_party | 7 | paired | +0.01016 | +0.00044 |
| 5 | cost_aware | 7 | paired | +0.01016 | +0.00044 |
| 5 | diversity_selection | 7 | paired | +0.01016 | +0.00044 |
| 5 | dynamic_selection | 7 | paired | -0.13058 | -0.00741 |
| 5 | equal_weights | 7 | paired | -0.12961 | -0.00730 |
| 5 | exhaustive_selection | 7 | paired | +0.01016 | +0.00044 |
| 5 | forward_selection | 7 | paired | +0.01016 | +0.00044 |
| 5 | learned_weights | 7 | paired | -0.00646 | +0.00022 |
| 5 | stacking | 7 | paired | +0.02247 | +0.00100 |
| 5 | threshold | 7 | paired | +0.01016 | +0.00044 |
| 5 | top_k | 7 | paired | +0.01016 | +0.00044 |
| 6 | – | 9 | paired | -0.02081 | -0.00343 |
| 8 | backward_elimination | 1 | paired | -0.01789 | -0.00453 |
| 8 | best_party | 1 | paired | -0.01789 | -0.00453 |
| 8 | cost_aware | 1 | paired | -0.01789 | -0.00453 |
| 8 | diversity_selection | 1 | paired | -0.01789 | -0.00453 |
| 8 | dynamic_selection | 1 | paired | -0.13896 | -0.00918 |
| 8 | equal_weights | 1 | paired | -0.13896 | -0.00918 |
| 8 | exhaustive_selection | 1 | paired | -0.01789 | -0.00453 |
| 8 | forward_selection | 1 | paired | -0.01789 | -0.00453 |
| 8 | learned_weights | 1 | paired | -0.04975 | -0.00243 |
| 8 | stacking | 1 | paired | +0.02649 | +0.00044 |
| 8 | threshold | 1 | paired | -0.04310 | -0.00111 |
| 8 | top_k | 1 | paired | -0.01789 | -0.00453 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | -0.00251 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | -0.00251 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09700 | -0.00741 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03433 | -0.00159 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05349 | -0.00350 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | -0.00251 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | -0.00251 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14016 | -0.00940 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | -0.00251 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13983 | -0.00936 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | -0.00251 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01744 | -0.00125 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00951 | -0.00251 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0485 | 0.0668 | – | – | – |
| 2 | – | – | 3.0855 | – | backward_elimination 0.0232, best_party 0.0226, cost_aware 0.0225, diversity_selection 0.0225, dynamic_selection 0.2021, equal_weights 0.2013, exhaustive_selection 0.0225, forward_selection 0.0220, learned_weights 0.2020, stacking 0.1961, threshold 0.0573, top_k 0.0213 | – | – |
| 3 | – | – | 0.0171 | 0.0490 | – | – | – |
| 4 | – | – | 0.0104 | 0.0430 | – | – | – |
| 5 | – | – | 3.1336 | – | backward_elimination 0.0349, best_party 0.0360, cost_aware 0.0361, diversity_selection 0.0365, dynamic_selection 0.2083, equal_weights 0.2116, exhaustive_selection 0.0364, forward_selection 0.0348, learned_weights 0.2131, stacking 0.2109, threshold 0.0350, top_k 0.0347 | – | – |
| 6 | – | – | 0.0253 | 0.0262 | – | – | – |
| 7 | – | – | 0.9980 | 0.0615 | – | – | – |
| 8 | – | – | 3.1246 | – | backward_elimination 0.0459, best_party 0.0462, cost_aware 0.0464, diversity_selection 0.0458, dynamic_selection 0.2124, equal_weights 0.2033, exhaustive_selection 0.0462, forward_selection 0.0458, learned_weights 0.2036, stacking 0.2060, threshold 0.0696, top_k 0.0469 | – | – |
| 9 | – | – | 1.0250 | 0.0625 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
