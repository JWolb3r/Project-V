# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83484 | 0.98725 |
| 2 | scania-aps-failure | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84296 | 0.98750 |
| 3 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 4 | scania-aps-failure | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86774 | 0.98925 |
| 5 | scania-aps-failure | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.86834 | 0.98906 |
| 6 | scania-aps-failure | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.84575 | 0.98750 |
| 7 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 8 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 9 | scania-aps-failure | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.83722 | 0.98706 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.04995 | -0.00300 |
| 2 | – | 8 | paired | -0.03558 | -0.00225 |
| 4 | – | 3 | paired | -0.00941 | -0.00050 |
| 5 | – | 8 | paired | -0.01020 | -0.00069 |
| 6 | – | 7 | paired | -0.03904 | -0.00275 |
| 9 | – | 3 | paired | -0.03992 | -0.00269 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02319 | -0.00140 |
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03818 | -0.00256 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8444 | 0.1126 | – | 4169728 | – |
| 2 | – | – | 2.1038 | 0.1393 | – | 23089152 | – |
| 3 | – | – | 4.0492 | 0.3060 | – | – | – |
| 4 | – | – | 1.2220 | 0.1344 | – | 3973120 | – |
| 5 | – | – | 1.0053 | 0.1528 | – | 4730880 | – |
| 6 | – | – | 1.2149 | 0.1366 | – | 24674304 | – |
| 7 | – | – | 5.0625 | 0.2059 | – | – | – |
| 8 | – | – | 3.4255 | 0.3285 | – | – | – |
| 9 | – | – | 1.7989 | 0.1387 | – | 25460736 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
