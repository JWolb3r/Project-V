# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 2 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.74888 | 0.98413 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.79445 | 0.98594 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84916 | 0.98850 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83742 | 0.98794 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 3 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85589 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77391 | 0.98519 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81010 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84694 | 0.98831 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83893 | 0.98787 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 4 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 5 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 6 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.74344 | 0.98369 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.76665 | 0.98494 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.80427 | 0.98656 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.84655 | 0.98838 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83742 | 0.98794 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85068 | 0.98856 |
| 8 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85678 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.71786 | 0.98281 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | +0.01032 | +0.00050 |
| 3 | best_party | 2 | paired | +0.01032 | +0.00050 |
| 3 | cost_aware | 2 | paired | +0.01032 | +0.00050 |
| 3 | diversity_selection | 2 | paired | +0.01032 | +0.00050 |
| 3 | dynamic_selection | 2 | paired | -0.09669 | -0.00425 |
| 3 | equal_weights | 2 | paired | -0.05112 | -0.00244 |
| 3 | exhaustive_selection | 2 | paired | +0.01032 | +0.00050 |
| 3 | forward_selection | 2 | paired | +0.01032 | +0.00050 |
| 3 | learned_weights | 2 | paired | +0.00359 | +0.00013 |
| 3 | stacking | 2 | paired | -0.00815 | -0.00044 |
| 3 | threshold | 2 | paired | +0.01032 | +0.00050 |
| 3 | top_k | 2 | paired | +0.01032 | +0.00050 |
| 4 | backward_elimination | 1 | paired | +0.00876 | +0.00019 |
| 4 | best_party | 1 | paired | +0.00876 | +0.00019 |
| 4 | cost_aware | 1 | paired | +0.00876 | +0.00019 |
| 4 | diversity_selection | 1 | paired | +0.00876 | +0.00019 |
| 4 | dynamic_selection | 1 | paired | -0.07412 | -0.00350 |
| 4 | equal_weights | 1 | paired | -0.03793 | -0.00200 |
| 4 | exhaustive_selection | 1 | paired | +0.00876 | +0.00019 |
| 4 | forward_selection | 1 | paired | +0.00876 | +0.00019 |
| 4 | learned_weights | 1 | paired | -0.00108 | -0.00038 |
| 4 | stacking | 1 | paired | -0.00909 | -0.00081 |
| 4 | threshold | 1 | paired | +0.00876 | +0.00019 |
| 4 | top_k | 1 | paired | +0.00876 | +0.00019 |
| 6 | – | 5 | paired | -0.09735 | -0.00450 |
| 7 | backward_elimination | 5 | paired | +0.00989 | +0.00038 |
| 7 | best_party | 5 | paired | +0.00989 | +0.00038 |
| 7 | cost_aware | 5 | paired | +0.00989 | +0.00038 |
| 7 | diversity_selection | 5 | paired | +0.00989 | +0.00038 |
| 7 | dynamic_selection | 5 | paired | -0.07414 | -0.00325 |
| 7 | equal_weights | 5 | paired | -0.03652 | -0.00162 |
| 7 | exhaustive_selection | 5 | paired | +0.00989 | +0.00038 |
| 7 | forward_selection | 5 | paired | +0.00989 | +0.00038 |
| 7 | learned_weights | 5 | paired | +0.00576 | +0.00019 |
| 7 | stacking | 5 | paired | -0.00337 | -0.00025 |
| 7 | threshold | 5 | paired | +0.00989 | +0.00038 |
| 7 | top_k | 5 | paired | +0.00989 | +0.00038 |
| 8 | – | 1 | paired | +0.00876 | +0.00019 |
| 9 | – | 2 | paired | -0.12771 | -0.00556 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00687 | -0.00050 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00275 | -0.00002 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07210 | -0.00329 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08165 | -0.00367 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04186 | -0.00202 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 40.3327 | 0.0659 | – | – | – |
| 2 | – | – | 40.3915 | 0.0660 | – | – | – |
| 3 | – | – | 85.8058 | – | backward_elimination 0.0362, best_party 0.0535, cost_aware 0.0345, diversity_selection 0.0306, dynamic_selection 0.0633, equal_weights 0.0601, exhaustive_selection 0.0296, forward_selection 0.0279, learned_weights 0.0556, stacking 0.0559, threshold 0.0303, top_k 0.0321 | – | – |
| 4 | – | – | 27.0201 | – | backward_elimination 0.0469, best_party 0.0341, cost_aware 0.0312, diversity_selection 0.0300, dynamic_selection 0.0593, equal_weights 0.0568, exhaustive_selection 0.0285, forward_selection 0.0277, learned_weights 0.0567, stacking 0.0566, threshold 0.0281, top_k 0.0279 | – | – |
| 5 | – | – | 49.7550 | 0.0905 | – | – | – |
| 6 | – | – | 0.0100 | 0.0403 | – | – | – |
| 7 | – | – | 48.9226 | – | backward_elimination 0.0282, best_party 0.0277, cost_aware 0.0274, diversity_selection 0.0309, dynamic_selection 0.0593, equal_weights 0.0555, exhaustive_selection 0.0303, forward_selection 0.0293, learned_weights 0.0833, stacking 0.0696, threshold 0.0324, top_k 0.0325 | – | – |
| 8 | – | – | 0.0258 | 0.0383 | – | – | – |
| 9 | – | – | 0.0089 | 0.0376 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
