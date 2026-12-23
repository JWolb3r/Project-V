# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89663 | 0.90461 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88450 | 0.89283 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88450 | 0.89283 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89663 | 0.90461 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89814 | 0.90617 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89986 | 0.90784 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89663 | 0.90461 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89663 | 0.90461 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88792 | 0.89617 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90113 | 0.90911 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89986 | 0.90784 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89663 | 0.90461 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89756 | 0.90560 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88623 | 0.89477 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88623 | 0.89477 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89756 | 0.90560 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90024 | 0.90874 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90011 | 0.90853 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89756 | 0.90560 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89756 | 0.90560 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88921 | 0.89758 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89886 | 0.90712 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90011 | 0.90853 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89756 | 0.90560 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88623 | 0.89477 |
| 6 | unsw-nb15-binary | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90080 | 0.90920 |
| 7 | unsw-nb15-binary | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.90026 | 0.90858 |
| 8 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90463 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89018 | 0.89813 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89018 | 0.89813 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90463 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89843 | 0.90642 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90337 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90463 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90463 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89018 | 0.89813 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89801 | 0.90596 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89531 | 0.90337 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89672 | 0.90463 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00582 | +0.00565 |
| 2 | best_party | 1 | paired | -0.00631 | -0.00614 |
| 2 | cost_aware | 1 | paired | -0.00631 | -0.00614 |
| 2 | diversity_selection | 1 | paired | +0.00582 | +0.00565 |
| 2 | dynamic_selection | 1 | paired | +0.00732 | +0.00720 |
| 2 | equal_weights | 1 | paired | +0.00904 | +0.00887 |
| 2 | exhaustive_selection | 1 | paired | +0.00582 | +0.00565 |
| 2 | forward_selection | 1 | paired | +0.00582 | +0.00565 |
| 2 | learned_weights | 1 | paired | -0.00289 | -0.00279 |
| 2 | stacking | 1 | paired | +0.01031 | +0.01015 |
| 2 | threshold | 1 | paired | +0.00904 | +0.00887 |
| 2 | top_k | 1 | paired | +0.00582 | +0.00565 |
| 3 | backward_elimination | 8 | paired | +0.00762 | +0.00743 |
| 3 | best_party | 8 | paired | -0.00371 | -0.00340 |
| 3 | cost_aware | 8 | paired | -0.00371 | -0.00340 |
| 3 | diversity_selection | 8 | paired | +0.00762 | +0.00743 |
| 3 | dynamic_selection | 8 | paired | +0.01030 | +0.01057 |
| 3 | equal_weights | 8 | paired | +0.01016 | +0.01036 |
| 3 | exhaustive_selection | 8 | paired | +0.00762 | +0.00743 |
| 3 | forward_selection | 8 | paired | +0.00762 | +0.00743 |
| 3 | learned_weights | 8 | paired | -0.00073 | -0.00059 |
| 3 | stacking | 8 | paired | +0.00891 | +0.00896 |
| 3 | threshold | 8 | paired | +0.01016 | +0.01036 |
| 3 | top_k | 8 | paired | +0.00762 | +0.00743 |
| 5 | – | 8 | paired | -0.00371 | -0.00340 |
| 6 | – | 4 | paired | +0.01051 | +0.01070 |
| 7 | – | 1 | paired | +0.00944 | +0.00962 |
| 9 | backward_elimination | 4 | paired | +0.00644 | +0.00614 |
| 9 | best_party | 4 | paired | -0.00011 | -0.00037 |
| 9 | cost_aware | 4 | paired | -0.00011 | -0.00037 |
| 9 | diversity_selection | 4 | paired | +0.00644 | +0.00614 |
| 9 | dynamic_selection | 4 | paired | +0.00814 | +0.00793 |
| 9 | equal_weights | 4 | paired | +0.00503 | +0.00488 |
| 9 | exhaustive_selection | 4 | paired | +0.00644 | +0.00614 |
| 9 | forward_selection | 4 | paired | +0.00644 | +0.00614 |
| 9 | learned_weights | 4 | paired | -0.00011 | -0.00037 |
| 9 | stacking | 4 | paired | +0.00773 | +0.00747 |
| 9 | threshold | 4 | paired | +0.00503 | +0.00488 |
| 9 | top_k | 4 | paired | +0.00644 | +0.00614 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00662 | +0.00641 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00859 | +0.00857 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00662 | +0.00641 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00541 | +0.00564 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00338 | -0.00330 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00338 | -0.00330 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00808 | +0.00804 |
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00808 | +0.00804 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00124 | -0.00125 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00662 | +0.00641 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00898 | +0.00886 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00662 | +0.00641 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00662 | +0.00641 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3981 | 0.5914 | – | – | – |
| 2 | – | – | 2.1604 | – | backward_elimination 0.8553, best_party 0.3939, cost_aware 0.3950, diversity_selection 0.7780, dynamic_selection 1.1893, equal_weights 1.1687, exhaustive_selection 0.7896, forward_selection 0.8033, learned_weights 1.2217, stacking 1.2072, threshold 1.1898, top_k 0.7999 | – | – |
| 3 | – | – | 2.3029 | – | backward_elimination 0.7913, best_party 0.3997, cost_aware 0.4011, diversity_selection 0.7822, dynamic_selection 1.1719, equal_weights 1.1503, exhaustive_selection 0.8234, forward_selection 0.8013, learned_weights 1.1598, stacking 1.1868, threshold 1.1840, top_k 0.7837 | – | – |
| 4 | – | – | 2.4786 | 0.5590 | – | – | – |
| 5 | – | – | 0.0093 | 0.5494 | – | – | – |
| 6 | – | – | 0.0097 | 0.4581 | – | – | – |
| 7 | – | – | 0.0086 | 0.4712 | – | – | – |
| 8 | – | – | 2.5581 | 0.6092 | – | – | – |
| 9 | – | – | 2.2825 | – | backward_elimination 0.8243, best_party 0.4000, cost_aware 0.4366, diversity_selection 0.7977, dynamic_selection 1.1677, equal_weights 1.1818, exhaustive_selection 0.8373, forward_selection 0.7838, learned_weights 1.1981, stacking 1.2418, threshold 1.2157, top_k 0.7899 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
