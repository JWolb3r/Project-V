# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86036 | 0.99928 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87573 | 0.99939 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87890 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87890 | 0.99947 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.88512 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86427 | 0.99944 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83536 | 0.99914 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83536 | 0.99914 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.77864 | 0.99919 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83993 | 0.99917 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79226 | 0.99923 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 5 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.85080 | 0.99921 |
| 8 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.76330 | 0.99893 |
| 9 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.87890 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.05386 | -0.00037 |
| 1 | best_party | 4 | paired | -0.05386 | -0.00037 |
| 1 | cost_aware | 4 | paired | -0.05386 | -0.00037 |
| 1 | diversity_selection | 4 | paired | -0.05386 | -0.00037 |
| 1 | dynamic_selection | 4 | paired | -0.40499 | -0.00090 |
| 1 | equal_weights | 4 | paired | -0.40499 | -0.00090 |
| 1 | exhaustive_selection | 4 | paired | -0.05386 | -0.00037 |
| 1 | forward_selection | 4 | paired | -0.05386 | -0.00037 |
| 1 | learned_weights | 4 | paired | -0.04429 | -0.00030 |
| 1 | stacking | 4 | paired | -0.02892 | -0.00019 |
| 1 | threshold | 4 | paired | -0.05386 | -0.00037 |
| 1 | top_k | 4 | paired | -0.05386 | -0.00037 |
| 2 | backward_elimination | 6 | paired | -0.03742 | -0.00009 |
| 2 | best_party | 6 | paired | -0.02813 | -0.00007 |
| 2 | cost_aware | 6 | paired | -0.02813 | -0.00007 |
| 2 | diversity_selection | 6 | paired | -0.03742 | -0.00009 |
| 2 | dynamic_selection | 6 | paired | -0.04820 | -0.00012 |
| 2 | equal_weights | 6 | paired | -0.03742 | -0.00009 |
| 2 | exhaustive_selection | 6 | paired | -0.03742 | -0.00009 |
| 2 | forward_selection | 6 | paired | -0.03742 | -0.00009 |
| 2 | learned_weights | 6 | paired | -0.02191 | -0.00004 |
| 2 | stacking | 6 | paired | -0.04276 | -0.00011 |
| 2 | threshold | 6 | paired | -0.03742 | -0.00009 |
| 2 | top_k | 6 | paired | -0.03742 | -0.00009 |
| 5 | backward_elimination | 3 | paired | -0.08508 | -0.00014 |
| 5 | best_party | 3 | paired | -0.04860 | -0.00025 |
| 5 | cost_aware | 3 | paired | -0.04860 | -0.00025 |
| 5 | diversity_selection | 3 | paired | -0.08508 | -0.00014 |
| 5 | dynamic_selection | 3 | paired | -0.10531 | -0.00019 |
| 5 | equal_weights | 3 | paired | -0.08508 | -0.00014 |
| 5 | exhaustive_selection | 3 | paired | -0.08508 | -0.00014 |
| 5 | forward_selection | 3 | paired | -0.08508 | -0.00014 |
| 5 | learned_weights | 3 | paired | -0.04402 | -0.00021 |
| 5 | stacking | 3 | paired | -0.09169 | -0.00016 |
| 5 | threshold | 3 | paired | -0.08508 | -0.00014 |
| 5 | top_k | 3 | paired | -0.08508 | -0.00014 |
| 7 | – | 4 | paired | -0.05386 | -0.00037 |
| 8 | – | 3 | paired | -0.12065 | -0.00046 |
| 9 | – | 6 | paired | -0.02813 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.17583 | -0.00037 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06755 | -0.00030 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.18616 | -0.00040 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04353 | -0.00023 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04353 | -0.00023 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05878 | -0.00020 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03674 | -0.00018 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05446 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 109.7311 | – | backward_elimination 0.1295, best_party 0.1220, cost_aware 0.1193, diversity_selection 0.1117, dynamic_selection 0.2124, equal_weights 0.2220, exhaustive_selection 0.0881, forward_selection 0.1327, learned_weights 0.2074, stacking 0.2176, threshold 0.1191, top_k 0.1009 | 9256960 | – |
| 2 | – | – | 197.7596 | – | backward_elimination 0.2276, best_party 0.0909, cost_aware 0.1312, diversity_selection 0.2311, dynamic_selection 0.3583, equal_weights 0.2277, exhaustive_selection 0.2006, forward_selection 0.2219, learned_weights 0.2362, stacking 0.1650, threshold 0.2298, top_k 0.2820 | 9682944 | – |
| 3 | – | – | 11.8855 | 0.2710 | – | – | – |
| 4 | – | – | 16.4138 | 0.2455 | – | – | – |
| 5 | – | – | 191.6978 | – | backward_elimination 0.2837, best_party 0.1654, cost_aware 0.1697, diversity_selection 0.2344, dynamic_selection 0.2171, equal_weights 0.2587, exhaustive_selection 0.1801, forward_selection 0.2084, learned_weights 0.3049, stacking 0.2321, threshold 0.1739, top_k 0.1960 | 9416704 | – |
| 6 | – | – | 38.7853 | 0.2635 | – | – | – |
| 7 | – | – | 0.0462 | 0.3203 | – | 6520832 | – |
| 8 | – | – | 0.0496 | 0.3307 | – | 8863744 | – |
| 9 | – | – | 0.0406 | 0.2635 | – | 7229440 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
