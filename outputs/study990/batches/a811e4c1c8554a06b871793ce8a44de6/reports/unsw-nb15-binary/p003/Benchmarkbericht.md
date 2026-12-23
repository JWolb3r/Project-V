# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86796 | 0.87715 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 4 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86783 | 0.87702 |
| 5 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 6 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 7 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 8 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40533 | 0.68072 |
| 9 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86704 | 0.87632 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | +0.00037 | +0.00038 |
| 3 | – | 6 | paired | -0.46261 | -0.19615 |
| 4 | – | 5 | paired | +0.00005 | +0.00006 |
| 7 | – | 5 | paired | -0.46280 | -0.19634 |
| 8 | – | 1 | paired | -0.46207 | -0.19592 |
| 9 | – | 1 | paired | -0.00035 | -0.00032 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.30821 | -0.13067 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15426 | -0.06543 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.9228 | 2.6646 | – | – | – |
| 2 | – | – | 6.0075 | 1.5739 | – | 24526848 | – |
| 3 | – | – | 0.4885 | 1.3277 | – | 3710976 | – |
| 4 | – | – | 5.2763 | 1.5982 | – | 5853184 | – |
| 5 | – | – | 7.4168 | 1.4147 | – | – | – |
| 6 | – | – | 12.0659 | 1.9882 | – | – | – |
| 7 | – | – | 0.6396 | 1.7770 | – | 24584192 | – |
| 8 | – | – | 0.4459 | 1.5724 | – | 4427776 | – |
| 9 | – | – | 6.3836 | 2.1250 | – | 25784320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
