# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36287 | 0.57457 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34080 | 0.55862 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 5 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33566 | 0.55170 |
| 6 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32484 | 0.55510 |
| 7 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33725 | 0.55624 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35499 | 0.57210 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34515 | 0.55776 |
| 10 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30003 | 0.54296 |
| 11 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35378 | 0.56917 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.03671 | -0.01081 |
| 3 | – | 4 | paired | -0.05879 | -0.02677 |
| 5 | – | 2 | paired | -0.06406 | -0.03223 |
| 6 | – | 12 | paired | -0.07403 | -0.03049 |
| 7 | – | 2 | paired | -0.06248 | -0.02769 |
| 8 | – | 12 | paired | -0.04388 | -0.01350 |
| 9 | – | 12 | paired | -0.05372 | -0.02783 |
| 10 | – | 4 | paired | -0.09955 | -0.04243 |
| 11 | – | 2 | paired | -0.04594 | -0.01476 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05558 | -0.02416 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06640 | -0.02834 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05774 | -0.02300 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.4407 | 0.3090 | – | 12300288 | – |
| 2 | – | – | 99.1085 | 0.8123 | – | – | – |
| 3 | – | – | 16.2973 | 0.3356 | – | 98107392 | – |
| 4 | – | – | 98.5969 | 0.7279 | – | – | – |
| 5 | – | – | 19.5493 | 0.3888 | – | 91324416 | – |
| 6 | – | – | 16.7374 | 0.2151 | – | 12992512 | – |
| 7 | – | – | 14.3068 | 0.2447 | – | 13852672 | – |
| 8 | – | – | 20.8164 | 0.3227 | – | 93032448 | – |
| 9 | – | – | 24.3629 | 0.2787 | – | 15519744 | – |
| 10 | – | – | 18.7368 | 0.2422 | – | 12869632 | – |
| 11 | – | – | 20.0492 | 0.2962 | – | 14446592 | – |
| 12 | – | – | 100.9959 | 0.5780 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
