# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.87301 | 0.88465 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.85793 | 0.87195 |
| 4 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70264 | 0.73143 |
| 5 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 6 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71995 | 0.74337 |
| 7 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 8 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.76340 | 0.77670 |
| 9 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86565 | 0.87771 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00542 | +0.00787 |
| 3 | – | 5 | paired | -0.00985 | -0.00501 |
| 4 | – | 2 | paired | -0.16476 | -0.14521 |
| 6 | – | 7 | paired | -0.14765 | -0.13341 |
| 8 | – | 5 | paired | -0.10438 | -0.10026 |
| 9 | – | 2 | paired | -0.00174 | +0.00107 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00206 | +0.00131 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.13893 | -0.12629 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.7946 | 1.8744 | – | 24801280 | – |
| 2 | – | – | 15.7720 | 1.9095 | – | – | – |
| 3 | – | – | 2.3129 | 0.9342 | – | 25255936 | – |
| 4 | – | – | 2.0967 | 0.8986 | – | 3895296 | – |
| 5 | – | – | 7.5742 | 1.8381 | – | – | – |
| 6 | – | – | 1.3899 | 0.6779 | – | 2576384 | – |
| 7 | – | – | 10.3224 | 2.1139 | – | – | – |
| 8 | – | – | 3.5227 | 1.2538 | – | 3612672 | – |
| 9 | – | – | 5.1422 | 1.5532 | – | 26779648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
