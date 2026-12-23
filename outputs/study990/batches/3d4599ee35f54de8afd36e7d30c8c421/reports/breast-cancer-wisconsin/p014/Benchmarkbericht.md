# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 3 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82669 | 0.84211 |
| 4 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85293 | 0.86842 |
| 5 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88798 | 0.89474 |
| 8 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92205 | 0.92982 |
| 10 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 11 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 12 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05583 | -0.05263 |
| 3 | – | 5 | paired | -0.16384 | -0.14912 |
| 4 | – | 1 | paired | -0.12822 | -0.11404 |
| 7 | – | 6 | paired | -0.09298 | -0.08772 |
| 8 | – | 6 | paired | -0.03750 | -0.03509 |
| 9 | – | 6 | paired | -0.05890 | -0.05263 |
| 10 | – | 1 | paired | -0.04680 | -0.04386 |
| 11 | – | 5 | paired | -0.02904 | -0.02632 |
| 12 | – | 5 | paired | -0.02823 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04492 | -0.04094 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10985 | -0.09942 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05901 | -0.05556 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0063 | 0.0047 | – | – | – |
| 2 | – | – | 0.0474 | 0.0045 | – | 20480 | – |
| 3 | – | – | 0.0838 | 0.0048 | – | 20480 | – |
| 4 | – | – | 0.0441 | 0.0042 | – | 0 | – |
| 5 | – | – | 0.0076 | 0.0039 | – | – | – |
| 6 | – | – | 0.0045 | 0.0028 | – | – | – |
| 7 | – | – | 0.0390 | 0.0030 | – | 0 | – |
| 8 | – | – | 0.0495 | 0.0032 | – | 20480 | – |
| 9 | – | – | 0.0378 | 0.0047 | – | 20480 | – |
| 10 | – | – | 0.0319 | 0.0055 | – | 24576 | – |
| 11 | – | – | 0.0529 | 0.0045 | – | 307200 | – |
| 12 | – | – | 0.0431 | 0.0030 | – | 4096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
