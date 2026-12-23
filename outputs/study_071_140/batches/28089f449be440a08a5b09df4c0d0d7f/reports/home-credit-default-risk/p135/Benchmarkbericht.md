# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47977 | 0.91926 |
| 2 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48196 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48196 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48196 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48196 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48196 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48196 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51176 | 0.91916 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48196 | 0.91926 |
| 6 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47959 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91921 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51007 | 0.91872 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48055 | 0.91921 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48342 | 0.91948 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48217 | 0.91929 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48217 | 0.91929 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48217 | 0.91929 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48217 | 0.91929 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48217 | 0.91929 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47959 | 0.91932 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51488 | 0.91890 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48217 | 0.91929 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01663 | -0.00034 |
| 2 | – | 3 | paired | -0.01616 | -0.00046 |
| 5 | backward_elimination | 7 | paired | -0.01508 | -0.00013 |
| 5 | best_party | 7 | paired | -0.01508 | -0.00013 |
| 5 | cost_aware | 7 | paired | -0.01508 | -0.00013 |
| 5 | diversity_selection | 7 | paired | -0.01508 | -0.00013 |
| 5 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 5 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 5 | exhaustive_selection | 7 | paired | -0.01508 | -0.00013 |
| 5 | forward_selection | 7 | paired | -0.01508 | -0.00013 |
| 5 | learned_weights | 7 | paired | -0.01808 | -0.00011 |
| 5 | stacking | 7 | paired | +0.01471 | -0.00023 |
| 5 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 5 | top_k | 7 | paired | -0.01508 | -0.00013 |
| 6 | – | 7 | paired | -0.01746 | -0.00007 |
| 8 | backward_elimination | 4 | paired | -0.01584 | -0.00039 |
| 8 | best_party | 4 | paired | -0.01584 | -0.00039 |
| 8 | cost_aware | 4 | paired | -0.01584 | -0.00039 |
| 8 | diversity_selection | 4 | paired | -0.01584 | -0.00039 |
| 8 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 8 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 8 | exhaustive_selection | 4 | paired | -0.01584 | -0.00039 |
| 8 | forward_selection | 4 | paired | -0.01584 | -0.00039 |
| 8 | learned_weights | 4 | paired | -0.01743 | -0.00033 |
| 8 | stacking | 4 | paired | +0.01367 | -0.00088 |
| 8 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 8 | top_k | 4 | paired | -0.01584 | -0.00039 |
| 9 | backward_elimination | 3 | paired | -0.01191 | -0.00026 |
| 9 | best_party | 3 | paired | -0.01317 | -0.00046 |
| 9 | cost_aware | 3 | paired | -0.01317 | -0.00046 |
| 9 | diversity_selection | 3 | paired | -0.01317 | -0.00046 |
| 9 | dynamic_selection | 3 | paired | -0.01637 | -0.00047 |
| 9 | equal_weights | 3 | paired | -0.01637 | -0.00047 |
| 9 | exhaustive_selection | 3 | paired | -0.01317 | -0.00046 |
| 9 | forward_selection | 3 | paired | -0.01317 | -0.00046 |
| 9 | learned_weights | 3 | paired | -0.01575 | -0.00042 |
| 9 | stacking | 3 | paired | +0.01955 | -0.00085 |
| 9 | threshold | 3 | paired | -0.01637 | -0.00047 |
| 9 | top_k | 3 | paired | -0.01317 | -0.00046 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01428 | -0.00026 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01470 | -0.00033 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01470 | -0.00033 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01470 | -0.00033 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01470 | -0.00033 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01598 | -0.00065 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01470 | -0.00033 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01470 | -0.00033 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01709 | -0.00029 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01675 | -0.00029 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0201 | 0.2680 | – | – | – |
| 2 | – | – | 0.0185 | 0.2791 | – | – | – |
| 3 | – | – | 8.4014 | 0.3551 | – | – | – |
| 4 | – | – | 8.7007 | 0.3634 | – | – | – |
| 5 | – | – | 7.9107 | – | backward_elimination 0.1955, best_party 0.1883, cost_aware 0.1903, diversity_selection 0.1900, dynamic_selection 0.5719, equal_weights 0.5342, exhaustive_selection 0.1918, forward_selection 0.1906, learned_weights 0.5392, stacking 0.5734, threshold 0.5474, top_k 0.1894 | – | – |
| 6 | – | – | 0.0206 | 0.3168 | – | – | – |
| 7 | – | – | 10.4185 | 0.4505 | – | – | – |
| 8 | – | – | 7.0594 | – | backward_elimination 0.1961, best_party 0.1897, cost_aware 0.1921, diversity_selection 0.1901, dynamic_selection 0.5483, equal_weights 0.5489, exhaustive_selection 0.2031, forward_selection 0.1852, learned_weights 0.5561, stacking 0.5383, threshold 0.5487, top_k 0.1919 | – | – |
| 9 | – | – | 6.9386 | – | backward_elimination 0.1855, best_party 0.1872, cost_aware 0.1914, diversity_selection 0.1841, dynamic_selection 0.5451, equal_weights 0.5529, exhaustive_selection 0.1879, forward_selection 0.1878, learned_weights 0.5467, stacking 0.5604, threshold 0.5335, top_k 0.1973 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
