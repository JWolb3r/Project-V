# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36998 | 0.69551 |
| 1 | forest-cover-type | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36998 | 0.69551 |
| 1 | forest-cover-type | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36998 | 0.69551 |
| 1 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35622 | 0.69502 |
| 1 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34837 | 0.69118 |
| 1 | forest-cover-type | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26925 | 0.64104 |
| 1 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36998 | 0.69551 |
| 1 | forest-cover-type | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36998 | 0.69551 |
| 1 | forest-cover-type | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36986 | 0.69560 |
| 1 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43001 | 0.71501 |
| 1 | forest-cover-type | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36998 | 0.69551 |
| 1 | forest-cover-type | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36998 | 0.69551 |
| 2 | forest-cover-type | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19501 | 0.53718 |
| 3 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 4 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 5 | forest-cover-type | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30403 | 0.59038 |
| 6 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 7 | forest-cover-type | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21681 | 0.54208 |
| 8 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 8 | forest-cover-type | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 8 | forest-cover-type | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 8 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 8 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41324 | 0.73135 |
| 8 | forest-cover-type | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29248 | 0.68315 |
| 8 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 8 | forest-cover-type | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 8 | forest-cover-type | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47573 | 0.73570 |
| 8 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58749 | 0.75121 |
| 8 | forest-cover-type | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 8 | forest-cover-type | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47682 | 0.73551 |
| 9 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34310 | 0.68083 |
| 9 | forest-cover-type | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34310 | 0.68083 |
| 9 | forest-cover-type | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34310 | 0.68083 |
| 9 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34021 | 0.69450 |
| 9 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34913 | 0.69809 |
| 9 | forest-cover-type | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29086 | 0.66662 |
| 9 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34310 | 0.68083 |
| 9 | forest-cover-type | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34310 | 0.68083 |
| 9 | forest-cover-type | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34317 | 0.68340 |
| 9 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51287 | 0.72756 |
| 9 | forest-cover-type | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34310 | 0.68083 |
| 9 | forest-cover-type | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34310 | 0.68083 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.09520 | -0.11072 |
| 1 | best_party | 4 | paired | -0.09520 | -0.11072 |
| 1 | cost_aware | 4 | paired | -0.09520 | -0.11072 |
| 1 | diversity_selection | 4 | paired | -0.10896 | -0.11121 |
| 1 | dynamic_selection | 4 | paired | -0.11681 | -0.11505 |
| 1 | equal_weights | 4 | paired | -0.19593 | -0.16519 |
| 1 | exhaustive_selection | 4 | paired | -0.09520 | -0.11072 |
| 1 | forward_selection | 4 | paired | -0.09520 | -0.11072 |
| 1 | learned_weights | 4 | paired | -0.09532 | -0.11063 |
| 1 | stacking | 4 | paired | -0.03517 | -0.09122 |
| 1 | threshold | 4 | paired | -0.09520 | -0.11072 |
| 1 | top_k | 4 | paired | -0.09520 | -0.11072 |
| 2 | – | 4 | paired | -0.27017 | -0.26905 |
| 5 | – | 6 | paired | +0.21038 | +0.10278 |
| 7 | – | 3 | paired | -0.12854 | -0.20359 |
| 8 | backward_elimination | 3 | paired | +0.13147 | -0.01015 |
| 8 | best_party | 3 | paired | +0.13147 | -0.01015 |
| 8 | cost_aware | 3 | paired | +0.13147 | -0.01015 |
| 8 | diversity_selection | 3 | paired | +0.13147 | -0.01015 |
| 8 | dynamic_selection | 3 | paired | +0.06789 | -0.01432 |
| 8 | equal_weights | 3 | paired | -0.05287 | -0.06252 |
| 8 | exhaustive_selection | 3 | paired | +0.13147 | -0.01015 |
| 8 | forward_selection | 3 | paired | +0.13147 | -0.01015 |
| 8 | learned_weights | 3 | paired | +0.13038 | -0.00997 |
| 8 | stacking | 3 | paired | +0.24214 | +0.00554 |
| 8 | threshold | 3 | paired | +0.13147 | -0.01015 |
| 8 | top_k | 3 | paired | +0.13147 | -0.01015 |
| 9 | backward_elimination | 6 | paired | +0.24945 | +0.19322 |
| 9 | best_party | 6 | paired | +0.24945 | +0.19322 |
| 9 | cost_aware | 6 | paired | +0.24945 | +0.19322 |
| 9 | diversity_selection | 6 | paired | +0.24656 | +0.20690 |
| 9 | dynamic_selection | 6 | paired | +0.25548 | +0.21049 |
| 9 | equal_weights | 6 | paired | +0.19721 | +0.17901 |
| 9 | exhaustive_selection | 6 | paired | +0.24945 | +0.19322 |
| 9 | forward_selection | 6 | paired | +0.24945 | +0.19322 |
| 9 | learned_weights | 6 | paired | +0.24952 | +0.19580 |
| 9 | stacking | 6 | paired | +0.41921 | +0.23996 |
| 9 | threshold | 6 | paired | +0.24945 | +0.19322 |
| 9 | top_k | 6 | paired | +0.24945 | +0.19322 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08969 | +0.02851 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09486 | +0.02507 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09524 | +0.02412 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09524 | +0.02412 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06278 | -0.12329 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09524 | +0.02412 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01720 | -0.01623 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09524 | +0.02412 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09524 | +0.02412 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.20873 | +0.05143 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09524 | +0.02412 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09524 | +0.02412 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06885 | +0.02704 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2158.1226 | – | backward_elimination 0.4302, best_party 0.2997, cost_aware 0.3552, diversity_selection 0.6086, dynamic_selection 1.8414, equal_weights 1.9138, exhaustive_selection 0.3709, forward_selection 0.2828, learned_weights 1.6049, stacking 1.6102, threshold 0.3094, top_k 0.3310 | 20082688 | – |
| 2 | – | – | 0.1801 | 0.6764 | – | 16502784 | – |
| 3 | – | – | 491.6197 | 1.2725 | – | – | – |
| 4 | – | – | 2453.8069 | 0.7540 | – | – | – |
| 5 | – | – | 0.2027 | 0.8512 | – | 15671296 | – |
| 6 | – | – | 17.8079 | 0.7721 | – | – | – |
| 7 | – | – | 0.1543 | 0.5930 | – | 16740352 | – |
| 8 | – | – | 2156.4798 | – | backward_elimination 0.3428, best_party 0.3932, cost_aware 0.3987, diversity_selection 0.4190, dynamic_selection 1.5742, equal_weights 1.6041, exhaustive_selection 0.3409, forward_selection 0.3648, learned_weights 1.5291, stacking 1.5535, threshold 0.2876, top_k 0.2933 | 21041152 | – |
| 9 | – | – | 2258.8249 | – | backward_elimination 0.3094, best_party 0.3555, cost_aware 0.4135, diversity_selection 0.7494, dynamic_selection 1.8789, equal_weights 1.8416, exhaustive_selection 0.5081, forward_selection 0.4371, learned_weights 1.9232, stacking 2.4037, threshold 0.5414, top_k 0.4734 | 19365888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
