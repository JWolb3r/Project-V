# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56196 | 0.68067 |
| 3 | otto-group | logistic | 123 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57197 | 0.70354 |
| 4 | otto-group | logistic | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56783 | 0.69029 |
| 5 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 6 | otto-group | logistic | 42 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54480 | 0.67186 |
| 7 | otto-group | logistic | 456 | party_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57577 | 0.70023 |
| 8 | otto-group | logistic | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58182 | 0.68875 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.13333 | -0.08387 |
| 3 | – | 1 | paired | -0.12789 | -0.06351 |
| 4 | – | 5 | paired | -0.13189 | -0.07450 |
| 6 | – | 5 | paired | -0.15491 | -0.09292 |
| 7 | – | 9 | paired | -0.11952 | -0.06432 |
| 8 | – | 1 | paired | -0.11804 | -0.07830 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12775 | -0.07889 |
| logistic | party_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13411 | -0.07358 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.5384 | 0.1840 | – | – | – |
| 2 | – | – | 2.7537 | 0.1682 | – | 11759616 | – |
| 3 | – | – | 2.6763 | 0.1808 | – | 2162688 | – |
| 4 | – | – | 3.3800 | 0.2127 | – | 13656064 | – |
| 5 | – | – | 7.3894 | 0.3464 | – | – | – |
| 6 | – | – | 3.1496 | 0.2711 | – | 3723264 | – |
| 7 | – | – | 3.2076 | 0.1283 | – | 1822720 | – |
| 8 | – | – | 3.0250 | 0.2457 | – | 12455936 | – |
| 9 | – | – | 7.1615 | 0.1625 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
