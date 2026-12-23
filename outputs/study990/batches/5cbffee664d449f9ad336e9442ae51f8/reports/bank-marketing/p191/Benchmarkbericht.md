# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62123 | 0.88820 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62123 | 0.88820 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62123 | 0.88820 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62123 | 0.88820 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51721 | 0.88632 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55700 | 0.88853 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62123 | 0.88820 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62123 | 0.88820 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55855 | 0.88875 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58119 | 0.88975 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55700 | 0.88853 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62123 | 0.88820 |
| 3 | bank-marketing | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55867 | 0.87261 |
| 4 | bank-marketing | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56623 | 0.88920 |
| 6 | bank-marketing | knn | 456 | party_local / best_party (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58838 | 0.88411 |
| 6 | bank-marketing | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58838 | 0.88411 |
| 6 | bank-marketing | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58838 | 0.88411 |
| 6 | bank-marketing | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52293 | 0.88665 |
| 6 | bank-marketing | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56623 | 0.88920 |
| 6 | bank-marketing | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58838 | 0.88411 |
| 6 | bank-marketing | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58838 | 0.88411 |
| 6 | bank-marketing | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56569 | 0.88931 |
| 6 | bank-marketing | knn | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56623 | 0.88920 |
| 6 | bank-marketing | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56623 | 0.88920 |
| 6 | bank-marketing | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58838 | 0.88411 |
| 7 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 7 | bank-marketing | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 7 | bank-marketing | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 7 | bank-marketing | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 7 | bank-marketing | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51352 | 0.88555 |
| 7 | bank-marketing | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56114 | 0.88798 |
| 7 | bank-marketing | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 7 | bank-marketing | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 7 | bank-marketing | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57448 | 0.88920 |
| 7 | bank-marketing | knn | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57794 | 0.88897 |
| 7 | bank-marketing | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56114 | 0.88798 |
| 7 | bank-marketing | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59986 | 0.88256 |
| 8 | bank-marketing | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59523 | 0.87880 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.00732 | +0.00166 |
| 2 | best_party | 9 | paired | +0.00732 | +0.00166 |
| 2 | cost_aware | 9 | paired | +0.00732 | +0.00166 |
| 2 | diversity_selection | 9 | paired | +0.00732 | +0.00166 |
| 2 | dynamic_selection | 9 | paired | -0.09670 | -0.00022 |
| 2 | equal_weights | 9 | paired | -0.05691 | +0.00199 |
| 2 | exhaustive_selection | 9 | paired | +0.00732 | +0.00166 |
| 2 | forward_selection | 9 | paired | +0.00732 | +0.00166 |
| 2 | learned_weights | 9 | paired | -0.05536 | +0.00221 |
| 2 | stacking | 9 | paired | -0.03272 | +0.00321 |
| 2 | threshold | 9 | paired | -0.05691 | +0.00199 |
| 2 | top_k | 9 | paired | +0.00732 | +0.00166 |
| 3 | – | 9 | paired | -0.05524 | -0.01393 |
| 4 | – | 5 | paired | -0.02654 | -0.00453 |
| 6 | backward_elimination | 1 | paired | -0.04860 | +0.00431 |
| 6 | best_party | 1 | paired | -0.02646 | -0.00077 |
| 6 | cost_aware | 1 | paired | -0.02646 | -0.00077 |
| 6 | diversity_selection | 1 | paired | -0.02646 | -0.00077 |
| 6 | dynamic_selection | 1 | paired | -0.09191 | +0.00177 |
| 6 | equal_weights | 1 | paired | -0.04860 | +0.00431 |
| 6 | exhaustive_selection | 1 | paired | -0.02646 | -0.00077 |
| 6 | forward_selection | 1 | paired | -0.02646 | -0.00077 |
| 6 | learned_weights | 1 | paired | -0.04914 | +0.00442 |
| 6 | stacking | 1 | paired | -0.04860 | +0.00431 |
| 6 | threshold | 1 | paired | -0.04860 | +0.00431 |
| 6 | top_k | 1 | paired | -0.02646 | -0.00077 |
| 7 | backward_elimination | 5 | paired | -0.02654 | -0.00453 |
| 7 | best_party | 5 | paired | -0.02654 | -0.00453 |
| 7 | cost_aware | 5 | paired | -0.02654 | -0.00453 |
| 7 | diversity_selection | 5 | paired | -0.02654 | -0.00453 |
| 7 | dynamic_selection | 5 | paired | -0.11287 | -0.00155 |
| 7 | equal_weights | 5 | paired | -0.06526 | +0.00088 |
| 7 | exhaustive_selection | 5 | paired | -0.02654 | -0.00453 |
| 7 | forward_selection | 5 | paired | -0.02654 | -0.00453 |
| 7 | learned_weights | 5 | paired | -0.05191 | +0.00210 |
| 7 | stacking | 5 | paired | -0.04845 | +0.00188 |
| 7 | threshold | 5 | paired | -0.06526 | +0.00088 |
| 7 | top_k | 5 | paired | -0.02654 | -0.00453 |
| 8 | – | 1 | paired | -0.01960 | -0.00608 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01522 | -0.00122 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05692 | +0.00240 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03379 | -0.00818 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10049 | +0.00000 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01522 | -0.00122 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01522 | -0.00122 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01522 | -0.00122 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05214 | +0.00291 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02261 | +0.00048 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01522 | -0.00122 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05692 | +0.00240 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01522 | -0.00122 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04326 | +0.00313 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1421 | 1.3464 | – | – | – |
| 2 | – | – | 0.2008 | – | backward_elimination 0.6913, best_party 0.5434, cost_aware 0.8978, diversity_selection 0.8846, dynamic_selection 1.7803, equal_weights 1.6669, exhaustive_selection 0.5430, forward_selection 0.5710, learned_weights 1.6897, stacking 2.0893, threshold 2.5748, top_k 0.8510 | 5533696 | – |
| 3 | – | – | 0.0281 | 0.9176 | – | 28672 | – |
| 4 | – | – | 0.0231 | 0.8090 | – | 225280 | – |
| 5 | – | – | 0.1234 | 1.3444 | – | – | – |
| 6 | – | – | 0.1901 | – | backward_elimination 2.5601, best_party 0.8388, cost_aware 0.8429, diversity_selection 0.8416, dynamic_selection 2.5905, equal_weights 2.5990, exhaustive_selection 0.8704, forward_selection 0.8360, learned_weights 2.4279, stacking 1.8046, threshold 1.7540, top_k 0.7362 | 4993024 | – |
| 7 | – | – | 0.1957 | – | backward_elimination 1.1223, best_party 0.7746, cost_aware 0.9520, diversity_selection 0.8408, dynamic_selection 2.8445, equal_weights 3.3612, exhaustive_selection 1.0344, forward_selection 0.9871, learned_weights 2.7121, stacking 3.0289, threshold 2.6440, top_k 0.8322 | 6049792 | – |
| 8 | – | – | 0.0300 | 0.8885 | – | 548864 | – |
| 9 | – | – | 0.1311 | 1.2966 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
