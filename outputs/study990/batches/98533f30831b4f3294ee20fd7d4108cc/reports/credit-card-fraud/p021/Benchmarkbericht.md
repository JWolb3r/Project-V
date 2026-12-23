# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61465 | 0.99882 |
| 3 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65528 | 0.99891 |
| 4 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53815 | 0.99874 |
| 5 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62763 | 0.99888 |
| 6 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58507 | 0.99881 |
| 7 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77618 | 0.99903 |
| 9 | credit-card-fraud | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78202 | 0.99905 |
| 10 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72657 | 0.99907 |
| 11 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58303 | 0.99877 |
| 12 | credit-card-fraud | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78683 | 0.99919 |
| 13 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 14 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65528 | 0.99891 |
| 15 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52565 | 0.99872 |
| 16 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 17 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70562 | 0.99895 |
| 18 | credit-card-fraud | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52565 | 0.99872 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 13 | paired | -0.20576 | -0.00035 |
| 3 | – | 1 | paired | -0.16512 | -0.00026 |
| 4 | – | 1 | paired | -0.28226 | -0.00044 |
| 5 | – | 16 | paired | -0.19278 | -0.00030 |
| 6 | – | 13 | paired | -0.23534 | -0.00037 |
| 7 | – | 13 | paired | -0.32073 | -0.00049 |
| 8 | – | 16 | paired | -0.04422 | -0.00014 |
| 9 | – | 13 | paired | -0.03838 | -0.00012 |
| 10 | – | 16 | paired | -0.09383 | -0.00011 |
| 11 | – | 1 | paired | -0.23738 | -0.00040 |
| 12 | – | 1 | paired | -0.03357 | +0.00002 |
| 14 | – | 13 | paired | -0.16512 | -0.00026 |
| 15 | – | 16 | paired | -0.29475 | -0.00046 |
| 17 | – | 1 | paired | -0.11479 | -0.00023 |
| 18 | – | 16 | paired | -0.29475 | -0.00046 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.23679 | -0.00037 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12159 | -0.00024 |
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12223 | -0.00019 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19323 | -0.00029 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.23242 | -0.00037 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9817 | 0.3484 | – | – | – |
| 2 | – | – | 0.3401 | 0.2022 | – | 7192576 | – |
| 3 | – | – | 0.4295 | 0.2129 | – | 8241152 | – |
| 4 | – | – | 0.3276 | 0.1634 | – | 9449472 | – |
| 5 | – | – | 0.3891 | 0.1985 | – | 6340608 | – |
| 6 | – | – | 0.4130 | 0.1674 | – | 9248768 | – |
| 7 | – | – | 0.3423 | 0.1541 | – | 6946816 | – |
| 8 | – | – | 0.4246 | 0.1527 | – | 6307840 | – |
| 9 | – | – | 0.3900 | 0.1685 | – | 10539008 | – |
| 10 | – | – | 0.3281 | 0.1572 | – | 6275072 | – |
| 11 | – | – | 0.3581 | 0.1572 | – | 7733248 | – |
| 12 | – | – | 0.4784 | 0.1774 | – | 12038144 | – |
| 13 | – | – | 1.0604 | 0.2214 | – | – | – |
| 14 | – | – | 0.3880 | 0.1608 | – | 7237632 | – |
| 15 | – | – | 0.3610 | 0.2007 | – | 11485184 | – |
| 16 | – | – | 0.9874 | 0.1681 | – | – | – |
| 17 | – | – | 0.3834 | 0.2318 | – | 8421376 | – |
| 18 | – | – | 0.3881 | 0.1805 | – | 13729792 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
