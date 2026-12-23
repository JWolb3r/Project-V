# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83130 | 0.98762 |
| 4 | scania-aps-failure | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80202 | 0.98631 |
| 4 | scania-aps-failure | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83130 | 0.98762 |
| 4 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83297 | 0.98769 |
| 4 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.86321 | 0.98906 |
| 4 | scania-aps-failure | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83130 | 0.98762 |
| 4 | scania-aps-failure | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82620 | 0.98681 |
| 6 | scania-aps-failure | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81954 | 0.98644 |
| 7 | scania-aps-failure | knn | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84103 | 0.98794 |
| 7 | scania-aps-failure | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83747 | 0.98738 |
| 7 | scania-aps-failure | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83747 | 0.98738 |
| 7 | scania-aps-failure | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83747 | 0.98738 |
| 7 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80971 | 0.98650 |
| 7 | scania-aps-failure | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84103 | 0.98794 |
| 7 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84103 | 0.98794 |
| 7 | scania-aps-failure | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83747 | 0.98738 |
| 7 | scania-aps-failure | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84103 | 0.98794 |
| 7 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85352 | 0.98838 |
| 7 | scania-aps-failure | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84103 | 0.98794 |
| 7 | scania-aps-failure | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84103 | 0.98794 |
| 8 | scania-aps-failure | knn | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83929 | 0.98825 |
| 8 | scania-aps-failure | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82451 | 0.98694 |
| 8 | scania-aps-failure | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82451 | 0.98694 |
| 8 | scania-aps-failure | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82451 | 0.98694 |
| 8 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80974 | 0.98694 |
| 8 | scania-aps-failure | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83929 | 0.98825 |
| 8 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83929 | 0.98825 |
| 8 | scania-aps-failure | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82451 | 0.98694 |
| 8 | scania-aps-failure | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83929 | 0.98825 |
| 8 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85810 | 0.98887 |
| 8 | scania-aps-failure | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83929 | 0.98825 |
| 8 | scania-aps-failure | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83929 | 0.98825 |
| 9 | scania-aps-failure | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84367 | 0.98806 |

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
| 5 | – | 1 | paired | -0.00593 | -0.00019 |
| 6 | – | 3 | paired | -0.01328 | -0.00094 |
| 7 | backward_elimination | 1 | paired | +0.00890 | +0.00094 |
| 7 | best_party | 1 | paired | +0.00535 | +0.00038 |
| 7 | cost_aware | 1 | paired | +0.00535 | +0.00038 |
| 7 | diversity_selection | 1 | paired | +0.00535 | +0.00038 |
| 7 | dynamic_selection | 1 | paired | -0.02242 | -0.00050 |
| 7 | equal_weights | 1 | paired | +0.00890 | +0.00094 |
| 7 | exhaustive_selection | 1 | paired | +0.00890 | +0.00094 |
| 7 | forward_selection | 1 | paired | +0.00535 | +0.00038 |
| 7 | learned_weights | 1 | paired | +0.00890 | +0.00094 |
| 7 | stacking | 1 | paired | +0.02139 | +0.00138 |
| 7 | threshold | 1 | paired | +0.00890 | +0.00094 |
| 7 | top_k | 1 | paired | +0.00890 | +0.00094 |
| 8 | backward_elimination | 2 | paired | +0.00359 | +0.00050 |
| 8 | best_party | 2 | paired | -0.01118 | -0.00081 |
| 8 | cost_aware | 2 | paired | -0.01118 | -0.00081 |
| 8 | diversity_selection | 2 | paired | -0.01118 | -0.00081 |
| 8 | dynamic_selection | 2 | paired | -0.02596 | -0.00081 |
| 8 | equal_weights | 2 | paired | +0.00359 | +0.00050 |
| 8 | exhaustive_selection | 2 | paired | +0.00359 | +0.00050 |
| 8 | forward_selection | 2 | paired | -0.01118 | -0.00081 |
| 8 | learned_weights | 2 | paired | +0.00359 | +0.00050 |
| 8 | stacking | 2 | paired | +0.02241 | +0.00112 |
| 8 | threshold | 2 | paired | +0.00359 | +0.00050 |
| 8 | top_k | 2 | paired | +0.00359 | +0.00050 |
| 9 | – | 2 | paired | +0.00797 | +0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00421 | +0.00058 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02473 | +0.00140 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00374 | -0.00027 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02639 | -0.00079 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00366 | +0.00056 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00366 | +0.00056 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00324 | +0.00040 |
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00324 | +0.00040 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00287 | -0.00023 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00366 | +0.00056 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8227 | 11.8857 | – | – | – |
| 2 | – | – | 1.0656 | 12.4611 | – | – | – |
| 3 | – | – | 1.2501 | 13.1288 | – | – | – |
| 4 | – | – | 2.4179 | – | backward_elimination 15.2171, best_party 4.8451, cost_aware 5.2659, diversity_selection 6.1035, dynamic_selection 20.9774, equal_weights 18.4542, exhaustive_selection 6.9540, forward_selection 6.0606, learned_weights 17.7609, stacking 18.3759, threshold 17.5554, top_k 6.8749 | 22470656 | – |
| 5 | – | – | 0.2031 | 7.0878 | – | 3715072 | – |
| 6 | – | – | 0.2230 | 6.5011 | – | 3923968 | – |
| 7 | – | – | 1.9309 | – | backward_elimination 14.9207, best_party 6.1014, cost_aware 7.0434, diversity_selection 4.9737, dynamic_selection 17.3094, equal_weights 17.7143, exhaustive_selection 18.2655, forward_selection 5.4421, learned_weights 15.1601, stacking 19.8193, threshold 17.9164, top_k 17.2472 | 23437312 | – |
| 8 | – | – | 2.5494 | – | backward_elimination 15.5437, best_party 6.6864, cost_aware 5.8193, diversity_selection 5.6248, dynamic_selection 17.5981, equal_weights 14.3858, exhaustive_selection 18.8788, forward_selection 5.8365, learned_weights 20.0969, stacking 16.8926, threshold 16.2191, top_k 19.2682 | 24002560 | – |
| 9 | – | – | 0.2021 | 4.6868 | – | 3698688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
