# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.99053 | 0.99123 |
| 3 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 10 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 11 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 12 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90665 | 0.91228 |
| 13 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 14 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 15 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.91559 | 0.92105 |
| 16 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 17 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 18 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | +0.00000 | +0.00000 |
| 4 | – | 3 | paired | -0.02862 | -0.02632 |
| 6 | – | 1 | paired | -0.03716 | -0.03509 |
| 7 | – | 3 | paired | -0.03895 | -0.03509 |
| 8 | – | 5 | paired | -0.03873 | -0.03509 |
| 9 | – | 1 | paired | -0.06556 | -0.06140 |
| 10 | – | 5 | paired | -0.04661 | -0.04386 |
| 11 | – | 5 | paired | -0.05713 | -0.05263 |
| 12 | – | 5 | paired | -0.07431 | -0.07018 |
| 13 | – | 1 | paired | -0.08535 | -0.07895 |
| 14 | – | 3 | paired | -0.03840 | -0.03509 |
| 15 | – | 5 | paired | -0.06537 | -0.06140 |
| 16 | – | 3 | paired | -0.03840 | -0.03509 |
| 17 | – | 1 | paired | -0.05733 | -0.05263 |
| 18 | – | 1 | paired | -0.04680 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05317 | -0.04971 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05703 | -0.05263 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04698 | -0.04386 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05037 | -0.04678 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03202 | -0.02924 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0043 | 0.0021 | – | – | – |
| 2 | – | – | 0.0324 | 0.0031 | – | 290816 | – |
| 3 | – | – | 0.0057 | 0.0026 | – | – | – |
| 4 | – | – | 0.0275 | 0.0031 | – | 16384 | – |
| 5 | – | – | 0.0045 | 0.0022 | – | – | – |
| 6 | – | – | 0.0264 | 0.0031 | – | 16384 | – |
| 7 | – | – | 0.0310 | 0.0032 | – | 20480 | – |
| 8 | – | – | 0.0336 | 0.0031 | – | 20480 | – |
| 9 | – | – | 0.0350 | 0.0028 | – | 16384 | – |
| 10 | – | – | 0.0269 | 0.0032 | – | 16384 | – |
| 11 | – | – | 0.0291 | 0.0029 | – | 16384 | – |
| 12 | – | – | 0.0269 | 0.0030 | – | 16384 | – |
| 13 | – | – | 0.0248 | 0.0031 | – | 16384 | – |
| 14 | – | – | 0.0275 | 0.0032 | – | 24576 | – |
| 15 | – | – | 0.0425 | 0.0030 | – | 16384 | – |
| 16 | – | – | 0.0252 | 0.0031 | – | 16384 | – |
| 17 | – | – | 0.0301 | 0.0031 | – | 24576 | – |
| 18 | – | – | 0.0274 | 0.0031 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
