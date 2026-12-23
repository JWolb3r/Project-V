# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 2 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35878 | 0.52909 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36159 | 0.52564 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36159 | 0.52564 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36159 | 0.52564 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35609 | 0.54395 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33353 | 0.55535 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35005 | 0.54647 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36159 | 0.52564 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36159 | 0.52564 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35672 | 0.54494 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31724 | 0.55673 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35005 | 0.54647 |
| 3 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36159 | 0.52564 |
| 4 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36159 | 0.52564 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35135 | 0.52212 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35135 | 0.52212 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35135 | 0.52212 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34933 | 0.53856 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32877 | 0.54595 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34424 | 0.54135 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35135 | 0.52212 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35135 | 0.52212 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35068 | 0.53983 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31991 | 0.54874 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34424 | 0.54135 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35135 | 0.52212 |
| 7 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35135 | 0.52212 |
| 8 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35640 | 0.54338 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35878 | 0.52909 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35878 | 0.52909 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35640 | 0.54338 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33119 | 0.55037 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34980 | 0.54722 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35640 | 0.54338 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35640 | 0.54338 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35699 | 0.54574 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32310 | 0.55456 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34980 | 0.54722 |
| 9 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35640 | 0.54338 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.00866 | -0.00581 |
| 3 | backward_elimination | 8 | paired | -0.00953 | -0.01382 |
| 3 | best_party | 8 | paired | -0.00953 | -0.01382 |
| 3 | cost_aware | 8 | paired | -0.00953 | -0.01382 |
| 3 | diversity_selection | 8 | paired | -0.01503 | +0.00449 |
| 3 | dynamic_selection | 8 | paired | -0.03759 | +0.01589 |
| 3 | equal_weights | 8 | paired | -0.02107 | +0.00701 |
| 3 | exhaustive_selection | 8 | paired | -0.00953 | -0.01382 |
| 3 | forward_selection | 8 | paired | -0.00953 | -0.01382 |
| 3 | learned_weights | 8 | paired | -0.01440 | +0.00548 |
| 3 | stacking | 8 | paired | -0.05388 | +0.01727 |
| 3 | threshold | 8 | paired | -0.02107 | +0.00701 |
| 3 | top_k | 8 | paired | -0.00953 | -0.01382 |
| 4 | – | 8 | paired | -0.00953 | -0.01382 |
| 6 | backward_elimination | 1 | paired | -0.01649 | -0.01894 |
| 6 | best_party | 1 | paired | -0.01649 | -0.01894 |
| 6 | cost_aware | 1 | paired | -0.01649 | -0.01894 |
| 6 | diversity_selection | 1 | paired | -0.01851 | -0.00250 |
| 6 | dynamic_selection | 1 | paired | -0.03907 | +0.00489 |
| 6 | equal_weights | 1 | paired | -0.02360 | +0.00029 |
| 6 | exhaustive_selection | 1 | paired | -0.01649 | -0.01894 |
| 6 | forward_selection | 1 | paired | -0.01649 | -0.01894 |
| 6 | learned_weights | 1 | paired | -0.01716 | -0.00122 |
| 6 | stacking | 1 | paired | -0.04793 | +0.00768 |
| 6 | threshold | 1 | paired | -0.02360 | +0.00029 |
| 6 | top_k | 1 | paired | -0.01649 | -0.01894 |
| 7 | – | 1 | paired | -0.01649 | -0.01894 |
| 9 | backward_elimination | 5 | paired | -0.01105 | +0.00847 |
| 9 | best_party | 5 | paired | -0.00866 | -0.00581 |
| 9 | cost_aware | 5 | paired | -0.00866 | -0.00581 |
| 9 | diversity_selection | 5 | paired | -0.01105 | +0.00847 |
| 9 | dynamic_selection | 5 | paired | -0.03625 | +0.01547 |
| 9 | equal_weights | 5 | paired | -0.01765 | +0.01232 |
| 9 | exhaustive_selection | 5 | paired | -0.01105 | +0.00847 |
| 9 | forward_selection | 5 | paired | -0.01105 | +0.00847 |
| 9 | learned_weights | 5 | paired | -0.01045 | +0.01084 |
| 9 | stacking | 5 | paired | -0.04434 | +0.01966 |
| 9 | threshold | 5 | paired | -0.01765 | +0.01232 |
| 9 | top_k | 5 | paired | -0.01105 | +0.00847 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01156 | -0.01286 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01400 | +0.00503 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01236 | -0.00809 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01236 | -0.00809 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03764 | +0.01208 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01156 | -0.01286 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01486 | +0.00349 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02077 | +0.00654 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01156 | -0.01286 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01236 | -0.00809 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04872 | +0.01487 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02077 | +0.00654 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01236 | -0.00809 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.4408 | 57.0180 | – | – | – |
| 2 | – | – | 0.2768 | 22.4315 | – | 30629888 | – |
| 3 | – | – | 2.0307 | – | backward_elimination 25.5904, best_party 30.7673, cost_aware 26.9929, diversity_selection 54.8730, dynamic_selection 80.4933, equal_weights 80.7769, exhaustive_selection 27.7518, forward_selection 31.7857, learned_weights 81.2698, stacking 75.7063, threshold 85.7429, top_k 29.9473 | 94986240 | – |
| 4 | – | – | 0.2493 | 22.9805 | – | 29614080 | – |
| 5 | – | – | 3.3153 | 58.4977 | – | – | – |
| 6 | – | – | 1.9307 | – | backward_elimination 26.0185, best_party 23.9411, cost_aware 28.0774, diversity_selection 48.9629, dynamic_selection 84.0239, equal_weights 74.5970, exhaustive_selection 30.6645, forward_selection 24.9789, learned_weights 86.8097, stacking 81.0504, threshold 85.4992, top_k 23.0588 | 99332096 | – |
| 7 | – | – | 0.3602 | 23.2471 | – | 29831168 | – |
| 8 | – | – | 3.6879 | 59.7991 | – | – | – |
| 9 | – | – | 1.9940 | – | backward_elimination 48.6669, best_party 25.7941, cost_aware 26.3329, diversity_selection 53.5548, dynamic_selection 80.3412, equal_weights 76.1200, exhaustive_selection 51.5378, forward_selection 49.8342, learned_weights 67.0341, stacking 82.4422, threshold 80.9141, top_k 51.6836 | 95072256 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
