# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 3 | otto-group | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 3 | otto-group | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61313 | 0.70225 |
| 3 | otto-group | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 3 | otto-group | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 3 | otto-group | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64630 | 0.75129 |
| 3 | otto-group | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 3 | otto-group | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 3 | otto-group | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 3 | otto-group | knn | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67895 | 0.75889 |
| 3 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70061 | 0.76858 |
| 3 | otto-group | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 3 | otto-group | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67852 | 0.75970 |
| 4 | otto-group | knn | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 4 | otto-group | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62677 | 0.70806 |
| 4 | otto-group | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 4 | otto-group | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 4 | otto-group | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63757 | 0.74370 |
| 4 | otto-group | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 4 | otto-group | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 4 | otto-group | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 4 | otto-group | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67344 | 0.75218 |
| 4 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68555 | 0.75929 |
| 4 | otto-group | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 4 | otto-group | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66877 | 0.75452 |
| 5 | otto-group | knn | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 5 | otto-group | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63742 | 0.71057 |
| 5 | otto-group | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 5 | otto-group | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 5 | otto-group | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65603 | 0.75420 |
| 5 | otto-group | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 5 | otto-group | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 5 | otto-group | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 5 | otto-group | knn | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68285 | 0.76285 |
| 5 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70456 | 0.77262 |
| 5 | otto-group | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 5 | otto-group | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.76155 |
| 6 | otto-group | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61313 | 0.70225 |
| 7 | otto-group | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63742 | 0.71057 |
| 8 | otto-group | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62677 | 0.70806 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.02961 | -0.00784 |
| 3 | best_party | 2 | paired | -0.09500 | -0.06529 |
| 3 | cost_aware | 2 | paired | -0.02961 | -0.00784 |
| 3 | diversity_selection | 2 | paired | -0.02961 | -0.00784 |
| 3 | dynamic_selection | 2 | paired | -0.06183 | -0.01624 |
| 3 | equal_weights | 2 | paired | -0.02961 | -0.00784 |
| 3 | exhaustive_selection | 2 | paired | -0.02961 | -0.00784 |
| 3 | forward_selection | 2 | paired | -0.02961 | -0.00784 |
| 3 | learned_weights | 2 | paired | -0.02918 | -0.00865 |
| 3 | stacking | 2 | paired | -0.00752 | +0.00105 |
| 3 | threshold | 2 | paired | -0.02961 | -0.00784 |
| 3 | top_k | 2 | paired | -0.02961 | -0.00784 |
| 4 | backward_elimination | 9 | paired | -0.03878 | -0.01301 |
| 4 | best_party | 9 | paired | -0.08078 | -0.05947 |
| 4 | cost_aware | 9 | paired | -0.03878 | -0.01301 |
| 4 | diversity_selection | 9 | paired | -0.03878 | -0.01301 |
| 4 | dynamic_selection | 9 | paired | -0.06998 | -0.02384 |
| 4 | equal_weights | 9 | paired | -0.03878 | -0.01301 |
| 4 | exhaustive_selection | 9 | paired | -0.03878 | -0.01301 |
| 4 | forward_selection | 9 | paired | -0.03878 | -0.01301 |
| 4 | learned_weights | 9 | paired | -0.03411 | -0.01535 |
| 4 | stacking | 9 | paired | -0.02200 | -0.00824 |
| 4 | threshold | 9 | paired | -0.03878 | -0.01301 |
| 4 | top_k | 9 | paired | -0.03878 | -0.01301 |
| 5 | backward_elimination | 1 | paired | -0.02963 | -0.00574 |
| 5 | best_party | 1 | paired | -0.06943 | -0.05672 |
| 5 | cost_aware | 1 | paired | -0.02963 | -0.00574 |
| 5 | diversity_selection | 1 | paired | -0.02963 | -0.00574 |
| 5 | dynamic_selection | 1 | paired | -0.05082 | -0.01309 |
| 5 | equal_weights | 1 | paired | -0.02963 | -0.00574 |
| 5 | exhaustive_selection | 1 | paired | -0.02963 | -0.00574 |
| 5 | forward_selection | 1 | paired | -0.02963 | -0.00574 |
| 5 | learned_weights | 1 | paired | -0.02400 | -0.00444 |
| 5 | stacking | 1 | paired | -0.00229 | +0.00533 |
| 5 | threshold | 1 | paired | -0.02963 | -0.00574 |
| 5 | top_k | 1 | paired | -0.02963 | -0.00574 |
| 6 | – | 2 | paired | -0.09500 | -0.06529 |
| 7 | – | 1 | paired | -0.06943 | -0.05672 |
| 8 | – | 9 | paired | -0.08078 | -0.05947 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08174 | -0.06049 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08174 | -0.06049 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02910 | -0.00948 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01060 | -0.00062 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06088 | -0.01772 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03267 | -0.00886 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3876 | 5.7241 | – | – | – |
| 2 | – | – | 0.3588 | 4.9471 | – | – | – |
| 3 | – | – | 0.4386 | – | backward_elimination 7.3542, best_party 2.8551, cost_aware 6.7142, diversity_selection 7.3379, dynamic_selection 6.8757, equal_weights 6.9813, exhaustive_selection 7.1533, forward_selection 7.2282, learned_weights 6.7524, stacking 5.4078, threshold 6.2779, top_k 6.9427 | 10956800 | – |
| 4 | – | – | 0.4955 | – | backward_elimination 6.0386, best_party 3.1545, cost_aware 5.3068, diversity_selection 5.6184, dynamic_selection 4.9526, equal_weights 5.5223, exhaustive_selection 6.1814, forward_selection 6.0148, learned_weights 5.1526, stacking 5.8312, threshold 6.6139, top_k 5.6060 | 12500992 | – |
| 5 | – | – | 0.4374 | – | backward_elimination 6.8377, best_party 3.3313, cost_aware 5.0922, diversity_selection 6.8447, dynamic_selection 7.5763, equal_weights 4.8867, exhaustive_selection 5.7290, forward_selection 6.7842, learned_weights 6.5395, stacking 5.1328, threshold 5.2787, top_k 4.9960 | 10735616 | – |
| 6 | – | – | 0.1047 | 3.0247 | – | 1515520 | – |
| 7 | – | – | 0.0723 | 3.8117 | – | 1417216 | – |
| 8 | – | – | 0.0823 | 2.6741 | – | 1241088 | – |
| 9 | – | – | 0.3786 | 5.8539 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
