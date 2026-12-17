# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83313 | 0.98694 |
| 2 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81425 | 0.98638 |
| 3 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70855 | 0.98119 |
| 4 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81414 | 0.98587 |
| 5 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 6 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72742 | 0.98181 |
| 7 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83149 | 0.98669 |
| 8 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84869 | 0.98794 |
| 9 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66898 | 0.97988 |
| 10 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 11 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 12 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83114 | 0.98719 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.04541 | -0.00281 |
| 2 | – | 10 | paired | -0.07054 | -0.00387 |
| 3 | – | 11 | paired | -0.16999 | -0.00856 |
| 4 | – | 5 | paired | -0.06301 | -0.00388 |
| 6 | – | 10 | paired | -0.15737 | -0.00844 |
| 7 | – | 10 | paired | -0.05330 | -0.00356 |
| 8 | – | 5 | paired | -0.02846 | -0.00181 |
| 9 | – | 5 | paired | -0.20817 | -0.00987 |
| 12 | – | 11 | paired | -0.04740 | -0.00256 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04814 | -0.00283 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08926 | -0.00496 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14382 | -0.00733 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8707 | 0.1037 | – | 5779456 | – |
| 2 | – | – | 0.5908 | 0.1178 | – | 3698688 | – |
| 3 | – | – | 0.7492 | 0.1352 | – | 5472256 | – |
| 4 | – | – | 0.4007 | 0.1075 | – | 25116672 | – |
| 5 | – | – | 4.1884 | 0.3112 | – | – | – |
| 6 | – | – | 0.9114 | 0.1228 | – | 24408064 | – |
| 7 | – | – | 1.2410 | 0.0965 | – | 5455872 | – |
| 8 | – | – | 0.8905 | 0.1009 | – | 4386816 | – |
| 9 | – | – | 0.4919 | 0.1757 | – | 4292608 | – |
| 10 | – | – | 4.0448 | 0.2843 | – | – | – |
| 11 | – | – | 4.7435 | 0.2500 | – | – | – |
| 12 | – | – | 0.6963 | 0.0950 | – | 23601152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
