# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46201 | 0.61215 |
| 3 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46319 | 0.61062 |
| 4 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61216 | 0.71760 |
| 5 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 6 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60996 | 0.71881 |
| 7 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61826 | 0.72027 |
| 8 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.46819 | 0.61538 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.23770 | -0.15263 |
| 3 | – | 1 | paired | -0.23667 | -0.15643 |
| 4 | – | 5 | paired | -0.08756 | -0.04719 |
| 6 | – | 1 | paired | -0.08990 | -0.04824 |
| 7 | – | 9 | paired | -0.07703 | -0.04428 |
| 8 | – | 9 | paired | -0.22710 | -0.14916 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08483 | -0.04657 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.23382 | -0.15274 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.3929 | 0.1542 | – | – | – |
| 2 | – | – | 1.9094 | 0.1782 | – | 3940352 | – |
| 3 | – | – | 2.4419 | 0.0923 | – | 3387392 | – |
| 4 | – | – | 3.7405 | 0.0790 | – | 13352960 | – |
| 5 | – | – | 6.1792 | 0.1419 | – | – | – |
| 6 | – | – | 3.6872 | 0.0963 | – | 12759040 | – |
| 7 | – | – | 3.6285 | 0.0873 | – | 11755520 | – |
| 8 | – | – | 2.1447 | 0.0915 | – | 2637824 | – |
| 9 | – | – | 7.0958 | 0.1392 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
