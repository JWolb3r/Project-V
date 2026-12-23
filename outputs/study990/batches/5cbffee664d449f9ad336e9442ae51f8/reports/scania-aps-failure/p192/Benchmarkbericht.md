# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83130 | 0.98762 |
| 4 | scania-aps-failure | knn | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80202 | 0.98631 |
| 4 | scania-aps-failure | knn | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83130 | 0.98762 |
| 4 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83297 | 0.98769 |
| 4 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86321 | 0.98906 |
| 4 | scania-aps-failure | knn | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83130 | 0.98762 |
| 4 | scania-aps-failure | knn | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | knn | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83929 | 0.98825 |
| 5 | scania-aps-failure | knn | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82451 | 0.98694 |
| 5 | scania-aps-failure | knn | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82451 | 0.98694 |
| 5 | scania-aps-failure | knn | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82451 | 0.98694 |
| 5 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80974 | 0.98694 |
| 5 | scania-aps-failure | knn | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83929 | 0.98825 |
| 5 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83929 | 0.98825 |
| 5 | scania-aps-failure | knn | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82451 | 0.98694 |
| 5 | scania-aps-failure | knn | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83929 | 0.98825 |
| 5 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85810 | 0.98887 |
| 5 | scania-aps-failure | knn | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83929 | 0.98825 |
| 5 | scania-aps-failure | knn | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83929 | 0.98825 |
| 6 | scania-aps-failure | knn | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84367 | 0.98806 |
| 7 | scania-aps-failure | knn | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.81954 | 0.98644 |
| 8 | scania-aps-failure | knn | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84103 | 0.98794 |
| 8 | scania-aps-failure | knn | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83747 | 0.98738 |
| 8 | scania-aps-failure | knn | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83747 | 0.98738 |
| 8 | scania-aps-failure | knn | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83747 | 0.98738 |
| 8 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80971 | 0.98650 |
| 8 | scania-aps-failure | knn | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84103 | 0.98794 |
| 8 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84103 | 0.98794 |
| 8 | scania-aps-failure | knn | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83747 | 0.98738 |
| 8 | scania-aps-failure | knn | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84103 | 0.98794 |
| 8 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85352 | 0.98838 |
| 8 | scania-aps-failure | knn | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84103 | 0.98794 |
| 8 | scania-aps-failure | knn | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84103 | 0.98794 |
| 9 | scania-aps-failure | knn | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82620 | 0.98681 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | backward_elimination | 3 | paired | -0.00153 | +0.00025 |
| 4 | best_party | 3 | paired | -0.00277 | -0.00025 |
| 4 | cost_aware | 3 | paired | -0.00277 | -0.00025 |
| 4 | diversity_selection | 3 | paired | -0.00277 | -0.00025 |
| 4 | dynamic_selection | 3 | paired | -0.03080 | -0.00106 |
| 4 | equal_weights | 3 | paired | -0.00153 | +0.00025 |
| 4 | exhaustive_selection | 3 | paired | -0.00277 | -0.00025 |
| 4 | forward_selection | 3 | paired | -0.00277 | -0.00025 |
| 4 | learned_weights | 3 | paired | +0.00015 | +0.00031 |
| 4 | stacking | 3 | paired | +0.03039 | +0.00169 |
| 4 | threshold | 3 | paired | -0.00153 | +0.00025 |
| 4 | top_k | 3 | paired | -0.00277 | -0.00025 |
| 5 | backward_elimination | 2 | paired | +0.00359 | +0.00050 |
| 5 | best_party | 2 | paired | -0.01118 | -0.00081 |
| 5 | cost_aware | 2 | paired | -0.01118 | -0.00081 |
| 5 | diversity_selection | 2 | paired | -0.01118 | -0.00081 |
| 5 | dynamic_selection | 2 | paired | -0.02596 | -0.00081 |
| 5 | equal_weights | 2 | paired | +0.00359 | +0.00050 |
| 5 | exhaustive_selection | 2 | paired | +0.00359 | +0.00050 |
| 5 | forward_selection | 2 | paired | -0.01118 | -0.00081 |
| 5 | learned_weights | 2 | paired | +0.00359 | +0.00050 |
| 5 | stacking | 2 | paired | +0.02241 | +0.00112 |
| 5 | threshold | 2 | paired | +0.00359 | +0.00050 |
| 5 | top_k | 2 | paired | +0.00359 | +0.00050 |
| 6 | – | 2 | paired | +0.00797 | +0.00031 |
| 7 | – | 3 | paired | -0.01328 | -0.00094 |
| 8 | backward_elimination | 1 | paired | +0.00890 | +0.00094 |
| 8 | best_party | 1 | paired | +0.00535 | +0.00038 |
| 8 | cost_aware | 1 | paired | +0.00535 | +0.00038 |
| 8 | diversity_selection | 1 | paired | +0.00535 | +0.00038 |
| 8 | dynamic_selection | 1 | paired | -0.02242 | -0.00050 |
| 8 | equal_weights | 1 | paired | +0.00890 | +0.00094 |
| 8 | exhaustive_selection | 1 | paired | +0.00890 | +0.00094 |
| 8 | forward_selection | 1 | paired | +0.00535 | +0.00038 |
| 8 | learned_weights | 1 | paired | +0.00890 | +0.00094 |
| 8 | stacking | 1 | paired | +0.02139 | +0.00138 |
| 8 | threshold | 1 | paired | +0.00890 | +0.00094 |
| 8 | top_k | 1 | paired | +0.00890 | +0.00094 |
| 9 | – | 1 | paired | -0.00593 | -0.00019 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00421 | +0.00058 |
| knn | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00366 | +0.00056 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00324 | +0.00040 |
| knn | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02639 | -0.00079 |
| knn | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00366 | +0.00056 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00374 | -0.00027 |
| knn | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00324 | +0.00040 |
| knn | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02473 | +0.00140 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00366 | +0.00056 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5992 | 10.9867 | – | – | – |
| 2 | – | – | 1.5250 | 12.3568 | – | – | – |
| 3 | – | – | 1.2697 | 14.5652 | – | – | – |
| 4 | – | – | 2.9664 | – | backward_elimination 13.7119, best_party 4.3836, cost_aware 4.0880, diversity_selection 4.4316, dynamic_selection 16.4180, equal_weights 15.3773, exhaustive_selection 4.7440, forward_selection 4.5229, learned_weights 17.7073, stacking 18.0655, threshold 15.7583, top_k 4.6101 | 23031808 | – |
| 5 | – | – | 2.8629 | – | backward_elimination 14.7978, best_party 4.1725, cost_aware 4.8390, diversity_selection 5.5889, dynamic_selection 14.4950, equal_weights 16.0247, exhaustive_selection 16.5843, forward_selection 6.4770, learned_weights 16.7326, stacking 15.7406, threshold 18.6404, top_k 19.0324 | 22892544 | – |
| 6 | – | – | 0.3001 | 7.0715 | – | 4206592 | – |
| 7 | – | – | 0.2907 | 7.2915 | – | 4448256 | – |
| 8 | – | – | 3.7269 | – | backward_elimination 21.0555, best_party 5.2040, cost_aware 5.3870, diversity_selection 5.5654, dynamic_selection 17.4641, equal_weights 20.7775, exhaustive_selection 15.9721, forward_selection 4.8927, learned_weights 17.3505, stacking 18.6144, threshold 18.2981, top_k 11.2778 | 23277568 | – |
| 9 | – | – | 0.3157 | 6.0301 | – | 4476928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
