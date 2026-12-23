# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46808 | 0.63462 |
| 3 | otto-group | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47770 | 0.63866 |
| 4 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46718 | 0.62072 |
| 5 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48746 | 0.63421 |
| 6 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 7 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48324 | 0.62500 |
| 8 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46701 | 0.62144 |
| 9 | otto-group | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53097 | 0.67364 |
| 10 | otto-group | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52410 | 0.66403 |
| 11 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55957 | 0.67776 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.23178 | -0.13243 |
| 3 | – | 12 | paired | -0.21759 | -0.12589 |
| 4 | – | 6 | paired | -0.23253 | -0.14407 |
| 5 | – | 12 | paired | -0.20783 | -0.13033 |
| 7 | – | 6 | paired | -0.21647 | -0.13979 |
| 8 | – | 1 | paired | -0.23285 | -0.14560 |
| 9 | – | 1 | paired | -0.16889 | -0.09341 |
| 10 | – | 6 | paired | -0.17561 | -0.10076 |
| 11 | – | 12 | paired | -0.13572 | -0.08678 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19501 | -0.12406 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.22405 | -0.13561 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18736 | -0.10668 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6470 | 0.1329 | – | – | – |
| 2 | – | – | 1.9970 | 0.0893 | – | 3641344 | – |
| 3 | – | – | 1.8425 | 0.0736 | – | 11689984 | – |
| 4 | – | – | 1.8764 | 0.0840 | – | 4161536 | – |
| 5 | – | – | 1.6620 | 0.0646 | – | 2445312 | – |
| 6 | – | – | 5.3596 | 0.1131 | – | – | – |
| 7 | – | – | 1.9859 | 0.0877 | – | 4268032 | – |
| 8 | – | – | 1.6696 | 0.0676 | – | 4337664 | – |
| 9 | – | – | 2.3062 | 0.0702 | – | 12509184 | – |
| 10 | – | – | 2.1282 | 0.0806 | – | 13455360 | – |
| 11 | – | – | 2.4766 | 0.0694 | – | 1843200 | – |
| 12 | – | – | 5.9693 | 0.1861 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
