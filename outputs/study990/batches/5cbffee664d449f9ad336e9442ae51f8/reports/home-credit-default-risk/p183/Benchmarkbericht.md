# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49741 | 0.91321 |
| 2 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 3 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49617 | 0.91350 |
| 3 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49617 | 0.91350 |
| 3 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49617 | 0.91350 |
| 3 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49617 | 0.91350 |
| 3 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47978 | 0.91929 |
| 3 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48015 | 0.91921 |
| 3 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49617 | 0.91350 |
| 3 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49617 | 0.91350 |
| 3 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48263 | 0.91885 |
| 3 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48015 | 0.91921 |
| 3 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49617 | 0.91350 |
| 4 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49839 | 0.91277 |
| 4 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49839 | 0.91277 |
| 4 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49839 | 0.91277 |
| 4 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49839 | 0.91277 |
| 4 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 4 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91930 |
| 4 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49839 | 0.91277 |
| 4 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49839 | 0.91277 |
| 4 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48478 | 0.91883 |
| 4 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91930 |
| 4 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49839 | 0.91277 |
| 5 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49488 | 0.91409 |
| 6 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50082 | 0.91383 |
| 7 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49629 | 0.91374 |
| 7 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49629 | 0.91374 |
| 7 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49629 | 0.91374 |
| 7 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49629 | 0.91374 |
| 7 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48037 | 0.91926 |
| 7 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48073 | 0.91913 |
| 7 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49629 | 0.91374 |
| 7 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49629 | 0.91374 |
| 7 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48401 | 0.91887 |
| 7 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48073 | 0.91913 |
| 7 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49629 | 0.91374 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00086 | +0.00000 |
| 3 | backward_elimination | 2 | paired | -0.00210 | +0.00029 |
| 3 | best_party | 2 | paired | -0.00210 | +0.00029 |
| 3 | cost_aware | 2 | paired | -0.00210 | +0.00029 |
| 3 | diversity_selection | 2 | paired | -0.00210 | +0.00029 |
| 3 | dynamic_selection | 2 | paired | -0.01849 | +0.00608 |
| 3 | equal_weights | 2 | paired | -0.01812 | +0.00600 |
| 3 | exhaustive_selection | 2 | paired | -0.00210 | +0.00029 |
| 3 | forward_selection | 2 | paired | -0.00210 | +0.00029 |
| 3 | learned_weights | 2 | paired | -0.01564 | +0.00564 |
| 3 | stacking | 2 | paired | -0.01930 | +0.00606 |
| 3 | threshold | 2 | paired | -0.01812 | +0.00600 |
| 3 | top_k | 2 | paired | -0.00210 | +0.00029 |
| 4 | backward_elimination | 8 | paired | -0.00251 | -0.00057 |
| 4 | best_party | 8 | paired | -0.00251 | -0.00057 |
| 4 | cost_aware | 8 | paired | -0.00251 | -0.00057 |
| 4 | diversity_selection | 8 | paired | -0.00251 | -0.00057 |
| 4 | dynamic_selection | 8 | paired | -0.02153 | +0.00592 |
| 4 | equal_weights | 8 | paired | -0.02052 | +0.00597 |
| 4 | exhaustive_selection | 8 | paired | -0.00251 | -0.00057 |
| 4 | forward_selection | 8 | paired | -0.00251 | -0.00057 |
| 4 | learned_weights | 8 | paired | -0.01612 | +0.00550 |
| 4 | stacking | 8 | paired | -0.02193 | +0.00593 |
| 4 | threshold | 8 | paired | -0.02052 | +0.00597 |
| 4 | top_k | 8 | paired | -0.00251 | -0.00057 |
| 5 | – | 8 | paired | -0.00602 | +0.00075 |
| 6 | – | 9 | paired | +0.00139 | +0.00037 |
| 7 | backward_elimination | 9 | paired | -0.00313 | +0.00029 |
| 7 | best_party | 9 | paired | -0.00313 | +0.00029 |
| 7 | cost_aware | 9 | paired | -0.00313 | +0.00029 |
| 7 | diversity_selection | 9 | paired | -0.00313 | +0.00029 |
| 7 | dynamic_selection | 9 | paired | -0.01906 | +0.00580 |
| 7 | equal_weights | 9 | paired | -0.01869 | +0.00567 |
| 7 | exhaustive_selection | 9 | paired | -0.00313 | +0.00029 |
| 7 | forward_selection | 9 | paired | -0.00313 | +0.00029 |
| 7 | learned_weights | 9 | paired | -0.01542 | +0.00541 |
| 7 | stacking | 9 | paired | -0.02045 | +0.00582 |
| 7 | threshold | 9 | paired | -0.01869 | +0.00567 |
| 7 | top_k | 9 | paired | -0.00313 | +0.00029 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00258 | +0.00001 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01573 | +0.00552 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00258 | +0.00001 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00258 | +0.00001 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00258 | +0.00001 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01911 | +0.00588 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02056 | +0.00594 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01969 | +0.00593 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00258 | +0.00001 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00258 | +0.00001 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00183 | +0.00037 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01911 | +0.00588 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00258 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9350 | 151.1904 | – | 7847936 | – |
| 2 | – | – | 5.2173 | 255.6885 | – | – | – |
| 3 | – | – | 4.2592 | – | backward_elimination 140.8439, best_party 147.8715, cost_aware 148.0829, diversity_selection 150.1331, dynamic_selection 301.8408, equal_weights 312.0172, exhaustive_selection 153.6847, forward_selection 147.5428, learned_weights 299.9288, stacking 295.0218, threshold 296.9282, top_k 141.3804 | 35835904 | – |
| 4 | – | – | 4.0986 | – | backward_elimination 155.0822, best_party 133.8386, cost_aware 143.7745, diversity_selection 144.1325, dynamic_selection 309.5322, equal_weights 308.9844, exhaustive_selection 146.1765, forward_selection 150.4230, learned_weights 297.6744, stacking 287.4869, threshold 284.6715, top_k 149.5707 | 34148352 | – |
| 5 | – | – | 0.9144 | 145.6997 | – | 8314880 | – |
| 6 | – | – | 0.8835 | 147.6425 | – | 8163328 | – |
| 7 | – | – | 6.2502 | – | backward_elimination 136.6737, best_party 145.9204, cost_aware 147.6351, diversity_selection 145.4276, dynamic_selection 293.9931, equal_weights 302.0977, exhaustive_selection 138.7852, forward_selection 145.8271, learned_weights 296.6443, stacking 288.8208, threshold 306.9743, top_k 147.3952 | 18505728 | – |
| 8 | – | – | 6.3240 | 253.4750 | – | – | – |
| 9 | – | – | 4.0581 | 266.1888 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
