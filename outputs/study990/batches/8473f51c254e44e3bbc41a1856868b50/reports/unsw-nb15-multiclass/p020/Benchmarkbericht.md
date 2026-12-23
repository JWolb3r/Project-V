# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20241 | 0.56893 |
| 2 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.21583 | 0.56739 |
| 3 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.18060 | 0.53813 |
| 4 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 5 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32316 | 0.70546 |
| 6 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.22353 | 0.58349 |
| 7 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 8 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32027 | 0.70618 |
| 9 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31986 | 0.69617 |
| 10 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 11 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.22939 | 0.57047 |
| 12 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.22058 | 0.57870 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.14703 | -0.14872 |
| 2 | – | 4 | paired | -0.13199 | -0.14996 |
| 3 | – | 4 | paired | -0.16722 | -0.17922 |
| 5 | – | 7 | paired | -0.02628 | -0.01219 |
| 6 | – | 10 | paired | -0.12517 | -0.13645 |
| 8 | – | 10 | paired | -0.02843 | -0.01376 |
| 9 | – | 4 | paired | -0.02797 | -0.02117 |
| 11 | – | 7 | paired | -0.12005 | -0.14718 |
| 12 | – | 10 | paired | -0.12812 | -0.14124 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.13846 | -0.15588 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.13473 | -0.14504 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02756 | -0.01571 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.8558 | 0.6107 | – | 4534272 | – |
| 2 | – | – | 8.7211 | 0.6137 | – | 3551232 | – |
| 3 | – | – | 6.2202 | 0.4875 | – | 3895296 | – |
| 4 | – | – | 41.8099 | 2.1806 | – | – | – |
| 5 | – | – | 26.6417 | 1.8216 | – | 24817664 | – |
| 6 | – | – | 4.6606 | 0.7315 | – | 3612672 | – |
| 7 | – | – | 45.3007 | 1.8722 | – | – | – |
| 8 | – | – | 25.4477 | 1.8630 | – | 26132480 | – |
| 9 | – | – | 23.1455 | 1.8957 | – | 24399872 | – |
| 10 | – | – | 43.8507 | 1.7388 | – | – | – |
| 11 | – | – | 5.3937 | 0.5966 | – | 3252224 | – |
| 12 | – | – | 9.8228 | 0.7178 | – | 3010560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
