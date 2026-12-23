# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89671 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82461 | 0.99928 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87692 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89523 | 0.99953 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86051 | 0.99940 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 6 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 7 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89050 | 0.99951 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00483 | +0.00002 |
| 1 | best_party | 5 | paired | +0.00483 | +0.00002 |
| 1 | cost_aware | 5 | paired | +0.00483 | +0.00002 |
| 1 | diversity_selection | 5 | paired | +0.00483 | +0.00002 |
| 1 | dynamic_selection | 5 | paired | -0.03068 | -0.00011 |
| 1 | equal_weights | 5 | paired | -0.02536 | -0.00009 |
| 1 | exhaustive_selection | 5 | paired | +0.00483 | +0.00002 |
| 1 | forward_selection | 5 | paired | +0.00483 | +0.00002 |
| 1 | learned_weights | 5 | paired | +0.00483 | +0.00002 |
| 1 | stacking | 5 | paired | -0.02012 | -0.00007 |
| 1 | threshold | 5 | paired | +0.00483 | +0.00002 |
| 1 | top_k | 5 | paired | +0.00483 | +0.00002 |
| 2 | – | 5 | paired | -0.06728 | -0.00025 |
| 3 | backward_elimination | 7 | paired | -0.04027 | -0.00014 |
| 3 | best_party | 7 | paired | -0.02455 | -0.00009 |
| 3 | cost_aware | 7 | paired | -0.02455 | -0.00009 |
| 3 | diversity_selection | 7 | paired | -0.04027 | -0.00014 |
| 3 | dynamic_selection | 7 | paired | -0.04568 | -0.00016 |
| 3 | equal_weights | 7 | paired | -0.04027 | -0.00014 |
| 3 | exhaustive_selection | 7 | paired | -0.04027 | -0.00014 |
| 3 | forward_selection | 7 | paired | -0.04027 | -0.00014 |
| 3 | learned_weights | 7 | paired | -0.02970 | -0.00011 |
| 3 | stacking | 7 | paired | -0.05680 | -0.00019 |
| 3 | threshold | 7 | paired | -0.04027 | -0.00014 |
| 3 | top_k | 7 | paired | -0.04027 | -0.00014 |
| 4 | – | 7 | paired | -0.04568 | -0.00016 |
| 6 | backward_elimination | 9 | paired | -0.00621 | -0.00004 |
| 6 | best_party | 9 | paired | -0.00621 | -0.00004 |
| 6 | cost_aware | 9 | paired | -0.00621 | -0.00004 |
| 6 | diversity_selection | 9 | paired | -0.00621 | -0.00004 |
| 6 | dynamic_selection | 9 | paired | -0.05774 | -0.00019 |
| 6 | equal_weights | 9 | paired | -0.05204 | -0.00018 |
| 6 | exhaustive_selection | 9 | paired | -0.00621 | -0.00004 |
| 6 | forward_selection | 9 | paired | -0.00621 | -0.00004 |
| 6 | learned_weights | 9 | paired | -0.00148 | -0.00002 |
| 6 | stacking | 9 | paired | -0.03620 | -0.00014 |
| 6 | threshold | 9 | paired | -0.00621 | -0.00004 |
| 6 | top_k | 9 | paired | -0.00621 | -0.00004 |
| 8 | – | 9 | paired | -0.00621 | -0.00004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01388 | -0.00005 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01388 | -0.00005 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01388 | -0.00005 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00878 | -0.00004 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00864 | -0.00004 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03771 | -0.00013 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04470 | -0.00015 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01388 | -0.00005 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00864 | -0.00004 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01388 | -0.00005 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03972 | -0.00015 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03922 | -0.00013 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01388 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 153.9035 | – | backward_elimination 0.3781, best_party 0.3519, cost_aware 0.3463, diversity_selection 0.3330, dynamic_selection 0.7641, equal_weights 0.6488, exhaustive_selection 0.3105, forward_selection 0.3874, learned_weights 0.6253, stacking 0.6502, threshold 0.3766, top_k 0.3923 | 10608640 | – |
| 2 | – | – | 0.0810 | 0.5281 | – | 11804672 | – |
| 3 | – | – | 147.3977 | – | backward_elimination 0.6603, best_party 0.3480, cost_aware 0.3265, diversity_selection 0.6840, dynamic_selection 0.7197, equal_weights 0.8889, exhaustive_selection 0.6736, forward_selection 0.7446, learned_weights 0.8182, stacking 0.7432, threshold 0.7123, top_k 0.6786 | 11370496 | – |
| 4 | – | – | 0.0683 | 0.4373 | – | 9039872 | – |
| 5 | – | – | 121.5185 | 0.4712 | – | – | – |
| 6 | – | – | 169.3348 | – | backward_elimination 0.4040, best_party 0.3676, cost_aware 0.3812, diversity_selection 0.3421, dynamic_selection 0.6234, equal_weights 0.6132, exhaustive_selection 0.3185, forward_selection 0.3717, learned_weights 0.6379, stacking 0.6263, threshold 0.3077, top_k 0.3067 | 11440128 | – |
| 7 | – | – | 120.7013 | 0.6017 | – | – | – |
| 8 | – | – | 0.0724 | 0.4029 | – | 6705152 | – |
| 9 | – | – | 150.4719 | 0.4393 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
