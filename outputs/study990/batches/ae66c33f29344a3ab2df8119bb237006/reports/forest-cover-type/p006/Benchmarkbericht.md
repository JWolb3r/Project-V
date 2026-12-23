# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 3 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40481 | 0.70163 |
| 4 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42624 | 0.59517 |
| 5 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 6 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44129 | 0.63720 |
| 7 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.42003 | 0.70580 |
| 8 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48162 | 0.70697 |
| 9 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36969 | 0.60837 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 5 | paired | -0.12521 | -0.02474 |
| 4 | – | 2 | paired | -0.10898 | -0.12938 |
| 6 | – | 5 | paired | -0.08873 | -0.08917 |
| 7 | – | 2 | paired | -0.11518 | -0.01874 |
| 8 | – | 1 | paired | -0.05501 | -0.01712 |
| 9 | – | 1 | paired | -0.16693 | -0.11572 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09847 | -0.02020 |
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12155 | -0.11142 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 50.0905 | 0.8116 | – | – | – |
| 2 | – | – | 50.3646 | 0.8681 | – | – | – |
| 3 | – | – | 20.0708 | 0.9538 | – | 20467712 | – |
| 4 | – | – | 14.1596 | 0.7605 | – | 15548416 | – |
| 5 | – | – | 44.2019 | 0.9711 | – | – | – |
| 6 | – | – | 19.5639 | 1.3943 | – | 14163968 | – |
| 7 | – | – | 21.5104 | 1.3271 | – | 20074496 | – |
| 8 | – | – | 25.5623 | 0.8830 | – | 24551424 | – |
| 9 | – | – | 14.7198 | 0.7976 | – | 19808256 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
