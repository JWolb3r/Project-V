# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 3 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87434 | 0.89706 |
| 4 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40533 | 0.68072 |
| 5 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42927 | 0.68792 |
| 6 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86290 | 0.87228 |
| 7 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 8 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46537 | 0.69491 |
| 9 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74596 | 0.77859 |
| 10 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 11 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 12 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86500 | 0.87443 |
| 13 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 14 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41953 | 0.67691 |
| 15 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56854 | 0.58006 |
| 16 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86766 | 0.87703 |
| 17 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 18 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.80536 | 0.82967 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.46280 | -0.19634 |
| 3 | – | 7 | paired | +0.00656 | +0.02010 |
| 4 | – | 1 | paired | -0.46207 | -0.19592 |
| 5 | – | 11 | paired | -0.43832 | -0.18885 |
| 6 | – | 7 | paired | -0.00488 | -0.00468 |
| 8 | – | 1 | paired | -0.40202 | -0.18173 |
| 9 | – | 1 | paired | -0.12143 | -0.09805 |
| 10 | – | 7 | paired | -0.46280 | -0.19634 |
| 12 | – | 1 | paired | -0.00239 | -0.00221 |
| 13 | – | 1 | paired | -0.46241 | -0.19602 |
| 14 | – | 7 | paired | -0.44825 | -0.20005 |
| 15 | – | 11 | paired | -0.29906 | -0.29671 |
| 16 | – | 11 | paired | +0.00007 | +0.00025 |
| 17 | – | 11 | paired | -0.46261 | -0.19615 |
| 18 | – | 11 | paired | -0.06223 | -0.04710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19631 | -0.09963 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.45451 | -0.19374 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13180 | -0.05379 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.40312 | -0.23089 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17581 | -0.08188 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.0024 | 1.4997 | – | – | – |
| 2 | – | – | 0.3682 | 1.5285 | – | 3383296 | – |
| 3 | – | – | 1.1304 | 1.4047 | – | 3776512 | – |
| 4 | – | – | 0.3999 | 1.1438 | – | 26828800 | – |
| 5 | – | – | 0.3962 | 1.2043 | – | 3522560 | – |
| 6 | – | – | 1.4487 | 1.8747 | – | 4907008 | – |
| 7 | – | – | 7.9732 | 1.8832 | – | – | – |
| 8 | – | – | 0.3927 | 0.9831 | – | 2207744 | – |
| 9 | – | – | 1.3054 | 1.2608 | – | 3641344 | – |
| 10 | – | – | 0.3447 | 1.3220 | – | 3231744 | – |
| 11 | – | – | 12.0687 | 1.7913 | – | – | – |
| 12 | – | – | 2.3334 | 1.5856 | – | 5095424 | – |
| 13 | – | – | 0.3828 | 1.4934 | – | 5636096 | – |
| 14 | – | – | 0.7861 | 1.3028 | – | 25108480 | – |
| 15 | – | – | 0.3455 | 1.3184 | – | 25137152 | – |
| 16 | – | – | 2.3921 | 1.5944 | – | 4182016 | – |
| 17 | – | – | 0.4127 | 1.4840 | – | 2965504 | – |
| 18 | – | – | 1.5345 | 1.3365 | – | 3198976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
