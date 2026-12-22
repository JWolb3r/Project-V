# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87865 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87865 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88919 | 0.99949 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87083 | 0.99944 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87971 | 0.99946 |
| 2 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73052 | 0.99902 |
| 5 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83312 | 0.99914 |
| 7 | credit-card-fraud | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87865 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83312 | 0.99914 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82726 | 0.99932 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85468 | 0.99937 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84661 | 0.99933 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87890 | 0.99947 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87586 | 0.99946 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.01063 | +0.00005 |
| 1 | best_party | 2 | paired | +0.00957 | +0.00004 |
| 1 | cost_aware | 2 | paired | +0.00957 | +0.00004 |
| 1 | diversity_selection | 2 | paired | +0.01063 | +0.00005 |
| 1 | dynamic_selection | 2 | paired | +0.00982 | +0.00007 |
| 1 | equal_weights | 2 | paired | +0.01063 | +0.00005 |
| 1 | exhaustive_selection | 2 | paired | +0.01063 | +0.00005 |
| 1 | forward_selection | 2 | paired | +0.01063 | +0.00005 |
| 1 | learned_weights | 2 | paired | +0.02010 | +0.00009 |
| 1 | stacking | 2 | paired | +0.00175 | +0.00004 |
| 1 | threshold | 2 | paired | +0.01063 | +0.00005 |
| 1 | top_k | 2 | paired | +0.01063 | +0.00005 |
| 4 | – | 5 | paired | -0.13856 | -0.00039 |
| 6 | – | 3 | paired | -0.03596 | -0.00026 |
| 7 | – | 2 | paired | +0.00957 | +0.00004 |
| 8 | backward_elimination | 3 | paired | +0.00982 | +0.00007 |
| 8 | best_party | 3 | paired | -0.03596 | -0.00026 |
| 8 | cost_aware | 3 | paired | +0.00982 | +0.00007 |
| 8 | diversity_selection | 3 | paired | +0.00982 | +0.00007 |
| 8 | dynamic_selection | 3 | paired | -0.04182 | -0.00009 |
| 8 | equal_weights | 3 | paired | +0.00982 | +0.00007 |
| 8 | exhaustive_selection | 3 | paired | +0.00982 | +0.00007 |
| 8 | forward_selection | 3 | paired | +0.00982 | +0.00007 |
| 8 | learned_weights | 3 | paired | -0.01440 | -0.00004 |
| 8 | stacking | 3 | paired | -0.02247 | -0.00007 |
| 8 | threshold | 3 | paired | +0.00982 | +0.00007 |
| 8 | top_k | 3 | paired | +0.00982 | +0.00007 |
| 9 | backward_elimination | 5 | paired | +0.00482 | +0.00002 |
| 9 | best_party | 5 | paired | +0.00482 | +0.00002 |
| 9 | cost_aware | 5 | paired | +0.00482 | +0.00002 |
| 9 | diversity_selection | 5 | paired | +0.00482 | +0.00002 |
| 9 | dynamic_selection | 5 | paired | -0.06371 | -0.00014 |
| 9 | equal_weights | 5 | paired | -0.01025 | +0.00002 |
| 9 | exhaustive_selection | 5 | paired | +0.00482 | +0.00002 |
| 9 | forward_selection | 5 | paired | +0.00482 | +0.00002 |
| 9 | learned_weights | 5 | paired | +0.00482 | +0.00002 |
| 9 | stacking | 5 | paired | +0.00678 | +0.00005 |
| 9 | threshold | 5 | paired | +0.00482 | +0.00002 |
| 9 | top_k | 5 | paired | +0.00482 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00351 | +0.00002 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05499 | -0.00020 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00340 | +0.00005 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03190 | -0.00005 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00465 | +0.00001 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00842 | +0.00005 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00807 | +0.00004 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00719 | -0.00007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2271 | – | backward_elimination 0.1737, best_party 0.0817, cost_aware 0.0865, diversity_selection 0.1737, dynamic_selection 0.1791, equal_weights 0.1902, exhaustive_selection 0.1741, forward_selection 0.1711, learned_weights 0.1696, stacking 0.1658, threshold 0.1634, top_k 0.1620 | – | – |
| 2 | – | – | 2.1440 | 0.1693 | – | – | – |
| 3 | – | – | 2.0001 | 0.1623 | – | – | – |
| 4 | – | – | 0.0133 | 0.1386 | – | – | – |
| 5 | – | – | 1.9292 | 0.1410 | – | – | – |
| 6 | – | – | 0.0139 | 0.1413 | – | – | – |
| 7 | – | – | 0.0196 | 0.1802 | – | – | – |
| 8 | – | – | 2.0558 | – | backward_elimination 0.1650, best_party 0.0835, cost_aware 0.1682, diversity_selection 0.1677, dynamic_selection 0.1699, equal_weights 0.1627, exhaustive_selection 0.1665, forward_selection 0.1699, learned_weights 0.1635, stacking 0.1758, threshold 0.1671, top_k 0.1663 | – | – |
| 9 | – | – | 2.0418 | – | backward_elimination 0.0853, best_party 0.0819, cost_aware 0.0825, diversity_selection 0.0842, dynamic_selection 0.1722, equal_weights 0.1686, exhaustive_selection 0.0815, forward_selection 0.0835, learned_weights 0.1552, stacking 0.1645, threshold 0.0867, top_k 0.0832 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
