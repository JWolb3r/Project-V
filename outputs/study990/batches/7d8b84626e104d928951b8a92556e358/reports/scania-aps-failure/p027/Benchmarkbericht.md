# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98487 |
| 2 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78538 | 0.98444 |
| 3 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79329 | 0.98481 |
| 4 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79802 | 0.98506 |
| 5 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77034 | 0.98337 |
| 6 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83268 | 0.98706 |
| 7 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 8 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79142 | 0.98475 |
| 9 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80852 | 0.98556 |
| 10 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79416 | 0.98500 |
| 11 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.75490 | 0.98237 |
| 12 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 13 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77034 | 0.98337 |
| 14 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 15 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78738 | 0.98425 |
| 16 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80216 | 0.98525 |
| 17 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81509 | 0.98613 |
| 18 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82398 | 0.98675 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 12 | paired | -0.09235 | -0.00538 |
| 2 | – | 14 | paired | -0.09316 | -0.00531 |
| 3 | – | 14 | paired | -0.08525 | -0.00494 |
| 4 | – | 7 | paired | -0.07913 | -0.00469 |
| 5 | – | 14 | paired | -0.10820 | -0.00638 |
| 6 | – | 7 | paired | -0.04447 | -0.00269 |
| 8 | – | 7 | paired | -0.08573 | -0.00500 |
| 9 | – | 14 | paired | -0.07003 | -0.00419 |
| 10 | – | 12 | paired | -0.09063 | -0.00525 |
| 11 | – | 12 | paired | -0.12989 | -0.00787 |
| 13 | – | 7 | paired | -0.10681 | -0.00638 |
| 15 | – | 7 | paired | -0.08977 | -0.00550 |
| 16 | – | 12 | paired | -0.08263 | -0.00500 |
| 17 | – | 14 | paired | -0.06345 | -0.00362 |
| 18 | – | 12 | paired | -0.06081 | -0.00350 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06895 | -0.00408 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07134 | -0.00421 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.09485 | -0.00554 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10995 | -0.00652 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08234 | -0.00488 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3072 | 0.0754 | – | 3518464 | – |
| 2 | – | – | 0.2943 | 0.0901 | – | 5824512 | – |
| 3 | – | – | 0.3518 | 0.0895 | – | 23355392 | – |
| 4 | – | – | 0.3862 | 0.0792 | – | 23879680 | – |
| 5 | – | – | 0.3377 | 0.0878 | – | 3796992 | – |
| 6 | – | – | 0.3786 | 0.0695 | – | 4755456 | – |
| 7 | – | – | 4.5113 | 0.2471 | – | – | – |
| 8 | – | – | 0.2805 | 0.0888 | – | 4423680 | – |
| 9 | – | – | 0.4139 | 0.1123 | – | 5410816 | – |
| 10 | – | – | 0.4741 | 0.0801 | – | 3444736 | – |
| 11 | – | – | 0.2731 | 0.0677 | – | 3489792 | – |
| 12 | – | – | 3.8536 | 0.3224 | – | – | – |
| 13 | – | – | 0.4569 | 0.0704 | – | 4517888 | – |
| 14 | – | – | 3.6358 | 0.3877 | – | – | – |
| 15 | – | – | 0.3887 | 0.0794 | – | 4419584 | – |
| 16 | – | – | 0.3451 | 0.0767 | – | 20144128 | – |
| 17 | – | – | 0.4722 | 0.0944 | – | 5074944 | – |
| 18 | – | – | 0.2803 | 0.0775 | – | 3162112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
