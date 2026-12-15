# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66640 | 0.99895 |
| 2 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 3 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62763 | 0.99888 |
| 4 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66640 | 0.99895 |
| 5 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80687 | 0.99914 |
| 6 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69123 | 0.99898 |
| 7 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63608 | 0.99888 |
| 8 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79640 | 0.99916 |
| 9 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 10 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 11 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68530 | 0.99893 |
| 12 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81840 | 0.99928 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.15400 | -0.00023 |
| 3 | – | 10 | paired | -0.19278 | -0.00030 |
| 4 | – | 9 | paired | -0.15400 | -0.00023 |
| 5 | – | 2 | paired | -0.01353 | -0.00004 |
| 6 | – | 2 | paired | -0.12917 | -0.00019 |
| 7 | – | 9 | paired | -0.18432 | -0.00030 |
| 8 | – | 9 | paired | -0.02400 | -0.00002 |
| 11 | – | 2 | paired | -0.13511 | -0.00025 |
| 12 | – | 10 | paired | -0.00200 | +0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13021 | -0.00021 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09506 | -0.00011 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10437 | -0.00016 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4782 | 0.1829 | – | 11509760 | – |
| 2 | – | – | 0.9064 | 0.2063 | – | – | – |
| 3 | – | – | 0.3524 | 0.1604 | – | 5591040 | – |
| 4 | – | – | 0.3963 | 0.1719 | – | 9224192 | – |
| 5 | – | – | 0.3423 | 0.2060 | – | 9674752 | – |
| 6 | – | – | 0.4182 | 0.1646 | – | 10944512 | – |
| 7 | – | – | 0.4565 | 0.1935 | – | 8089600 | – |
| 8 | – | – | 0.3758 | 0.2132 | – | 7626752 | – |
| 9 | – | – | 1.2506 | 0.2011 | – | – | – |
| 10 | – | – | 0.9736 | 0.2162 | – | – | – |
| 11 | – | – | 0.5050 | 0.1762 | – | 8974336 | – |
| 12 | – | – | 0.4068 | 0.2022 | – | 7647232 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
