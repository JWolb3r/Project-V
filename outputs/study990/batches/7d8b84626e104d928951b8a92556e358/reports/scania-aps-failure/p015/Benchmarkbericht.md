# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81218 | 0.98550 |
| 2 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84343 | 0.98787 |
| 3 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83319 | 0.98706 |
| 4 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82992 | 0.98662 |
| 5 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83692 | 0.98731 |
| 6 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 7 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84582 | 0.98787 |
| 8 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84470 | 0.98775 |
| 9 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84078 | 0.98725 |
| 10 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 11 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.80614 | 0.98550 |
| 12 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.06497 | -0.00425 |
| 2 | – | 12 | paired | -0.03511 | -0.00188 |
| 3 | – | 10 | paired | -0.05160 | -0.00319 |
| 4 | – | 12 | paired | -0.04862 | -0.00313 |
| 5 | – | 10 | paired | -0.04787 | -0.00294 |
| 7 | – | 6 | paired | -0.03133 | -0.00188 |
| 8 | – | 12 | paired | -0.03384 | -0.00200 |
| 9 | – | 10 | paired | -0.04401 | -0.00300 |
| 11 | – | 6 | paired | -0.07101 | -0.00425 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03768 | -0.00227 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05004 | -0.00304 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05506 | -0.00352 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0114 | 0.1327 | – | 4608000 | – |
| 2 | – | – | 0.4905 | 0.0987 | – | 5758976 | – |
| 3 | – | – | 0.5477 | 0.0929 | – | 5844992 | – |
| 4 | – | – | 0.5969 | 0.0984 | – | 4923392 | – |
| 5 | – | – | 0.6058 | 0.1271 | – | 24911872 | – |
| 6 | – | – | 3.9659 | 0.1676 | – | – | – |
| 7 | – | – | 0.5897 | 0.0904 | – | 24465408 | – |
| 8 | – | – | 0.5538 | 0.0988 | – | 23175168 | – |
| 9 | – | – | 0.5725 | 0.1020 | – | 5513216 | – |
| 10 | – | – | 3.0681 | 0.2334 | – | – | – |
| 11 | – | – | 0.6852 | 0.1233 | – | 5148672 | – |
| 12 | – | – | 3.9369 | 0.2527 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
