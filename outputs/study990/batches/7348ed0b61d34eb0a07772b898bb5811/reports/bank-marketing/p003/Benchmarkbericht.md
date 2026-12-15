# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 3 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 4 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60451 | 0.89207 |
| 5 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59883 | 0.89052 |
| 6 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48426 | 0.88256 |
| 7 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48646 | 0.88157 |
| 9 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60869 | 0.89196 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 3 | paired | -0.00018 | +0.00122 |
| 5 | – | 2 | paired | +0.00863 | +0.00166 |
| 6 | – | 2 | paired | -0.10595 | -0.00630 |
| 7 | – | 3 | paired | -0.13575 | -0.00785 |
| 8 | – | 1 | paired | -0.11984 | -0.00929 |
| 9 | – | 1 | paired | +0.00240 | +0.00111 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04158 | -0.00170 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07532 | -0.00479 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2932 | 0.0573 | – | – | – |
| 2 | – | – | 0.4118 | 0.0649 | – | – | – |
| 3 | – | – | 0.3454 | 0.0592 | – | – | – |
| 4 | – | – | 0.2530 | 0.0566 | – | 1142784 | – |
| 5 | – | – | 0.2732 | 0.0414 | – | 7086080 | – |
| 6 | – | – | 0.1502 | 0.0481 | – | 2031616 | – |
| 7 | – | – | 0.1406 | 0.0329 | – | 5218304 | – |
| 8 | – | – | 0.2263 | 0.0491 | – | 499712 | – |
| 9 | – | – | 0.1979 | 0.0440 | – | 6811648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
