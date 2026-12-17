# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88262 | 0.89279 |
| 3 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86877 | 0.87990 |
| 4 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 5 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86722 | 0.87828 |
| 6 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 7 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81778 | 0.83025 |
| 8 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83066 | 0.84093 |
| 9 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83394 | 0.84367 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.01523 | +0.01615 |
| 3 | – | 6 | paired | +0.00117 | +0.00313 |
| 5 | – | 4 | paired | -0.00056 | +0.00132 |
| 7 | – | 1 | paired | -0.04962 | -0.04640 |
| 8 | – | 4 | paired | -0.03712 | -0.03603 |
| 9 | – | 6 | paired | -0.03366 | -0.03311 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00528 | +0.00686 |
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04013 | -0.03851 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.8448 | 2.5743 | – | – | – |
| 2 | – | – | 2.5843 | 1.7842 | – | 25882624 | – |
| 3 | – | – | 5.0471 | 1.9791 | – | 24698880 | – |
| 4 | – | – | 8.1860 | 2.0684 | – | – | – |
| 5 | – | – | 3.6164 | 1.7373 | – | 26460160 | – |
| 6 | – | – | 15.4324 | 2.8970 | – | – | – |
| 7 | – | – | 3.4656 | 1.8664 | – | 4235264 | – |
| 8 | – | – | 2.4758 | 1.6161 | – | 4222976 | – |
| 9 | – | – | 2.2324 | 1.6880 | – | 4210688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
