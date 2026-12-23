# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61373 | 0.89262 |
| 2 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51901 | 0.88433 |
| 3 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 4 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48587 | 0.88223 |
| 5 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49684 | 0.88367 |
| 6 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52214 | 0.88334 |
| 7 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 8 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 9 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59813 | 0.89185 |
| 10 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47267 | 0.88300 |
| 11 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60021 | 0.89218 |
| 12 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55475 | 0.88245 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.02352 | +0.00376 |
| 2 | – | 7 | paired | -0.07119 | -0.00453 |
| 4 | – | 7 | paired | -0.10433 | -0.00663 |
| 5 | – | 8 | paired | -0.10785 | -0.00719 |
| 6 | – | 8 | paired | -0.08255 | -0.00752 |
| 9 | – | 8 | paired | -0.00655 | +0.00100 |
| 10 | – | 3 | paired | -0.13363 | -0.00785 |
| 11 | – | 3 | paired | -0.00609 | +0.00133 |
| 12 | – | 3 | paired | -0.05155 | -0.00840 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09579 | -0.00663 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00363 | +0.00203 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08791 | -0.00741 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1341 | 0.0598 | – | 315392 | – |
| 2 | – | – | 0.1567 | 0.0513 | – | 1400832 | – |
| 3 | – | – | 0.3515 | 0.0690 | – | – | – |
| 4 | – | – | 0.1470 | 0.0624 | – | 6909952 | – |
| 5 | – | – | 0.1134 | 0.0671 | – | 5779456 | – |
| 6 | – | – | 0.1073 | 0.0415 | – | 1126400 | – |
| 7 | – | – | 0.5470 | 0.0977 | – | – | – |
| 8 | – | – | 0.3191 | 0.0557 | – | – | – |
| 9 | – | – | 0.0873 | 0.0629 | – | 114688 | – |
| 10 | – | – | 0.0986 | 0.0568 | – | 1146880 | – |
| 11 | – | – | 0.0840 | 0.0445 | – | 1351680 | – |
| 12 | – | – | 0.0946 | 0.0740 | – | 6492160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
