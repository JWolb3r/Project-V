# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69123 | 0.99898 |
| 3 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.80687 | 0.99914 |
| 4 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68530 | 0.99893 |
| 5 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62763 | 0.99888 |
| 6 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81840 | 0.99928 |
| 7 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79640 | 0.99916 |
| 8 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66640 | 0.99895 |
| 9 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 10 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.63608 | 0.99888 |
| 11 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 12 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66640 | 0.99895 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.12917 | -0.00019 |
| 3 | – | 1 | paired | -0.01353 | -0.00004 |
| 4 | – | 1 | paired | -0.13511 | -0.00025 |
| 5 | – | 11 | paired | -0.19278 | -0.00030 |
| 6 | – | 11 | paired | -0.00200 | +0.00011 |
| 7 | – | 9 | paired | -0.02400 | -0.00002 |
| 8 | – | 11 | paired | -0.15400 | -0.00023 |
| 10 | – | 9 | paired | -0.18432 | -0.00030 |
| 12 | – | 9 | paired | -0.15400 | -0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13021 | -0.00021 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09506 | -0.00011 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10437 | -0.00016 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2662 | 0.2224 | – | – | – |
| 2 | – | – | 0.4340 | 0.2041 | – | 9383936 | – |
| 3 | – | – | 0.3799 | 0.1595 | – | 7733248 | – |
| 4 | – | – | 0.4814 | 0.1741 | – | 6889472 | – |
| 5 | – | – | 0.3834 | 0.1673 | – | 8994816 | – |
| 6 | – | – | 0.3954 | 0.1599 | – | 10817536 | – |
| 7 | – | – | 0.4300 | 0.1715 | – | 8953856 | – |
| 8 | – | – | 0.4851 | 0.1811 | – | 8437760 | – |
| 9 | – | – | 1.1676 | 0.2490 | – | – | – |
| 10 | – | – | 0.4166 | 0.1828 | – | 10371072 | – |
| 11 | – | – | 1.1678 | 0.2228 | – | – | – |
| 12 | – | – | 0.3964 | 0.1488 | – | 8847360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
