# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 4 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.93221 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | +0.00979 | +0.00877 |
| 3 | backward_elimination | 4 | paired | +0.01034 | +0.00877 |
| 3 | best_party | 4 | paired | -0.00812 | -0.00877 |
| 3 | cost_aware | 4 | paired | -0.00812 | -0.00877 |
| 3 | diversity_selection | 4 | paired | +0.01970 | +0.01754 |
| 3 | dynamic_selection | 4 | paired | +0.01034 | +0.00877 |
| 3 | equal_weights | 4 | paired | +0.01970 | +0.01754 |
| 3 | exhaustive_selection | 4 | paired | +0.01034 | +0.00877 |
| 3 | forward_selection | 4 | paired | +0.01970 | +0.01754 |
| 3 | learned_weights | 4 | paired | -0.02775 | -0.02632 |
| 3 | stacking | 4 | paired | +0.00991 | +0.00877 |
| 3 | threshold | 4 | paired | +0.01970 | +0.01754 |
| 3 | top_k | 4 | paired | +0.01970 | +0.01754 |
| 6 | – | 4 | paired | -0.01937 | -0.01754 |
| 7 | – | 1 | paired | -0.02883 | -0.02632 |
| 8 | backward_elimination | 1 | paired | +0.00020 | +0.00000 |
| 8 | best_party | 1 | paired | +0.00020 | +0.00000 |
| 8 | cost_aware | 1 | paired | +0.00020 | +0.00000 |
| 8 | diversity_selection | 1 | paired | -0.01904 | -0.01754 |
| 8 | dynamic_selection | 1 | paired | -0.00968 | -0.00877 |
| 8 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 1 | paired | +0.00020 | +0.00000 |
| 8 | forward_selection | 1 | paired | +0.00020 | +0.00000 |
| 8 | learned_weights | 1 | paired | +0.00020 | +0.00000 |
| 8 | stacking | 1 | paired | -0.01865 | -0.01754 |
| 8 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 1 | paired | +0.00020 | +0.00000 |
| 9 | backward_elimination | 5 | paired | +0.00979 | +0.00877 |
| 9 | best_party | 5 | paired | +0.00979 | +0.00877 |
| 9 | cost_aware | 5 | paired | +0.00979 | +0.00877 |
| 9 | diversity_selection | 5 | paired | +0.00979 | +0.00877 |
| 9 | dynamic_selection | 5 | paired | +0.00979 | +0.00877 |
| 9 | equal_weights | 5 | paired | +0.00979 | +0.00877 |
| 9 | exhaustive_selection | 5 | paired | +0.00979 | +0.00877 |
| 9 | forward_selection | 5 | paired | +0.00979 | +0.00877 |
| 9 | learned_weights | 5 | paired | +0.00979 | +0.00877 |
| 9 | stacking | 5 | paired | +0.00979 | +0.00877 |
| 9 | threshold | 5 | paired | +0.00979 | +0.00877 |
| 9 | top_k | 5 | paired | +0.00979 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00062 | +0.00000 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00592 | -0.00585 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00677 | +0.00585 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01280 | -0.01170 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00677 | +0.00585 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00348 | +0.00292 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00062 | +0.00000 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00983 | +0.00877 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00348 | +0.00292 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00035 | +0.00000 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00983 | +0.00877 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00990 | +0.00877 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00990 | +0.00877 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0062 | 0.0011 | – | – | – |
| 2 | – | – | 0.0015 | 0.0019 | – | – | – |
| 3 | – | – | 0.0232 | – | backward_elimination 0.0040, best_party 0.0018, cost_aware 0.0017, diversity_selection 0.0046, dynamic_selection 0.0050, equal_weights 0.0050, exhaustive_selection 0.0033, forward_selection 0.0046, learned_weights 0.0045, stacking 0.0054, threshold 0.0049, top_k 0.0049 | – | – |
| 4 | – | – | 0.0056 | 0.0010 | – | – | – |
| 5 | – | – | 0.0070 | 0.0012 | – | – | – |
| 6 | – | – | 0.0015 | 0.0018 | – | – | – |
| 7 | – | – | 0.0024 | 0.0026 | – | – | – |
| 8 | – | – | 0.0219 | – | backward_elimination 0.0022, best_party 0.0019, cost_aware 0.0018, diversity_selection 0.0031, dynamic_selection 0.0045, equal_weights 0.0050, exhaustive_selection 0.0019, forward_selection 0.0018, learned_weights 0.0046, stacking 0.0045, threshold 0.0045, top_k 0.0018 | – | – |
| 9 | – | – | 0.0230 | – | backward_elimination 0.0033, best_party 0.0020, cost_aware 0.0018, diversity_selection 0.0032, dynamic_selection 0.0046, equal_weights 0.0045, exhaustive_selection 0.0031, forward_selection 0.0031, learned_weights 0.0048, stacking 0.0046, threshold 0.0046, top_k 0.0035 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
