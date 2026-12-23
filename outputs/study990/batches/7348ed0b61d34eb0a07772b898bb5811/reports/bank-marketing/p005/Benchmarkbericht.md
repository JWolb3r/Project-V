# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59667 | 0.89108 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54012 | 0.88411 |
| 4 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52569 | 0.88411 |
| 5 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 6 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 7 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59439 | 0.89207 |
| 8 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54794 | 0.88522 |
| 9 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61345 | 0.89240 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.00647 | +0.00221 |
| 3 | – | 6 | paired | -0.06457 | -0.00675 |
| 4 | – | 2 | paired | -0.08061 | -0.00675 |
| 7 | – | 6 | paired | -0.01030 | +0.00122 |
| 8 | – | 5 | paired | -0.04226 | -0.00365 |
| 9 | – | 2 | paired | +0.00716 | +0.00155 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02815 | -0.00111 |
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03322 | -0.00295 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1016 | 0.0579 | – | 6680576 | – |
| 2 | – | – | 0.3203 | 0.1170 | – | – | – |
| 3 | – | – | 0.1705 | 0.0764 | – | 1855488 | – |
| 4 | – | – | 0.2168 | 0.0708 | – | 6266880 | – |
| 5 | – | – | 0.4273 | 0.0689 | – | – | – |
| 6 | – | – | 0.3550 | 0.0601 | – | – | – |
| 7 | – | – | 0.1463 | 0.0410 | – | 6860800 | – |
| 8 | – | – | 0.2176 | 0.0797 | – | 1142784 | – |
| 9 | – | – | 0.2479 | 0.0865 | – | 1585152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
