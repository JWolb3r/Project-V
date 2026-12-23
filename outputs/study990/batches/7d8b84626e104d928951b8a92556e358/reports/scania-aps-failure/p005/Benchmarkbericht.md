# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86118 | 0.98875 |
| 2 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86483 | 0.98906 |
| 3 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 4 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84869 | 0.98794 |
| 5 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83519 | 0.98700 |
| 6 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84970 | 0.98800 |
| 7 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 8 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84375 | 0.98738 |
| 9 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02362 | -0.00150 |
| 2 | – | 9 | paired | -0.01371 | -0.00069 |
| 4 | – | 9 | paired | -0.02985 | -0.00181 |
| 5 | – | 7 | paired | -0.04960 | -0.00325 |
| 6 | – | 3 | paired | -0.02745 | -0.00175 |
| 8 | – | 3 | paired | -0.03340 | -0.00238 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03025 | -0.00190 |
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02896 | -0.00190 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0502 | 0.1272 | – | 5210112 | – |
| 2 | – | – | 0.8766 | 0.1361 | – | 22777856 | – |
| 3 | – | – | 4.5895 | 0.2427 | – | – | – |
| 4 | – | – | 1.3197 | 0.1130 | – | 6287360 | – |
| 5 | – | – | 1.0559 | 0.1492 | – | 24309760 | – |
| 6 | – | – | 1.1405 | 0.1523 | – | 24629248 | – |
| 7 | – | – | 3.4858 | 0.2935 | – | – | – |
| 8 | – | – | 1.0258 | 0.1500 | – | 5341184 | – |
| 9 | – | – | 5.1654 | 0.3235 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
