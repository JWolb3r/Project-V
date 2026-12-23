# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 1 | otto-group | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61313 | 0.70225 |
| 1 | otto-group | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 1 | otto-group | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 1 | otto-group | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64630 | 0.75129 |
| 1 | otto-group | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 1 | otto-group | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 1 | otto-group | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 1 | otto-group | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67895 | 0.75889 |
| 1 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70061 | 0.76858 |
| 1 | otto-group | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 1 | otto-group | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67852 | 0.75970 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62677 | 0.70806 |
| 4 | otto-group | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63742 | 0.71057 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61313 | 0.70225 |
| 7 | otto-group | knn | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 7 | otto-group | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63742 | 0.71057 |
| 7 | otto-group | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 7 | otto-group | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 7 | otto-group | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65603 | 0.75420 |
| 7 | otto-group | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 7 | otto-group | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 7 | otto-group | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 7 | otto-group | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68285 | 0.76285 |
| 7 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70456 | 0.77262 |
| 7 | otto-group | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 7 | otto-group | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67722 | 0.76155 |
| 8 | otto-group | knn | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 8 | otto-group | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62677 | 0.70806 |
| 8 | otto-group | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 8 | otto-group | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 8 | otto-group | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63757 | 0.74370 |
| 8 | otto-group | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 8 | otto-group | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 8 | otto-group | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 8 | otto-group | knn | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67344 | 0.75218 |
| 8 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68555 | 0.75929 |
| 8 | otto-group | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 8 | otto-group | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66877 | 0.75452 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.02961 | -0.00784 |
| 1 | best_party | 5 | paired | -0.09500 | -0.06529 |
| 1 | cost_aware | 5 | paired | -0.02961 | -0.00784 |
| 1 | diversity_selection | 5 | paired | -0.02961 | -0.00784 |
| 1 | dynamic_selection | 5 | paired | -0.06183 | -0.01624 |
| 1 | equal_weights | 5 | paired | -0.02961 | -0.00784 |
| 1 | exhaustive_selection | 5 | paired | -0.02961 | -0.00784 |
| 1 | forward_selection | 5 | paired | -0.02961 | -0.00784 |
| 1 | learned_weights | 5 | paired | -0.02918 | -0.00865 |
| 1 | stacking | 5 | paired | -0.00752 | +0.00105 |
| 1 | threshold | 5 | paired | -0.02961 | -0.00784 |
| 1 | top_k | 5 | paired | -0.02961 | -0.00784 |
| 3 | – | 9 | paired | -0.08078 | -0.05947 |
| 4 | – | 2 | paired | -0.06943 | -0.05672 |
| 6 | – | 5 | paired | -0.09500 | -0.06529 |
| 7 | backward_elimination | 2 | paired | -0.02963 | -0.00574 |
| 7 | best_party | 2 | paired | -0.06943 | -0.05672 |
| 7 | cost_aware | 2 | paired | -0.02963 | -0.00574 |
| 7 | diversity_selection | 2 | paired | -0.02963 | -0.00574 |
| 7 | dynamic_selection | 2 | paired | -0.05082 | -0.01309 |
| 7 | equal_weights | 2 | paired | -0.02963 | -0.00574 |
| 7 | exhaustive_selection | 2 | paired | -0.02963 | -0.00574 |
| 7 | forward_selection | 2 | paired | -0.02963 | -0.00574 |
| 7 | learned_weights | 2 | paired | -0.02400 | -0.00444 |
| 7 | stacking | 2 | paired | -0.00229 | +0.00533 |
| 7 | threshold | 2 | paired | -0.02963 | -0.00574 |
| 7 | top_k | 2 | paired | -0.02963 | -0.00574 |
| 8 | backward_elimination | 9 | paired | -0.03878 | -0.01301 |
| 8 | best_party | 9 | paired | -0.08078 | -0.05947 |
| 8 | cost_aware | 9 | paired | -0.03878 | -0.01301 |
| 8 | diversity_selection | 9 | paired | -0.03878 | -0.01301 |
| 8 | dynamic_selection | 9 | paired | -0.06998 | -0.02384 |
| 8 | equal_weights | 9 | paired | -0.03878 | -0.01301 |
| 8 | exhaustive_selection | 9 | paired | -0.03878 | -0.01301 |
| 8 | forward_selection | 9 | paired | -0.03878 | -0.01301 |
| 8 | learned_weights | 9 | paired | -0.03411 | -0.01535 |
| 8 | stacking | 9 | paired | -0.02200 | -0.00824 |
| 8 | threshold | 9 | paired | -0.03878 | -0.01301 |
| 8 | top_k | 9 | paired | -0.03878 | -0.01301 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00062 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08174 | -0.06049 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08174 | -0.06049 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06088 | -0.01772 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02910 | -0.00948 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4805 | – | backward_elimination 5.3668, best_party 3.0739, cost_aware 6.8395, diversity_selection 8.0048, dynamic_selection 7.1454, equal_weights 7.4347, exhaustive_selection 6.3101, forward_selection 7.7277, learned_weights 5.5813, stacking 6.3021, threshold 7.7376, top_k 7.5106 | 10932224 | – |
| 2 | – | – | 0.3693 | 5.5168 | – | – | – |
| 3 | – | – | 0.0920 | 3.4065 | – | 1445888 | – |
| 4 | – | – | 0.1369 | 2.5743 | – | 1220608 | – |
| 5 | – | – | 0.4069 | 4.3285 | – | – | – |
| 6 | – | – | 0.0844 | 2.6195 | – | 1478656 | – |
| 7 | – | – | 0.4711 | – | backward_elimination 6.9699, best_party 3.3250, cost_aware 7.0749, diversity_selection 5.4269, dynamic_selection 6.2049, equal_weights 5.3458, exhaustive_selection 6.5789, forward_selection 7.0206, learned_weights 5.8001, stacking 7.1206, threshold 7.9319, top_k 6.0952 | 11141120 | – |
| 8 | – | – | 0.5263 | – | backward_elimination 6.8517, best_party 2.6254, cost_aware 7.4586, diversity_selection 7.0510, dynamic_selection 8.6976, equal_weights 6.7661, exhaustive_selection 7.2813, forward_selection 7.1859, learned_weights 6.6799, stacking 8.0799, threshold 6.8864, top_k 7.0169 | 12152832 | – |
| 9 | – | – | 0.3875 | 4.2715 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
