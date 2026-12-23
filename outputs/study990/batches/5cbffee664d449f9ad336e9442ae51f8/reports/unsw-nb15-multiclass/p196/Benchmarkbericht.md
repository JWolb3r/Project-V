# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35232 | 0.69034 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37109 | 0.70989 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41837 | 0.72943 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39143 | 0.73806 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 2 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40955 | 0.71941 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40955 | 0.71941 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40955 | 0.71941 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39268 | 0.72447 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35810 | 0.71227 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38671 | 0.72593 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40955 | 0.71941 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40955 | 0.71941 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40902 | 0.72900 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38382 | 0.73890 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39268 | 0.72447 |
| 3 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40955 | 0.71941 |
| 4 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 5 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41723 | 0.72333 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38987 | 0.71298 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41569 | 0.71903 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38987 | 0.71298 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38987 | 0.71298 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34450 | 0.69134 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38092 | 0.71260 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38987 | 0.71298 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38987 | 0.71298 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39983 | 0.72065 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40814 | 0.73688 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38092 | 0.71260 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39297 | 0.71100 |
| 7 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41569 | 0.71903 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37803 | 0.71153 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.02594 | +0.00453 |
| 2 | best_party | 1 | paired | +0.02594 | +0.00453 |
| 2 | cost_aware | 1 | paired | +0.02594 | +0.00453 |
| 2 | diversity_selection | 1 | paired | +0.02594 | +0.00453 |
| 2 | dynamic_selection | 1 | paired | -0.03897 | -0.02846 |
| 2 | equal_weights | 1 | paired | -0.02020 | -0.00891 |
| 2 | exhaustive_selection | 1 | paired | +0.02594 | +0.00453 |
| 2 | forward_selection | 1 | paired | +0.02594 | +0.00453 |
| 2 | learned_weights | 1 | paired | +0.02708 | +0.01063 |
| 2 | stacking | 1 | paired | +0.00013 | +0.01927 |
| 2 | threshold | 1 | paired | +0.02594 | +0.00453 |
| 2 | top_k | 1 | paired | +0.02594 | +0.00453 |
| 3 | backward_elimination | 8 | paired | +0.02500 | +0.00115 |
| 3 | best_party | 8 | paired | +0.02500 | +0.00115 |
| 3 | cost_aware | 8 | paired | +0.02500 | +0.00115 |
| 3 | diversity_selection | 8 | paired | +0.00813 | +0.00621 |
| 3 | dynamic_selection | 8 | paired | -0.02646 | -0.00599 |
| 3 | equal_weights | 8 | paired | +0.00216 | +0.00767 |
| 3 | exhaustive_selection | 8 | paired | +0.02500 | +0.00115 |
| 3 | forward_selection | 8 | paired | +0.02500 | +0.00115 |
| 3 | learned_weights | 8 | paired | +0.02447 | +0.01073 |
| 3 | stacking | 8 | paired | -0.00073 | +0.02063 |
| 3 | threshold | 8 | paired | +0.00813 | +0.00621 |
| 3 | top_k | 8 | paired | +0.02500 | +0.00115 |
| 5 | – | 1 | paired | +0.02594 | +0.00453 |
| 6 | backward_elimination | 4 | paired | +0.00320 | -0.00586 |
| 6 | best_party | 4 | paired | +0.02902 | +0.00020 |
| 6 | cost_aware | 4 | paired | +0.00320 | -0.00586 |
| 6 | diversity_selection | 4 | paired | +0.00320 | -0.00586 |
| 6 | dynamic_selection | 4 | paired | -0.04217 | -0.02749 |
| 6 | equal_weights | 4 | paired | -0.00575 | -0.00623 |
| 6 | exhaustive_selection | 4 | paired | +0.00320 | -0.00586 |
| 6 | forward_selection | 4 | paired | +0.00320 | -0.00586 |
| 6 | learned_weights | 4 | paired | +0.01316 | +0.00181 |
| 6 | stacking | 4 | paired | +0.02147 | +0.01804 |
| 6 | threshold | 4 | paired | -0.00575 | -0.00623 |
| 6 | top_k | 4 | paired | +0.00630 | -0.00784 |
| 7 | – | 4 | paired | +0.02902 | +0.00020 |
| 9 | – | 8 | paired | -0.00652 | -0.00673 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02665 | +0.00196 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01805 | -0.00006 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03587 | -0.02065 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01805 | -0.00006 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02157 | +0.00773 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00696 | +0.01931 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00944 | +0.00150 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01805 | -0.00006 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01242 | +0.00163 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00793 | -0.00249 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01805 | -0.00006 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01908 | -0.00072 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01615 | -0.00067 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7427 | 206.5809 | – | – | – |
| 2 | – | – | 1.3924 | – | backward_elimination 178.0390, best_party 169.7478, cost_aware 163.8659, diversity_selection 155.7204, dynamic_selection 265.4379, equal_weights 198.7341, exhaustive_selection 128.9439, forward_selection 158.0788, learned_weights 260.4166, stacking 272.7471, threshold 164.1748, top_k 161.5214 | 24043520 | – |
| 3 | – | – | 1.6174 | – | backward_elimination 158.1980, best_party 151.9160, cost_aware 152.7626, diversity_selection 208.2340, dynamic_selection 266.7279, equal_weights 260.9070, exhaustive_selection 153.6581, forward_selection 150.5925, learned_weights 201.6058, stacking 198.7062, threshold 197.2739, top_k 145.5983 | 25272320 | – |
| 4 | – | – | 0.6874 | 216.9587 | – | – | – |
| 5 | – | – | 0.3353 | 166.6622 | – | 3231744 | – |
| 6 | – | – | 1.5143 | – | backward_elimination 178.4871, best_party 124.0549, cost_aware 166.8001, diversity_selection 160.8674, dynamic_selection 201.6186, equal_weights 184.5543, exhaustive_selection 123.9731, forward_selection 99.3292, learned_weights 120.2700, stacking 129.9462, threshold 113.6302, top_k 92.3941 | 27193344 | – |
| 7 | – | – | 0.4775 | 172.1597 | – | 3952640 | – |
| 8 | – | – | 0.8181 | 204.4968 | – | – | – |
| 9 | – | – | 0.1242 | 52.1104 | – | 3297280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
