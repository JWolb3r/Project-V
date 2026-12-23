# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60996 | 0.71881 |
| 3 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46319 | 0.61062 |
| 4 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 5 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46819 | 0.61538 |
| 6 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61826 | 0.72027 |
| 7 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46201 | 0.61215 |
| 8 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61216 | 0.71760 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.08990 | -0.04824 |
| 3 | – | 1 | paired | -0.23667 | -0.15643 |
| 5 | – | 9 | paired | -0.22710 | -0.14916 |
| 6 | – | 9 | paired | -0.07703 | -0.04428 |
| 7 | – | 4 | paired | -0.23770 | -0.15263 |
| 8 | – | 4 | paired | -0.08756 | -0.04719 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.23382 | -0.15274 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08483 | -0.04657 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4218 | 0.1605 | – | – | – |
| 2 | – | – | 3.2856 | 0.0820 | – | 12546048 | – |
| 3 | – | – | 2.2194 | 0.0894 | – | 2252800 | – |
| 4 | – | – | 5.4797 | 0.1226 | – | – | – |
| 5 | – | – | 2.1385 | 0.0966 | – | 1335296 | – |
| 6 | – | – | 3.6606 | 0.1026 | – | 10989568 | – |
| 7 | – | – | 1.9455 | 0.1677 | – | 3624960 | – |
| 8 | – | – | 3.5188 | 0.1086 | – | 13684736 | – |
| 9 | – | – | 6.4204 | 0.1665 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
