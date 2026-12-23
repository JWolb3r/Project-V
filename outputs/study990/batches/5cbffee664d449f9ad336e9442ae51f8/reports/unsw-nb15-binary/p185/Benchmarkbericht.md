# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84585 | 0.85599 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85923 | 0.86785 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87875 | 0.88790 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87875 | 0.88790 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85923 | 0.86785 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88551 | 0.89508 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85923 | 0.86785 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85923 | 0.86785 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85923 | 0.86785 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87781 | 0.88687 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88327 | 0.89254 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85923 | 0.86785 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85923 | 0.86785 |
| 6 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86668 | 0.87661 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88302 | 0.89181 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87218 | 0.88075 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88499 | 0.89385 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88994 | 0.89897 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87218 | 0.88075 |
| 7 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88452 | 0.89344 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86652 | 0.87508 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87439 | 0.88332 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87439 | 0.88332 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86652 | 0.87508 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88515 | 0.89435 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86652 | 0.87508 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86652 | 0.87508 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86652 | 0.87508 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87618 | 0.88498 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88430 | 0.89334 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86652 | 0.87508 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86652 | 0.87508 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.02004 | -0.01899 |
| 3 | – | 4 | paired | +0.01886 | +0.01867 |
| 5 | backward_elimination | 9 | paired | -0.00666 | -0.00714 |
| 5 | best_party | 9 | paired | +0.01286 | +0.01291 |
| 5 | cost_aware | 9 | paired | +0.01286 | +0.01291 |
| 5 | diversity_selection | 9 | paired | -0.00666 | -0.00714 |
| 5 | dynamic_selection | 9 | paired | +0.01961 | +0.02009 |
| 5 | equal_weights | 9 | paired | -0.00666 | -0.00714 |
| 5 | exhaustive_selection | 9 | paired | -0.00666 | -0.00714 |
| 5 | forward_selection | 9 | paired | -0.00666 | -0.00714 |
| 5 | learned_weights | 9 | paired | +0.01192 | +0.01189 |
| 5 | stacking | 9 | paired | +0.01738 | +0.01755 |
| 5 | threshold | 9 | paired | -0.00666 | -0.00714 |
| 5 | top_k | 9 | paired | -0.00666 | -0.00714 |
| 6 | – | 2 | paired | +0.00158 | +0.00240 |
| 7 | backward_elimination | 4 | paired | +0.01886 | +0.01867 |
| 7 | best_party | 4 | paired | +0.01886 | +0.01867 |
| 7 | cost_aware | 4 | paired | +0.01886 | +0.01867 |
| 7 | diversity_selection | 4 | paired | +0.01886 | +0.01867 |
| 7 | dynamic_selection | 4 | paired | +0.01736 | +0.01704 |
| 7 | equal_weights | 4 | paired | +0.00652 | +0.00598 |
| 7 | exhaustive_selection | 4 | paired | +0.01886 | +0.01867 |
| 7 | forward_selection | 4 | paired | +0.01886 | +0.01867 |
| 7 | learned_weights | 4 | paired | +0.01933 | +0.01907 |
| 7 | stacking | 4 | paired | +0.02428 | +0.02420 |
| 7 | threshold | 4 | paired | +0.00652 | +0.00598 |
| 7 | top_k | 4 | paired | +0.01886 | +0.01867 |
| 8 | backward_elimination | 2 | paired | +0.00142 | +0.00087 |
| 8 | best_party | 2 | paired | +0.00929 | +0.00911 |
| 8 | cost_aware | 2 | paired | +0.00929 | +0.00911 |
| 8 | diversity_selection | 2 | paired | +0.00142 | +0.00087 |
| 8 | dynamic_selection | 2 | paired | +0.02005 | +0.02014 |
| 8 | equal_weights | 2 | paired | +0.00142 | +0.00087 |
| 8 | exhaustive_selection | 2 | paired | +0.00142 | +0.00087 |
| 8 | forward_selection | 2 | paired | +0.00142 | +0.00087 |
| 8 | learned_weights | 2 | paired | +0.01108 | +0.01077 |
| 8 | stacking | 2 | paired | +0.01920 | +0.01913 |
| 8 | threshold | 2 | paired | +0.00142 | +0.00087 |
| 8 | top_k | 2 | paired | +0.00142 | +0.00087 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00454 | +0.00413 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00454 | +0.00413 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00043 | -0.00010 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00454 | +0.00413 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00454 | +0.00413 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00454 | +0.00413 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00013 | +0.00069 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02029 | +0.02029 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01901 | +0.01909 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00043 | -0.00010 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01411 | +0.01391 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01367 | +0.01356 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01367 | +0.01356 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1730 | 128.4863 | – | 4403200 | – |
| 2 | – | – | 0.5204 | 199.3591 | – | – | – |
| 3 | – | – | 0.1757 | 115.3826 | – | 3342336 | – |
| 4 | – | – | 0.5789 | 189.9002 | – | – | – |
| 5 | – | – | 0.9915 | – | backward_elimination 246.8383, best_party 125.6641, cost_aware 124.9867, diversity_selection 224.6431, dynamic_selection 236.6995, equal_weights 232.5158, exhaustive_selection 238.3160, forward_selection 236.4210, learned_weights 244.8242, stacking 225.2747, threshold 233.9164, top_k 230.8346 | 24072192 | – |
| 6 | – | – | 0.1980 | 108.4487 | – | 4136960 | – |
| 7 | – | – | 1.0264 | – | backward_elimination 114.2645, best_party 116.3614, cost_aware 117.3654, diversity_selection 118.3706, dynamic_selection 240.3362, equal_weights 249.2357, exhaustive_selection 114.9858, forward_selection 112.2714, learned_weights 237.7412, stacking 238.8100, threshold 220.4875, top_k 117.5928 | 25329664 | – |
| 8 | – | – | 1.0197 | – | backward_elimination 227.9370, best_party 118.9524, cost_aware 117.5816, diversity_selection 243.8716, dynamic_selection 228.5486, equal_weights 226.5860, exhaustive_selection 230.9262, forward_selection 221.9983, learned_weights 247.4010, stacking 233.1477, threshold 227.1332, top_k 215.6865 | 25104384 | – |
| 9 | – | – | 0.4362 | 202.8784 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
