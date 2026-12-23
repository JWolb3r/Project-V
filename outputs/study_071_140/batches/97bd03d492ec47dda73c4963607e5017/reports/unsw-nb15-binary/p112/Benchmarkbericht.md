# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80444 | 0.81466 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82929 | 0.84170 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80444 | 0.81466 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80444 | 0.81466 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79803 | 0.80769 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77515 | 0.78328 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80444 | 0.81466 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80444 | 0.81466 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81425 | 0.82464 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81969 | 0.83059 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78142 | 0.78979 |
| 3 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79288 | 0.80199 |
| 4 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80502 | 0.82194 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80730 | 0.82495 |
| 7 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68504 | 0.71897 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82047 | 0.83470 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75515 | 0.76634 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81716 | 0.82788 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81716 | 0.82788 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82435 | 0.83572 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77651 | 0.78435 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81716 | 0.82788 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81716 | 0.82788 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75751 | 0.76846 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83662 | 0.85183 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80887 | 0.81899 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80887 | 0.81899 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78970 | 0.79943 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75800 | 0.76462 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78970 | 0.79943 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79645 | 0.80734 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78889 | 0.79815 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77857 | 0.78705 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78970 | 0.79943 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78970 | 0.79943 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78697 | 0.79574 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80993 | 0.82130 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77856 | 0.78695 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78821 | 0.79734 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 5 | paired | -0.06140 | -0.06048 |
| 3 | best_party | 5 | paired | -0.03655 | -0.03344 |
| 3 | cost_aware | 5 | paired | -0.06140 | -0.06048 |
| 3 | diversity_selection | 5 | paired | -0.06140 | -0.06048 |
| 3 | dynamic_selection | 5 | paired | -0.06781 | -0.06745 |
| 3 | equal_weights | 5 | paired | -0.09069 | -0.09186 |
| 3 | exhaustive_selection | 5 | paired | -0.06140 | -0.06048 |
| 3 | forward_selection | 5 | paired | -0.06140 | -0.06048 |
| 3 | learned_weights | 5 | paired | -0.05159 | -0.05050 |
| 3 | stacking | 5 | paired | -0.04615 | -0.04455 |
| 3 | threshold | 5 | paired | -0.08442 | -0.08535 |
| 3 | top_k | 5 | paired | -0.07296 | -0.07315 |
| 4 | – | 2 | paired | -0.06099 | -0.05326 |
| 6 | – | 1 | paired | -0.05888 | -0.05044 |
| 7 | – | 5 | paired | -0.18080 | -0.15617 |
| 8 | backward_elimination | 1 | paired | -0.04571 | -0.04069 |
| 8 | best_party | 1 | paired | -0.11103 | -0.10905 |
| 8 | cost_aware | 1 | paired | -0.04902 | -0.04751 |
| 8 | diversity_selection | 1 | paired | -0.04902 | -0.04751 |
| 8 | dynamic_selection | 1 | paired | -0.04183 | -0.03967 |
| 8 | equal_weights | 1 | paired | -0.08967 | -0.09104 |
| 8 | exhaustive_selection | 1 | paired | -0.04902 | -0.04751 |
| 8 | forward_selection | 1 | paired | -0.04902 | -0.04751 |
| 8 | learned_weights | 1 | paired | -0.10867 | -0.10693 |
| 8 | stacking | 1 | paired | -0.02956 | -0.02357 |
| 8 | threshold | 1 | paired | -0.05730 | -0.05640 |
| 8 | top_k | 1 | paired | -0.05730 | -0.05640 |
| 9 | backward_elimination | 2 | paired | -0.07631 | -0.07577 |
| 9 | best_party | 2 | paired | -0.10801 | -0.11057 |
| 9 | cost_aware | 2 | paired | -0.07631 | -0.07577 |
| 9 | diversity_selection | 2 | paired | -0.06956 | -0.06785 |
| 9 | dynamic_selection | 2 | paired | -0.07712 | -0.07704 |
| 9 | equal_weights | 2 | paired | -0.08744 | -0.08814 |
| 9 | exhaustive_selection | 2 | paired | -0.07631 | -0.07577 |
| 9 | forward_selection | 2 | paired | -0.07631 | -0.07577 |
| 9 | learned_weights | 2 | paired | -0.07904 | -0.07946 |
| 9 | stacking | 2 | paired | -0.05608 | -0.05389 |
| 9 | threshold | 2 | paired | -0.08744 | -0.08825 |
| 9 | top_k | 2 | paired | -0.07780 | -0.07785 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07639 | -0.07666 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08520 | -0.08435 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06935 | -0.06913 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08927 | -0.09035 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07977 | -0.07896 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06114 | -0.05898 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06224 | -0.06125 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06226 | -0.06139 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06224 | -0.06125 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04393 | -0.04067 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05999 | -0.05861 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06224 | -0.06125 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10022 | -0.08662 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3179 | 0.5518 | – | – | – |
| 2 | – | – | 5.3048 | 0.3956 | – | – | – |
| 3 | – | – | 2.2138 | – | backward_elimination 0.3993, best_party 0.2179, cost_aware 0.3918, diversity_selection 0.3322, dynamic_selection 0.6794, equal_weights 0.6181, exhaustive_selection 0.3130, forward_selection 0.3312, learned_weights 0.7483, stacking 0.7265, threshold 0.6056, top_k 0.5225 | – | – |
| 4 | – | – | 0.0111 | 0.1426 | – | – | – |
| 5 | – | – | 16.3696 | 0.5388 | – | – | – |
| 6 | – | – | 0.0074 | 0.1223 | – | – | – |
| 7 | – | – | 0.0083 | 0.1255 | – | – | – |
| 8 | – | – | 2.0183 | – | backward_elimination 0.3579, best_party 0.1063, cost_aware 0.2460, diversity_selection 0.2471, dynamic_selection 0.7613, equal_weights 0.7965, exhaustive_selection 0.2839, forward_selection 0.2525, learned_weights 0.7133, stacking 0.7196, threshold 0.4496, top_k 0.5250 | – | – |
| 9 | – | – | 2.1874 | – | backward_elimination 0.5900, best_party 0.3211, cost_aware 0.3502, diversity_selection 0.4384, dynamic_selection 0.7019, equal_weights 0.7981, exhaustive_selection 0.4071, forward_selection 0.4190, learned_weights 0.7769, stacking 0.7991, threshold 0.6150, top_k 0.5308 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
