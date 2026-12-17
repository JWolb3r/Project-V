# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46701 | 0.62144 |
| 3 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48746 | 0.63421 |
| 4 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48324 | 0.62500 |
| 5 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 6 | otto-group | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52410 | 0.66403 |
| 7 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55957 | 0.67776 |
| 8 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46808 | 0.63462 |
| 9 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46718 | 0.62072 |
| 10 | otto-group | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47770 | 0.63866 |
| 11 | otto-group | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53097 | 0.67364 |
| 12 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.23285 | -0.14560 |
| 3 | – | 12 | paired | -0.20783 | -0.13033 |
| 4 | – | 5 | paired | -0.21647 | -0.13979 |
| 6 | – | 5 | paired | -0.17561 | -0.10076 |
| 7 | – | 12 | paired | -0.13572 | -0.08678 |
| 8 | – | 1 | paired | -0.23178 | -0.13243 |
| 9 | – | 5 | paired | -0.23253 | -0.14407 |
| 10 | – | 12 | paired | -0.21759 | -0.12589 |
| 11 | – | 1 | paired | -0.16889 | -0.09341 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22405 | -0.13561 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18736 | -0.10668 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19501 | -0.12406 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.5890 | 0.1496 | – | – | – |
| 2 | – | – | 1.6784 | 0.1004 | – | 3461120 | – |
| 3 | – | – | 1.7013 | 0.0722 | – | 1896448 | – |
| 4 | – | – | 2.0761 | 0.0950 | – | 3649536 | – |
| 5 | – | – | 5.4443 | 0.1249 | – | – | – |
| 6 | – | – | 2.1141 | 0.0734 | – | 13557760 | – |
| 7 | – | – | 2.2508 | 0.0950 | – | 2093056 | – |
| 8 | – | – | 1.8668 | 0.0835 | – | 2080768 | – |
| 9 | – | – | 1.7729 | 0.0869 | – | 3264512 | – |
| 10 | – | – | 1.5856 | 0.0707 | – | 11550720 | – |
| 11 | – | – | 2.0442 | 0.0897 | – | 13410304 | – |
| 12 | – | – | 6.9924 | 0.1597 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
