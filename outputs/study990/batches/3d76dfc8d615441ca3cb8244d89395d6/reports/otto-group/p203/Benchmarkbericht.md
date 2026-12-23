# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54854 | 0.67631 |
| 1 | otto-group | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42595 | 0.54137 |
| 1 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54951 | 0.64665 |
| 1 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54854 | 0.67631 |
| 1 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55505 | 0.70063 |
| 1 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54443 | 0.68188 |
| 1 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54854 | 0.67631 |
| 1 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54854 | 0.67631 |
| 1 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55211 | 0.68067 |
| 1 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66411 | 0.74378 |
| 1 | otto-group | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52790 | 0.61740 |
| 1 | otto-group | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54854 | 0.67631 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57806 | 0.68649 |
| 3 | otto-group | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.43987 | 0.55389 |
| 3 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57783 | 0.67098 |
| 3 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57806 | 0.68649 |
| 3 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56141 | 0.69441 |
| 3 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58229 | 0.69821 |
| 3 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57806 | 0.68649 |
| 3 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57806 | 0.68649 |
| 3 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54315 | 0.66007 |
| 3 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66648 | 0.74741 |
| 3 | otto-group | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53706 | 0.63203 |
| 3 | otto-group | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57594 | 0.68269 |
| 4 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58101 | 0.69126 |
| 4 | otto-group | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47335 | 0.57401 |
| 4 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58101 | 0.69126 |
| 4 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58101 | 0.69126 |
| 4 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55990 | 0.70168 |
| 4 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52496 | 0.67364 |
| 4 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58101 | 0.69126 |
| 4 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58101 | 0.69126 |
| 4 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57602 | 0.69045 |
| 4 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66703 | 0.74071 |
| 4 | otto-group | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55361 | 0.64746 |
| 4 | otto-group | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58101 | 0.69126 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42881 | 0.51398 |
| 7 | otto-group | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40417 | 0.47713 |
| 8 | otto-group | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26873 | 0.39948 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.15958 | -0.09122 |
| 1 | best_party | 5 | paired | -0.28217 | -0.22616 |
| 1 | cost_aware | 5 | paired | -0.15862 | -0.12088 |
| 1 | diversity_selection | 5 | paired | -0.15958 | -0.09122 |
| 1 | dynamic_selection | 5 | paired | -0.15307 | -0.06690 |
| 1 | equal_weights | 5 | paired | -0.16370 | -0.08565 |
| 1 | exhaustive_selection | 5 | paired | -0.15958 | -0.09122 |
| 1 | forward_selection | 5 | paired | -0.15958 | -0.09122 |
| 1 | learned_weights | 5 | paired | -0.15602 | -0.08686 |
| 1 | stacking | 5 | paired | -0.04401 | -0.02376 |
| 1 | threshold | 5 | paired | -0.18023 | -0.15013 |
| 1 | top_k | 5 | paired | -0.15958 | -0.09122 |
| 3 | backward_elimination | 2 | paired | -0.12879 | -0.08080 |
| 3 | best_party | 2 | paired | -0.26698 | -0.21340 |
| 3 | cost_aware | 2 | paired | -0.12902 | -0.09632 |
| 3 | diversity_selection | 2 | paired | -0.12879 | -0.08080 |
| 3 | dynamic_selection | 2 | paired | -0.14543 | -0.07288 |
| 3 | equal_weights | 2 | paired | -0.12455 | -0.06909 |
| 3 | exhaustive_selection | 2 | paired | -0.12879 | -0.08080 |
| 3 | forward_selection | 2 | paired | -0.12879 | -0.08080 |
| 3 | learned_weights | 2 | paired | -0.16369 | -0.10722 |
| 3 | stacking | 2 | paired | -0.04037 | -0.01988 |
| 3 | threshold | 2 | paired | -0.16978 | -0.13526 |
| 3 | top_k | 2 | paired | -0.13091 | -0.08460 |
| 4 | backward_elimination | 9 | paired | -0.12654 | -0.07628 |
| 4 | best_party | 9 | paired | -0.23420 | -0.19352 |
| 4 | cost_aware | 9 | paired | -0.12654 | -0.07628 |
| 4 | diversity_selection | 9 | paired | -0.12654 | -0.07628 |
| 4 | dynamic_selection | 9 | paired | -0.14765 | -0.06585 |
| 4 | equal_weights | 9 | paired | -0.18259 | -0.09389 |
| 4 | exhaustive_selection | 9 | paired | -0.12654 | -0.07628 |
| 4 | forward_selection | 9 | paired | -0.12654 | -0.07628 |
| 4 | learned_weights | 9 | paired | -0.13153 | -0.07708 |
| 4 | stacking | 9 | paired | -0.04052 | -0.02683 |
| 4 | threshold | 9 | paired | -0.15394 | -0.12007 |
| 4 | top_k | 9 | paired | -0.12654 | -0.07628 |
| 6 | – | 9 | paired | -0.27874 | -0.25356 |
| 7 | – | 5 | paired | -0.30396 | -0.29040 |
| 8 | – | 2 | paired | -0.43812 | -0.36781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26112 | -0.21103 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16798 | -0.13515 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13901 | -0.08403 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.34027 | -0.30392 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15695 | -0.08288 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13830 | -0.08277 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14872 | -0.06855 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13806 | -0.09782 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04163 | -0.02349 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15042 | -0.09039 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0552 | – | backward_elimination 11.6914, best_party 2.1917, cost_aware 9.5083, diversity_selection 13.1587, dynamic_selection 17.0898, equal_weights 16.1767, exhaustive_selection 8.6046, forward_selection 11.4364, learned_weights 12.2199, stacking 10.7626, threshold 3.7718, top_k 10.5962 | 10911744 | – |
| 2 | – | – | 0.7015 | 5.2243 | – | – | – |
| 3 | – | – | 1.3170 | – | backward_elimination 10.6777, best_party 3.1586, cost_aware 7.5514, diversity_selection 9.2062, dynamic_selection 14.3990, equal_weights 13.9200, exhaustive_selection 10.7708, forward_selection 12.0187, learned_weights 12.3994, stacking 10.9374, threshold 6.0316, top_k 9.6007 | 10838016 | – |
| 4 | – | – | 1.2144 | – | backward_elimination 9.0153, best_party 2.3530, cost_aware 10.4803, diversity_selection 7.8079, dynamic_selection 15.2919, equal_weights 13.6402, exhaustive_selection 6.9029, forward_selection 8.4385, learned_weights 15.3225, stacking 13.8401, threshold 4.9294, top_k 6.1886 | 12308480 | – |
| 5 | – | – | 0.5134 | 6.0318 | – | – | – |
| 6 | – | – | 0.1010 | 2.9764 | – | 1548288 | – |
| 7 | – | – | 0.1041 | 1.6093 | – | 1253376 | – |
| 8 | – | – | 0.0868 | 2.7067 | – | 1544192 | – |
| 9 | – | – | 0.4409 | 5.4817 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
