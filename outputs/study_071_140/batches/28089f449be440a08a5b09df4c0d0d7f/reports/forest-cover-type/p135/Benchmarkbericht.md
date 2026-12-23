# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48676 | 0.61019 |
| 3 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 4 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38951 | 0.59516 |
| 5 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61717 | 0.75403 |
| 5 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59520 | 0.74042 |
| 5 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61717 | 0.75403 |
| 5 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61717 | 0.75403 |
| 5 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60472 | 0.76036 |
| 5 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57838 | 0.75124 |
| 5 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61717 | 0.75403 |
| 5 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61717 | 0.75403 |
| 5 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.74156 |
| 5 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69925 | 0.77082 |
| 5 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59520 | 0.74042 |
| 5 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61717 | 0.75403 |
| 6 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 7 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59463 | 0.75754 |
| 7 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58679 | 0.73919 |
| 7 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58679 | 0.73919 |
| 7 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59463 | 0.75754 |
| 7 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59659 | 0.76217 |
| 7 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57890 | 0.75322 |
| 7 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59463 | 0.75754 |
| 7 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59463 | 0.75754 |
| 7 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59130 | 0.74194 |
| 7 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70628 | 0.77460 |
| 7 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58679 | 0.73919 |
| 7 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59463 | 0.75754 |
| 8 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41081 | 0.60374 |
| 9 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64655 | 0.77123 |
| 9 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62188 | 0.76103 |
| 9 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64655 | 0.77123 |
| 9 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64655 | 0.77123 |
| 9 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64444 | 0.77275 |
| 9 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58999 | 0.75473 |
| 9 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64655 | 0.77123 |
| 9 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64655 | 0.77123 |
| 9 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62188 | 0.76103 |
| 9 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71472 | 0.78074 |
| 9 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62188 | 0.76103 |
| 9 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64655 | 0.77123 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.26580 | -0.19823 |
| 4 | – | 6 | paired | -0.36132 | -0.21592 |
| 5 | backward_elimination | 1 | paired | -0.13068 | -0.05870 |
| 5 | best_party | 1 | paired | -0.15266 | -0.07231 |
| 5 | cost_aware | 1 | paired | -0.13068 | -0.05870 |
| 5 | diversity_selection | 1 | paired | -0.13068 | -0.05870 |
| 5 | dynamic_selection | 1 | paired | -0.14314 | -0.05237 |
| 5 | equal_weights | 1 | paired | -0.16948 | -0.06150 |
| 5 | exhaustive_selection | 1 | paired | -0.13068 | -0.05870 |
| 5 | forward_selection | 1 | paired | -0.13068 | -0.05870 |
| 5 | learned_weights | 1 | paired | -0.15088 | -0.07118 |
| 5 | stacking | 1 | paired | -0.04861 | -0.04191 |
| 5 | threshold | 1 | paired | -0.15266 | -0.07231 |
| 5 | top_k | 1 | paired | -0.13068 | -0.05870 |
| 7 | backward_elimination | 6 | paired | -0.15621 | -0.05354 |
| 7 | best_party | 6 | paired | -0.16405 | -0.07189 |
| 7 | cost_aware | 6 | paired | -0.16405 | -0.07189 |
| 7 | diversity_selection | 6 | paired | -0.15621 | -0.05354 |
| 7 | dynamic_selection | 6 | paired | -0.15425 | -0.04891 |
| 7 | equal_weights | 6 | paired | -0.17194 | -0.05786 |
| 7 | exhaustive_selection | 6 | paired | -0.15621 | -0.05354 |
| 7 | forward_selection | 6 | paired | -0.15621 | -0.05354 |
| 7 | learned_weights | 6 | paired | -0.15954 | -0.06914 |
| 7 | stacking | 6 | paired | -0.04456 | -0.03648 |
| 7 | threshold | 6 | paired | -0.16405 | -0.07189 |
| 7 | top_k | 6 | paired | -0.15621 | -0.05354 |
| 8 | – | 1 | paired | -0.33705 | -0.20900 |
| 9 | backward_elimination | 3 | paired | -0.10601 | -0.03719 |
| 9 | best_party | 3 | paired | -0.13069 | -0.04739 |
| 9 | cost_aware | 3 | paired | -0.10601 | -0.03719 |
| 9 | diversity_selection | 3 | paired | -0.10601 | -0.03719 |
| 9 | dynamic_selection | 3 | paired | -0.10813 | -0.03567 |
| 9 | equal_weights | 3 | paired | -0.16258 | -0.05369 |
| 9 | exhaustive_selection | 3 | paired | -0.10601 | -0.03719 |
| 9 | forward_selection | 3 | paired | -0.10601 | -0.03719 |
| 9 | learned_weights | 3 | paired | -0.13069 | -0.04739 |
| 9 | stacking | 3 | paired | -0.03785 | -0.02768 |
| 9 | threshold | 3 | paired | -0.13069 | -0.04739 |
| 9 | top_k | 3 | paired | -0.10601 | -0.03719 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14704 | -0.06257 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13517 | -0.04565 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04367 | -0.03536 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16800 | -0.05768 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14913 | -0.06387 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.32139 | -0.20772 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13358 | -0.05593 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14913 | -0.06387 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13097 | -0.04981 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.5401 | 0.6521 | – | – | – |
| 2 | – | – | 0.0322 | 0.5779 | – | – | – |
| 3 | – | – | 13.0185 | 0.6274 | – | – | – |
| 4 | – | – | 0.0320 | 0.5663 | – | – | – |
| 5 | – | – | 19.2906 | – | backward_elimination 1.0792, best_party 0.5411, cost_aware 1.0358, diversity_selection 1.0795, dynamic_selection 1.6162, equal_weights 1.5959, exhaustive_selection 1.0330, forward_selection 1.0125, learned_weights 1.5270, stacking 1.5320, threshold 0.5337, top_k 1.0100 | – | – |
| 6 | – | – | 13.5456 | 0.6656 | – | – | – |
| 7 | – | – | 18.0183 | – | backward_elimination 1.0435, best_party 0.5177, cost_aware 0.5182, diversity_selection 1.0313, dynamic_selection 1.5333, equal_weights 1.4934, exhaustive_selection 1.0097, forward_selection 1.0259, learned_weights 1.4889, stacking 1.5378, threshold 0.5200, top_k 1.0328 | – | – |
| 8 | – | – | 0.0379 | 0.5730 | – | – | – |
| 9 | – | – | 18.8954 | – | backward_elimination 1.0206, best_party 0.5242, cost_aware 1.0196, diversity_selection 1.0174, dynamic_selection 1.5351, equal_weights 1.5169, exhaustive_selection 1.0206, forward_selection 1.0126, learned_weights 1.5078, stacking 1.5264, threshold 0.5291, top_k 1.0195 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
