# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91636 | 0.92105 |
| 4 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92297 | 0.92982 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87554 | 0.88596 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88798 | 0.89474 |
| 9 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 10 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87686 | 0.88596 |
| 11 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93435 | 0.93860 |
| 12 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92460 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01925 | -0.01754 |
| 3 | – | 5 | paired | -0.06459 | -0.06140 |
| 6 | – | 5 | paired | -0.05798 | -0.05263 |
| 7 | – | 5 | paired | -0.10542 | -0.09649 |
| 8 | – | 4 | paired | -0.10255 | -0.09649 |
| 9 | – | 1 | paired | -0.05583 | -0.05263 |
| 10 | – | 1 | paired | -0.10429 | -0.09649 |
| 11 | – | 1 | paired | -0.04680 | -0.04386 |
| 12 | – | 4 | paired | -0.06592 | -0.06140 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04656 | -0.04386 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10409 | -0.09649 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05690 | -0.05263 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0069 | 0.0035 | – | – | – |
| 2 | – | – | 0.0402 | 0.0046 | – | 307200 | – |
| 3 | – | – | 0.0603 | 0.0031 | – | 28672 | – |
| 4 | – | – | 0.0081 | 0.0038 | – | – | – |
| 5 | – | – | 0.0073 | 0.0033 | – | – | – |
| 6 | – | – | 0.0372 | 0.0052 | – | 20480 | – |
| 7 | – | – | 0.0415 | 0.0044 | – | 16384 | – |
| 8 | – | – | 0.0379 | 0.0042 | – | 16384 | – |
| 9 | – | – | 0.0468 | 0.0030 | – | 24576 | – |
| 10 | – | – | 0.0360 | 0.0043 | – | 0 | – |
| 11 | – | – | 0.0563 | 0.0044 | – | 0 | – |
| 12 | – | – | 0.0475 | 0.0049 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
