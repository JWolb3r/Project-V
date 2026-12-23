# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64293 | 0.88522 |
| 2 | bank-marketing | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64293 | 0.88522 |
| 2 | bank-marketing | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64293 | 0.88522 |
| 2 | bank-marketing | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64293 | 0.88522 |
| 2 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64293 | 0.88522 |
| 2 | bank-marketing | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64293 | 0.88522 |
| 2 | bank-marketing | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54902 | 0.88964 |
| 2 | bank-marketing | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62788 | 0.89085 |
| 2 | bank-marketing | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.55787 | 0.89019 |
| 2 | bank-marketing | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64293 | 0.88522 |
| 3 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 4 | bank-marketing | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56691 | 0.88345 |
| 4 | bank-marketing | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56691 | 0.88345 |
| 4 | bank-marketing | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56691 | 0.88345 |
| 4 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56691 | 0.88345 |
| 4 | bank-marketing | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56691 | 0.88345 |
| 4 | bank-marketing | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52963 | 0.88444 |
| 4 | bank-marketing | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56691 | 0.88345 |
| 4 | bank-marketing | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.56691 | 0.88345 |
| 5 | bank-marketing | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52802 | 0.88732 |
| 8 | bank-marketing | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.60839 | 0.88864 |
| 8 | bank-marketing | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 8 | bank-marketing | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.62203 | 0.89273 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.00000 | +0.00000 |
| 2 | backward_elimination | 3 | paired | +0.00527 | +0.00708 |
| 2 | best_party | 3 | paired | +0.00527 | +0.00708 |
| 2 | cost_aware | 3 | paired | +0.00527 | +0.00708 |
| 2 | diversity_selection | 3 | paired | +0.00527 | +0.00708 |
| 2 | dynamic_selection | 3 | paired | -0.16873 | +0.00487 |
| 2 | equal_weights | 3 | paired | -0.16873 | +0.00487 |
| 2 | exhaustive_selection | 3 | paired | +0.00527 | +0.00708 |
| 2 | forward_selection | 3 | paired | +0.00527 | +0.00708 |
| 2 | learned_weights | 3 | paired | -0.08864 | +0.01150 |
| 2 | stacking | 3 | paired | -0.00978 | +0.01272 |
| 2 | threshold | 3 | paired | -0.07979 | +0.01205 |
| 2 | top_k | 3 | paired | +0.00527 | +0.00708 |
| 4 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 4 | best_party | 6 | paired | +0.09797 | +0.00044 |
| 4 | cost_aware | 6 | paired | +0.09797 | +0.00044 |
| 4 | diversity_selection | 6 | paired | +0.09797 | +0.00044 |
| 4 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 6 | paired | +0.09797 | +0.00044 |
| 4 | forward_selection | 6 | paired | +0.09797 | +0.00044 |
| 4 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 6 | paired | +0.06070 | +0.00144 |
| 4 | threshold | 6 | paired | +0.09797 | +0.00044 |
| 4 | top_k | 6 | paired | +0.09797 | +0.00044 |
| 5 | – | 3 | paired | -0.16873 | +0.00487 |
| 7 | – | 9 | paired | -0.01182 | +0.01581 |
| 8 | backward_elimination | 9 | paired | -0.01182 | +0.01581 |
| 8 | best_party | 9 | paired | -0.01182 | +0.01581 |
| 8 | cost_aware | 9 | paired | -0.01182 | +0.01581 |
| 8 | diversity_selection | 9 | paired | -0.01182 | +0.01581 |
| 8 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 8 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 8 | exhaustive_selection | 9 | paired | -0.01182 | +0.01581 |
| 8 | forward_selection | 9 | paired | -0.01182 | +0.01581 |
| 8 | learned_weights | 9 | paired | -0.10583 | +0.01039 |
| 8 | stacking | 9 | paired | -0.02546 | +0.01172 |
| 8 | threshold | 9 | paired | -0.01182 | +0.01581 |
| 8 | top_k | 9 | paired | -0.01182 | +0.01581 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03047 | +0.00778 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03047 | +0.00778 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00212 | +0.00944 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00218 | +0.00763 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03047 | +0.00778 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03047 | +0.00778 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03047 | +0.00778 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06482 | +0.00730 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00848 | +0.00863 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06018 | +0.00689 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03047 | +0.00778 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0151 | 0.0345 | – | 569344 | – |
| 2 | – | – | 84.5892 | – | backward_elimination 0.0208, best_party 0.0261, cost_aware 0.0177, diversity_selection 0.0300, dynamic_selection 0.0787, equal_weights 0.1035, exhaustive_selection 0.0180, forward_selection 0.0286, learned_weights 0.1213, stacking 0.1058, threshold 0.0442, top_k 0.0271 | 5378048 | – |
| 3 | – | – | 29.3936 | 0.0619 | – | – | – |
| 4 | – | – | 29.1919 | – | backward_elimination 0.0306, best_party 0.0257, cost_aware 0.0185, diversity_selection 0.0225, dynamic_selection 0.1322, equal_weights 0.1115, exhaustive_selection 0.0212, forward_selection 0.0129, learned_weights 0.1119, stacking 0.1220, threshold 0.0193, top_k 0.0225 | 5648384 | – |
| 5 | – | – | 0.0186 | 0.0287 | – | 569344 | – |
| 6 | – | – | 0.3503 | 0.0690 | – | – | – |
| 7 | – | – | 0.0152 | 0.0314 | – | 155648 | – |
| 8 | – | – | 60.7205 | – | backward_elimination 0.0195, best_party 0.0145, cost_aware 0.0186, diversity_selection 0.0181, dynamic_selection 0.1042, equal_weights 0.1059, exhaustive_selection 0.0219, forward_selection 0.0218, learned_weights 0.1446, stacking 0.1268, threshold 0.0231, top_k 0.0224 | 5398528 | – |
| 9 | – | – | 26.5453 | 0.0705 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
