# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 2 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 3 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38984 | 0.73935 |
| 3 | forest-cover-type | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34188 | 0.72917 |
| 3 | forest-cover-type | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38984 | 0.73935 |
| 3 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38984 | 0.73935 |
| 3 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42686 | 0.74561 |
| 3 | forest-cover-type | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38984 | 0.73935 |
| 3 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38984 | 0.73935 |
| 3 | forest-cover-type | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38984 | 0.73935 |
| 3 | forest-cover-type | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34091 | 0.73002 |
| 3 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49710 | 0.75913 |
| 3 | forest-cover-type | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34188 | 0.72917 |
| 3 | forest-cover-type | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38984 | 0.73935 |
| 4 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 5 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 5 | forest-cover-type | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 5 | forest-cover-type | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 5 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39199 | 0.72716 |
| 5 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41122 | 0.73533 |
| 5 | forest-cover-type | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39199 | 0.72716 |
| 5 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 5 | forest-cover-type | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 5 | forest-cover-type | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73529 |
| 5 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41297 | 0.73533 |
| 5 | forest-cover-type | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 5 | forest-cover-type | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 6 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 6 | forest-cover-type | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 6 | forest-cover-type | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 6 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 6 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52011 | 0.79389 |
| 6 | forest-cover-type | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46411 | 0.78340 |
| 6 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 6 | forest-cover-type | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 6 | forest-cover-type | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52103 | 0.79548 |
| 6 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.56101 | 0.79674 |
| 6 | forest-cover-type | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 6 | forest-cover-type | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52208 | 0.79544 |
| 7 | forest-cover-type | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26273 | 0.56009 |
| 8 | forest-cover-type | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41112 | 0.73527 |
| 9 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.05690 | -0.01079 |
| 3 | backward_elimination | 9 | paired | +0.29618 | +0.25175 |
| 3 | best_party | 9 | paired | +0.24823 | +0.24157 |
| 3 | cost_aware | 9 | paired | +0.29618 | +0.25175 |
| 3 | diversity_selection | 9 | paired | +0.29618 | +0.25175 |
| 3 | dynamic_selection | 9 | paired | +0.33321 | +0.25801 |
| 3 | equal_weights | 9 | paired | +0.29618 | +0.25175 |
| 3 | exhaustive_selection | 9 | paired | +0.29618 | +0.25175 |
| 3 | forward_selection | 9 | paired | +0.29618 | +0.25175 |
| 3 | learned_weights | 9 | paired | +0.24725 | +0.24242 |
| 3 | stacking | 9 | paired | +0.40345 | +0.27152 |
| 3 | threshold | 9 | paired | +0.24823 | +0.24157 |
| 3 | top_k | 9 | paired | +0.29618 | +0.25175 |
| 5 | backward_elimination | 2 | paired | +0.06577 | -0.01040 |
| 5 | best_party | 2 | paired | +0.06577 | -0.01040 |
| 5 | cost_aware | 2 | paired | +0.06577 | -0.01040 |
| 5 | diversity_selection | 2 | paired | +0.04664 | -0.01851 |
| 5 | dynamic_selection | 2 | paired | +0.06587 | -0.01034 |
| 5 | equal_weights | 2 | paired | +0.04664 | -0.01851 |
| 5 | exhaustive_selection | 2 | paired | +0.06577 | -0.01040 |
| 5 | forward_selection | 2 | paired | +0.06577 | -0.01040 |
| 5 | learned_weights | 2 | paired | +0.06577 | -0.01038 |
| 5 | stacking | 2 | paired | +0.06762 | -0.01034 |
| 5 | threshold | 2 | paired | +0.06577 | -0.01040 |
| 5 | top_k | 2 | paired | +0.06577 | -0.01040 |
| 6 | backward_elimination | 4 | paired | +0.05690 | -0.01079 |
| 6 | best_party | 4 | paired | +0.05690 | -0.01079 |
| 6 | cost_aware | 4 | paired | +0.05690 | -0.01079 |
| 6 | diversity_selection | 4 | paired | +0.05690 | -0.01079 |
| 6 | dynamic_selection | 4 | paired | +0.05494 | -0.01234 |
| 6 | equal_weights | 4 | paired | -0.00107 | -0.02283 |
| 6 | exhaustive_selection | 4 | paired | +0.05690 | -0.01079 |
| 6 | forward_selection | 4 | paired | +0.05690 | -0.01079 |
| 6 | learned_weights | 4 | paired | +0.05585 | -0.01075 |
| 6 | stacking | 4 | paired | +0.09583 | -0.00948 |
| 6 | threshold | 4 | paired | +0.05690 | -0.01079 |
| 6 | top_k | 4 | paired | +0.05690 | -0.01079 |
| 7 | – | 9 | paired | +0.16908 | +0.07249 |
| 8 | – | 2 | paired | +0.06577 | -0.01040 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.13962 | +0.07685 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.13962 | +0.07685 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.18896 | +0.08390 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12363 | +0.07346 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12296 | +0.07376 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.13324 | +0.07415 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.13962 | +0.07685 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12363 | +0.07346 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.11392 | +0.07014 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.13962 | +0.07685 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.15134 | +0.07844 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.13962 | +0.07685 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.09725 | +0.01710 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1766 | 0.8024 | – | 16293888 | – |
| 2 | – | – | 548.7973 | 0.7466 | – | – | – |
| 3 | – | – | 1027.6896 | – | backward_elimination 0.9925, best_party 0.4067, cost_aware 0.7371, diversity_selection 0.7293, dynamic_selection 0.6446, equal_weights 0.8905, exhaustive_selection 0.9603, forward_selection 0.7567, learned_weights 0.8432, stacking 0.6148, threshold 0.2996, top_k 0.6668 | 17879040 | – |
| 4 | – | – | 536.1096 | 0.7758 | – | – | – |
| 5 | – | – | 547.6877 | – | backward_elimination 0.4401, best_party 0.3764, cost_aware 0.4076, diversity_selection 0.7089, dynamic_selection 0.6093, equal_weights 0.5874, exhaustive_selection 0.5554, forward_selection 0.3764, learned_weights 0.6784, stacking 0.8200, threshold 0.3843, top_k 0.3717 | 20398080 | – |
| 6 | – | – | 1039.8311 | – | backward_elimination 0.5125, best_party 0.4336, cost_aware 0.3679, diversity_selection 0.3594, dynamic_selection 0.7780, equal_weights 0.7443, exhaustive_selection 0.3237, forward_selection 0.2957, learned_weights 0.8538, stacking 0.7422, threshold 0.4321, top_k 0.3868 | 20525056 | – |
| 7 | – | – | 0.1636 | 0.8598 | – | 11898880 | – |
| 8 | – | – | 0.1584 | 0.6368 | – | 15151104 | – |
| 9 | – | – | 21.1157 | 0.8996 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
