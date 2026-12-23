# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87807 | 0.88596 |
| 3 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91383 | 0.92105 |
| 4 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82237 | 0.84211 |
| 7 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 8 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 10 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87410 | 0.88596 |
| 11 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69551 | 0.73684 |
| 12 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85639 | 0.86842 |
| 13 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86806 | 0.87719 |
| 14 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86669 | 0.87719 |
| 15 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74812 | 0.78070 |
| 16 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.79662 | 0.81579 |
| 17 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89777 | 0.90351 |
| 18 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85639 | 0.86842 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10308 | -0.09649 |
| 3 | – | 8 | paired | -0.06712 | -0.06140 |
| 4 | – | 5 | paired | -0.04899 | -0.04386 |
| 6 | – | 8 | paired | -0.15859 | -0.14035 |
| 7 | – | 5 | paired | -0.02904 | -0.02632 |
| 9 | – | 1 | paired | -0.06640 | -0.06140 |
| 10 | – | 8 | paired | -0.10686 | -0.09649 |
| 11 | – | 5 | paired | -0.29501 | -0.25439 |
| 12 | – | 1 | paired | -0.12476 | -0.11404 |
| 13 | – | 5 | paired | -0.12247 | -0.11404 |
| 14 | – | 8 | paired | -0.11427 | -0.10526 |
| 15 | – | 1 | paired | -0.23303 | -0.20175 |
| 16 | – | 5 | paired | -0.19391 | -0.17544 |
| 17 | – | 1 | paired | -0.08338 | -0.07895 |
| 18 | – | 8 | paired | -0.12457 | -0.11404 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19517 | -0.17251 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06650 | -0.06140 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16832 | -0.14912 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12393 | -0.11404 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06990 | -0.06433 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0097 | 0.0027 | – | – | – |
| 2 | – | – | 0.0406 | 0.0047 | – | 16384 | – |
| 3 | – | – | 0.0385 | 0.0044 | – | 16384 | – |
| 4 | – | – | 0.0502 | 0.0044 | – | 20480 | – |
| 5 | – | – | 0.0061 | 0.0025 | – | – | – |
| 6 | – | – | 0.0360 | 0.0043 | – | 16384 | – |
| 7 | – | – | 0.0371 | 0.0048 | – | 16384 | – |
| 8 | – | – | 0.0068 | 0.0036 | – | – | – |
| 9 | – | – | 0.0443 | 0.0069 | – | 16384 | – |
| 10 | – | – | 0.0335 | 0.0060 | – | 16384 | – |
| 11 | – | – | 0.0480 | 0.0049 | – | 24576 | – |
| 12 | – | – | 0.0629 | 0.0070 | – | 24576 | – |
| 13 | – | – | 0.0320 | 0.0050 | – | 356352 | – |
| 14 | – | – | 0.0448 | 0.0057 | – | 16384 | – |
| 15 | – | – | 0.0377 | 0.0041 | – | 20480 | – |
| 16 | – | – | 0.0401 | 0.0039 | – | 16384 | – |
| 17 | – | – | 0.0416 | 0.0047 | – | 16384 | – |
| 18 | – | – | 0.0597 | 0.0047 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
