# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85293 | 0.86842 |
| 2 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 3 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 4 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92205 | 0.92982 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82669 | 0.84211 |
| 9 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88798 | 0.89474 |
| 10 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 11 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 12 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.12822 | -0.11404 |
| 3 | – | 4 | paired | -0.02823 | -0.02632 |
| 6 | – | 2 | paired | -0.05583 | -0.05263 |
| 7 | – | 5 | paired | -0.05890 | -0.05263 |
| 8 | – | 4 | paired | -0.16384 | -0.14912 |
| 9 | – | 5 | paired | -0.09298 | -0.08772 |
| 10 | – | 5 | paired | -0.03750 | -0.03509 |
| 11 | – | 4 | paired | -0.02904 | -0.02632 |
| 12 | – | 2 | paired | -0.04680 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05901 | -0.05556 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10985 | -0.09942 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04492 | -0.04094 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0333 | 0.0045 | – | 16384 | – |
| 2 | – | – | 0.0063 | 0.0029 | – | – | – |
| 3 | – | – | 0.0397 | 0.0036 | – | 4096 | – |
| 4 | – | – | 0.0258 | 0.0036 | – | – | – |
| 5 | – | – | 0.0066 | 0.0023 | – | – | – |
| 6 | – | – | 0.0356 | 0.0047 | – | 0 | – |
| 7 | – | – | 0.0441 | 0.0040 | – | 20480 | – |
| 8 | – | – | 0.0367 | 0.0030 | – | 16384 | – |
| 9 | – | – | 0.0351 | 0.0058 | – | 16384 | – |
| 10 | – | – | 0.0401 | 0.0033 | – | 16384 | – |
| 11 | – | – | 0.0564 | 0.0045 | – | 290816 | – |
| 12 | – | – | 0.0345 | 0.0047 | – | 36864 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
