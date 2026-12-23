# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85083 | 0.86130 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83223 | 0.84128 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83223 | 0.84128 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83223 | 0.84128 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84216 | 0.85069 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85123 | 0.86044 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88187 | 0.89082 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83223 | 0.84128 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83223 | 0.84128 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83947 | 0.84858 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85219 | 0.86148 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88187 | 0.89082 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83223 | 0.84128 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86496 | 0.87390 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86396 | 0.87344 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86396 | 0.87344 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86496 | 0.87390 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89240 | 0.90232 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88285 | 0.89201 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86496 | 0.87390 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86496 | 0.87390 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88481 | 0.89406 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89005 | 0.89951 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88285 | 0.89201 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86496 | 0.87390 |
| 5 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83223 | 0.84128 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87856 | 0.88758 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85460 | 0.86437 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85460 | 0.86437 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87856 | 0.88758 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88763 | 0.89701 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87856 | 0.88758 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87856 | 0.88758 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87856 | 0.88758 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86779 | 0.87691 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88523 | 0.89440 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87856 | 0.88758 |
| 6 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87856 | 0.88758 |
| 7 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85460 | 0.86437 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01483 | -0.01347 |
| 3 | backward_elimination | 2 | paired | -0.03287 | -0.03294 |
| 3 | best_party | 2 | paired | -0.03287 | -0.03294 |
| 3 | cost_aware | 2 | paired | -0.03287 | -0.03294 |
| 3 | diversity_selection | 2 | paired | -0.02294 | -0.02353 |
| 3 | dynamic_selection | 2 | paired | -0.01387 | -0.01377 |
| 3 | equal_weights | 2 | paired | +0.01677 | +0.01661 |
| 3 | exhaustive_selection | 2 | paired | -0.03287 | -0.03294 |
| 3 | forward_selection | 2 | paired | -0.03287 | -0.03294 |
| 3 | learned_weights | 2 | paired | -0.02563 | -0.02563 |
| 3 | stacking | 2 | paired | -0.01291 | -0.01274 |
| 3 | threshold | 2 | paired | +0.01677 | +0.01661 |
| 3 | top_k | 2 | paired | -0.03287 | -0.03294 |
| 4 | backward_elimination | 7 | paired | -0.00070 | -0.00088 |
| 4 | best_party | 7 | paired | -0.00170 | -0.00133 |
| 4 | cost_aware | 7 | paired | -0.00170 | -0.00133 |
| 4 | diversity_selection | 7 | paired | -0.00070 | -0.00088 |
| 4 | dynamic_selection | 7 | paired | +0.02674 | +0.02755 |
| 4 | equal_weights | 7 | paired | +0.01719 | +0.01723 |
| 4 | exhaustive_selection | 7 | paired | -0.00070 | -0.00088 |
| 4 | forward_selection | 7 | paired | -0.00070 | -0.00088 |
| 4 | learned_weights | 7 | paired | +0.01915 | +0.01929 |
| 4 | stacking | 7 | paired | +0.02439 | +0.02473 |
| 4 | threshold | 7 | paired | +0.01719 | +0.01723 |
| 4 | top_k | 7 | paired | -0.00070 | -0.00088 |
| 5 | – | 2 | paired | -0.03287 | -0.03294 |
| 6 | backward_elimination | 8 | paired | +0.01267 | +0.01259 |
| 6 | best_party | 8 | paired | -0.01129 | -0.01061 |
| 6 | cost_aware | 8 | paired | -0.01129 | -0.01061 |
| 6 | diversity_selection | 8 | paired | +0.01267 | +0.01259 |
| 6 | dynamic_selection | 8 | paired | +0.02174 | +0.02203 |
| 6 | equal_weights | 8 | paired | +0.01267 | +0.01259 |
| 6 | exhaustive_selection | 8 | paired | +0.01267 | +0.01259 |
| 6 | forward_selection | 8 | paired | +0.01267 | +0.01259 |
| 6 | learned_weights | 8 | paired | +0.00190 | +0.00193 |
| 6 | stacking | 8 | paired | +0.01934 | +0.01941 |
| 6 | threshold | 8 | paired | +0.01267 | +0.01259 |
| 6 | top_k | 8 | paired | +0.01267 | +0.01259 |
| 9 | – | 8 | paired | -0.01129 | -0.01061 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00697 | -0.00707 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00697 | -0.00707 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01554 | +0.01548 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00153 | -0.00147 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01529 | -0.01496 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00697 | -0.00707 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01966 | -0.01901 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00697 | -0.00707 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01154 | +0.01193 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01529 | -0.01496 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01027 | +0.01047 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01554 | +0.01548 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00366 | -0.00394 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2152 | 94.4242 | – | 3604480 | – |
| 2 | – | – | 0.6158 | 209.2468 | – | – | – |
| 3 | – | – | 1.0393 | – | backward_elimination 85.2650, best_party 92.0048, cost_aware 85.2193, diversity_selection 185.5357, dynamic_selection 288.5772, equal_weights 291.2742, exhaustive_selection 98.1765, forward_selection 92.9332, learned_weights 282.6329, stacking 273.8422, threshold 271.8647, top_k 91.4871 | 24068096 | – |
| 4 | – | – | 1.2635 | – | backward_elimination 181.9497, best_party 96.5996, cost_aware 91.2886, diversity_selection 184.6169, dynamic_selection 282.2503, equal_weights 289.5821, exhaustive_selection 167.2941, forward_selection 151.1216, learned_weights 260.9546, stacking 265.1915, threshold 289.0213, top_k 176.3050 | 26087424 | – |
| 5 | – | – | 0.1867 | 91.6214 | – | 3567616 | – |
| 6 | – | – | 1.1655 | – | backward_elimination 285.5320, best_party 82.0724, cost_aware 91.3560, diversity_selection 278.7666, dynamic_selection 277.4887, equal_weights 278.2684, exhaustive_selection 278.7818, forward_selection 283.1543, learned_weights 276.0019, stacking 281.8557, threshold 285.7244, top_k 272.4051 | 23396352 | – |
| 7 | – | – | 0.4715 | 222.3561 | – | – | – |
| 8 | – | – | 0.6003 | 198.2904 | – | – | – |
| 9 | – | – | 0.1408 | 96.2775 | – | 4083712 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
