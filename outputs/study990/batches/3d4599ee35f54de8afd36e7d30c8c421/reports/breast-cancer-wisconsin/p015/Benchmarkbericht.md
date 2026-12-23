# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 3 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 5 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.99053 | 0.99123 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 10 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 11 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 12 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.93298 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.00957 | -0.00877 |
| 5 | – | 1 | paired | -0.03770 | -0.03509 |
| 6 | – | 3 | paired | +0.00000 | +0.00000 |
| 7 | – | 4 | paired | -0.03942 | -0.03509 |
| 8 | – | 4 | paired | -0.01947 | -0.01754 |
| 9 | – | 1 | paired | -0.01885 | -0.01754 |
| 10 | – | 3 | paired | -0.03840 | -0.03509 |
| 11 | – | 4 | paired | -0.05635 | -0.05263 |
| 12 | – | 1 | paired | -0.04817 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02571 | -0.02339 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01596 | -0.01462 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04764 | -0.04386 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0072 | 0.0033 | – | – | – |
| 2 | – | – | 0.0453 | 0.0044 | – | 16384 | – |
| 3 | – | – | 0.0102 | 0.0024 | – | – | – |
| 4 | – | – | 0.0045 | 0.0024 | – | – | – |
| 5 | – | – | 0.0440 | 0.0053 | – | 20480 | – |
| 6 | – | – | 0.0370 | 0.0051 | – | 20480 | – |
| 7 | – | – | 0.0329 | 0.0056 | – | 16384 | – |
| 8 | – | – | 0.0397 | 0.0044 | – | 16384 | – |
| 9 | – | – | 0.0344 | 0.0045 | – | 16384 | – |
| 10 | – | – | 0.0373 | 0.0055 | – | 290816 | – |
| 11 | – | – | 0.0610 | 0.0056 | – | 20480 | – |
| 12 | – | – | 0.0300 | 0.0042 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
