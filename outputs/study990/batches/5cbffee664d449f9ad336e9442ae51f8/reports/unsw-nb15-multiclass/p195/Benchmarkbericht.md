# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39382 | 0.72117 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36797 | 0.70542 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39382 | 0.72117 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40639 | 0.72948 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39268 | 0.73916 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 1 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 2 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 3 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36005 | 0.70496 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36931 | 0.72201 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36139 | 0.70712 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36139 | 0.70712 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36931 | 0.72201 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34269 | 0.70126 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36931 | 0.72201 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36931 | 0.72201 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36931 | 0.72201 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38085 | 0.72983 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39093 | 0.73938 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38068 | 0.72306 |
| 4 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36931 | 0.72201 |
| 5 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41641 | 0.72761 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40685 | 0.72567 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40685 | 0.72567 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40685 | 0.72567 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38744 | 0.72752 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34555 | 0.71064 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.38133 | 0.72729 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40685 | 0.72567 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40685 | 0.72567 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40318 | 0.73199 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40205 | 0.74141 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40685 | 0.72567 |
| 6 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40685 | 0.72567 |
| 7 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36139 | 0.70712 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00253 | +0.00237 |
| 1 | best_party | 2 | paired | +0.02512 | +0.00881 |
| 1 | cost_aware | 2 | paired | +0.02512 | +0.00881 |
| 1 | diversity_selection | 2 | paired | +0.02512 | +0.00881 |
| 1 | dynamic_selection | 2 | paired | -0.02332 | -0.01338 |
| 1 | equal_weights | 2 | paired | +0.00253 | +0.00237 |
| 1 | exhaustive_selection | 2 | paired | +0.02512 | +0.00881 |
| 1 | forward_selection | 2 | paired | +0.02512 | +0.00881 |
| 1 | learned_weights | 2 | paired | +0.01509 | +0.01068 |
| 1 | stacking | 2 | paired | +0.00139 | +0.02036 |
| 1 | threshold | 2 | paired | +0.02512 | +0.00881 |
| 1 | top_k | 2 | paired | +0.02512 | +0.00881 |
| 3 | – | 7 | paired | -0.02663 | -0.01388 |
| 4 | backward_elimination | 8 | paired | -0.01524 | +0.00375 |
| 4 | best_party | 8 | paired | -0.02316 | -0.01114 |
| 4 | cost_aware | 8 | paired | -0.02316 | -0.01114 |
| 4 | diversity_selection | 8 | paired | -0.01524 | +0.00375 |
| 4 | dynamic_selection | 8 | paired | -0.04187 | -0.01701 |
| 4 | equal_weights | 8 | paired | -0.01524 | +0.00375 |
| 4 | exhaustive_selection | 8 | paired | -0.01524 | +0.00375 |
| 4 | forward_selection | 8 | paired | -0.01524 | +0.00375 |
| 4 | learned_weights | 8 | paired | -0.00371 | +0.01157 |
| 4 | stacking | 8 | paired | +0.00638 | +0.02111 |
| 4 | threshold | 8 | paired | -0.00388 | +0.00480 |
| 4 | top_k | 8 | paired | -0.01524 | +0.00375 |
| 5 | – | 2 | paired | +0.02512 | +0.00881 |
| 6 | backward_elimination | 7 | paired | +0.02018 | +0.00684 |
| 6 | best_party | 7 | paired | +0.02018 | +0.00684 |
| 6 | cost_aware | 7 | paired | +0.02018 | +0.00684 |
| 6 | diversity_selection | 7 | paired | +0.00077 | +0.00869 |
| 6 | dynamic_selection | 7 | paired | -0.04112 | -0.00820 |
| 6 | equal_weights | 7 | paired | -0.00534 | +0.00846 |
| 6 | exhaustive_selection | 7 | paired | +0.02018 | +0.00684 |
| 6 | forward_selection | 7 | paired | +0.02018 | +0.00684 |
| 6 | learned_weights | 7 | paired | +0.01651 | +0.01315 |
| 6 | stacking | 7 | paired | +0.01538 | +0.02257 |
| 6 | threshold | 7 | paired | +0.02018 | +0.00684 |
| 6 | top_k | 7 | paired | +0.02018 | +0.00684 |
| 9 | – | 8 | paired | -0.02316 | -0.01114 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00249 | +0.00432 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00822 | -0.00540 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01002 | +0.00646 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00602 | +0.00486 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01002 | +0.00646 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00738 | +0.00150 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01381 | +0.00681 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03544 | -0.01286 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00738 | +0.00150 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00930 | +0.01180 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01002 | +0.00646 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00355 | +0.00708 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00772 | +0.02135 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3731 | – | backward_elimination 264.3450, best_party 82.9451, cost_aware 96.6797, diversity_selection 86.1167, dynamic_selection 275.0296, equal_weights 264.2413, exhaustive_selection 88.0299, forward_selection 90.9878, learned_weights 213.6582, stacking 222.4156, threshold 87.5015, top_k 85.3873 | 22790144 | – |
| 2 | – | – | 0.6638 | 213.4143 | – | – | – |
| 3 | – | – | 0.1121 | 89.4535 | – | 3502080 | – |
| 4 | – | – | 1.2660 | – | backward_elimination 257.4533, best_party 91.0879, cost_aware 87.1269, diversity_selection 257.4786, dynamic_selection 255.2659, equal_weights 257.1636, exhaustive_selection 258.4507, forward_selection 256.7608, learned_weights 253.3932, stacking 251.7947, threshold 154.4255, top_k 183.3780 | 23298048 | – |
| 5 | – | – | 0.1256 | 96.7854 | – | 3559424 | – |
| 6 | – | – | 1.4825 | – | backward_elimination 59.4819, best_party 80.6348, cost_aware 81.1010, diversity_selection 161.3082, dynamic_selection 222.5471, equal_weights 211.8225, exhaustive_selection 68.8210, forward_selection 69.6081, learned_weights 198.7536, stacking 199.9463, threshold 56.8164, top_k 61.2015 | 26275840 | – |
| 7 | – | – | 0.6087 | 197.2976 | – | – | – |
| 8 | – | – | 0.7823 | 213.5095 | – | – | – |
| 9 | – | – | 0.1569 | 88.9600 | – | 4358144 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
