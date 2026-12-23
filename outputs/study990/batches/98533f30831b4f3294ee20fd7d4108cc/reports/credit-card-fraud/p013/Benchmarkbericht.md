# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58874 | 0.99854 |
| 3 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69562 | 0.99896 |
| 4 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58874 | 0.99854 |
| 5 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80813 | 0.99919 |
| 6 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80813 | 0.99919 |
| 7 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71028 | 0.99903 |
| 8 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80231 | 0.99917 |
| 9 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62615 | 0.99886 |
| 10 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 11 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.76645 | 0.99914 |
| 12 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.23166 | -0.00063 |
| 3 | – | 1 | paired | -0.12479 | -0.00021 |
| 4 | – | 10 | paired | -0.23166 | -0.00063 |
| 5 | – | 10 | paired | -0.01227 | +0.00002 |
| 6 | – | 1 | paired | -0.01227 | +0.00002 |
| 7 | – | 12 | paired | -0.11012 | -0.00014 |
| 8 | – | 12 | paired | -0.01809 | +0.00000 |
| 9 | – | 12 | paired | -0.19425 | -0.00032 |
| 11 | – | 10 | paired | -0.05395 | -0.00004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02811 | -0.00001 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21919 | -0.00053 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08239 | -0.00011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1491 | 0.1812 | – | – | – |
| 2 | – | – | 0.7136 | 0.2697 | – | 9039872 | – |
| 3 | – | – | 0.5322 | 0.2307 | – | 12779520 | – |
| 4 | – | – | 0.6002 | 0.2074 | – | 7663616 | – |
| 5 | – | – | 0.5536 | 0.2391 | – | 8110080 | – |
| 6 | – | – | 0.4941 | 0.2608 | – | 10145792 | – |
| 7 | – | – | 0.4586 | 0.2406 | – | 10317824 | – |
| 8 | – | – | 0.6374 | 0.2378 | – | 13901824 | – |
| 9 | – | – | 0.4939 | 0.1675 | – | 10928128 | – |
| 10 | – | – | 1.0939 | 0.2697 | – | – | – |
| 11 | – | – | 0.5052 | 0.2396 | – | 10924032 | – |
| 12 | – | – | 1.1727 | 0.2555 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
