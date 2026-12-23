# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42624 | 0.59517 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48162 | 0.70697 |
| 5 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42003 | 0.70580 |
| 6 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40481 | 0.70163 |
| 7 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36969 | 0.60837 |
| 8 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 9 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44129 | 0.63720 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.10898 | -0.12938 |
| 4 | – | 1 | paired | -0.05501 | -0.01712 |
| 5 | – | 3 | paired | -0.11518 | -0.01874 |
| 6 | – | 8 | paired | -0.12521 | -0.02474 |
| 7 | – | 1 | paired | -0.16693 | -0.11572 |
| 9 | – | 8 | paired | -0.08873 | -0.08917 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12155 | -0.11142 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09847 | -0.02020 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 49.2284 | 0.9511 | – | – | – |
| 2 | – | – | 12.9256 | 0.6473 | – | 12214272 | – |
| 3 | – | – | 49.1304 | 0.8559 | – | – | – |
| 4 | – | – | 25.5325 | 0.8194 | – | 24260608 | – |
| 5 | – | – | 20.7048 | 0.8337 | – | 21237760 | – |
| 6 | – | – | 20.5700 | 0.8175 | – | 27029504 | – |
| 7 | – | – | 16.1592 | 0.8473 | – | 18882560 | – |
| 8 | – | – | 43.9602 | 0.8855 | – | – | – |
| 9 | – | – | 18.8752 | 0.8367 | – | 14778368 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
