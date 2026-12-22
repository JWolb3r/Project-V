# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43346 | 0.74896 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.46462 | 0.75662 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50083 | 0.75719 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.45833 | 0.76590 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50746 | 0.76221 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50746 | 0.76221 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50746 | 0.76221 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50746 | 0.76221 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49487 | 0.75764 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51054 | 0.76511 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50746 | 0.76221 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50746 | 0.76221 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51195 | 0.76303 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48156 | 0.77448 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51054 | 0.76511 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50746 | 0.76221 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50243 | 0.76600 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48802 | 0.75687 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50403 | 0.76349 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50060 | 0.75934 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47163 | 0.76621 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 6 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49899 | 0.75856 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50030 | 0.75711 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.02023 | -0.00379 |
| 1 | best_party | 2 | paired | -0.02023 | -0.00379 |
| 1 | cost_aware | 2 | paired | -0.02023 | -0.00379 |
| 1 | diversity_selection | 2 | paired | -0.02023 | -0.00379 |
| 1 | dynamic_selection | 2 | paired | -0.08706 | -0.01194 |
| 1 | equal_weights | 2 | paired | -0.05590 | -0.00428 |
| 1 | exhaustive_selection | 2 | paired | -0.02023 | -0.00379 |
| 1 | forward_selection | 2 | paired | -0.02023 | -0.00379 |
| 1 | learned_weights | 2 | paired | -0.01969 | -0.00371 |
| 1 | stacking | 2 | paired | -0.06219 | +0.00500 |
| 1 | threshold | 2 | paired | -0.02023 | -0.00379 |
| 1 | top_k | 2 | paired | -0.02023 | -0.00379 |
| 3 | backward_elimination | 7 | paired | -0.01390 | +0.00095 |
| 3 | best_party | 7 | paired | -0.01390 | +0.00095 |
| 3 | cost_aware | 7 | paired | -0.01390 | +0.00095 |
| 3 | diversity_selection | 7 | paired | -0.01390 | +0.00095 |
| 3 | dynamic_selection | 7 | paired | -0.02649 | -0.00362 |
| 3 | equal_weights | 7 | paired | -0.01081 | +0.00385 |
| 3 | exhaustive_selection | 7 | paired | -0.01390 | +0.00095 |
| 3 | forward_selection | 7 | paired | -0.01390 | +0.00095 |
| 3 | learned_weights | 7 | paired | -0.00940 | +0.00177 |
| 3 | stacking | 7 | paired | -0.03979 | +0.01322 |
| 3 | threshold | 7 | paired | -0.01081 | +0.00385 |
| 3 | top_k | 7 | paired | -0.01390 | +0.00095 |
| 4 | – | 7 | paired | -0.01892 | +0.00474 |
| 5 | backward_elimination | 8 | paired | -0.01618 | -0.00351 |
| 5 | best_party | 8 | paired | -0.01618 | -0.00351 |
| 5 | cost_aware | 8 | paired | -0.01618 | -0.00351 |
| 5 | diversity_selection | 8 | paired | -0.01618 | -0.00351 |
| 5 | dynamic_selection | 8 | paired | -0.02715 | -0.00519 |
| 5 | equal_weights | 8 | paired | -0.01114 | +0.00143 |
| 5 | exhaustive_selection | 8 | paired | -0.01618 | -0.00351 |
| 5 | forward_selection | 8 | paired | -0.01618 | -0.00351 |
| 5 | learned_weights | 8 | paired | -0.01457 | -0.00273 |
| 5 | stacking | 8 | paired | -0.04354 | +0.00415 |
| 5 | threshold | 8 | paired | -0.01618 | -0.00351 |
| 5 | top_k | 8 | paired | -0.01618 | -0.00351 |
| 6 | – | 8 | paired | -0.01618 | -0.00351 |
| 9 | – | 2 | paired | -0.02023 | -0.00379 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01677 | -0.00211 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01455 | -0.00155 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01844 | -0.00085 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01677 | -0.00211 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04851 | +0.00746 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02595 | +0.00033 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01677 | -0.00211 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01677 | -0.00211 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01677 | -0.00211 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01677 | -0.00211 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04690 | -0.00692 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01677 | -0.00211 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01574 | -0.00115 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.1596 | – | backward_elimination 1.9285, best_party 1.7161, cost_aware 1.7257, diversity_selection 1.6936, dynamic_selection 3.4198, equal_weights 3.3798, exhaustive_selection 1.7178, forward_selection 1.7258, learned_weights 3.5001, stacking 3.5413, threshold 1.8388, top_k 1.8093 | – | – |
| 2 | – | – | 19.0559 | 1.9955 | – | – | – |
| 3 | – | – | 19.4195 | – | backward_elimination 1.7064, best_party 1.6727, cost_aware 1.6371, diversity_selection 1.6735, dynamic_selection 3.5954, equal_weights 3.6645, exhaustive_selection 1.7438, forward_selection 1.7715, learned_weights 3.5795, stacking 3.5442, threshold 3.4308, top_k 1.7430 | – | – |
| 4 | – | – | 0.0188 | 1.8162 | – | – | – |
| 5 | – | – | 20.9014 | – | backward_elimination 1.8195, best_party 1.8207, cost_aware 1.8118, diversity_selection 1.8781, dynamic_selection 3.6374, equal_weights 3.5490, exhaustive_selection 1.8864, forward_selection 1.8983, learned_weights 3.6094, stacking 3.5829, threshold 1.9072, top_k 1.8838 | – | – |
| 6 | – | – | 0.0207 | 1.8692 | – | – | – |
| 7 | – | – | 19.0621 | 2.0608 | – | – | – |
| 8 | – | – | 18.6254 | 1.9814 | – | – | – |
| 9 | – | – | 0.0227 | 1.9025 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
