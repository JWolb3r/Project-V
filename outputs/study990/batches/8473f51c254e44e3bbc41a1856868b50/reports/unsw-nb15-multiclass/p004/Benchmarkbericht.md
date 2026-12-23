# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32438 | 0.70505 |
| 2 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.32654 | 0.70399 |
| 3 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 4 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.19086 | 0.58389 |
| 5 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 6 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.18752 | 0.58041 |
| 7 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33133 | 0.70713 |
| 8 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 9 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.18990 | 0.58510 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.02433 | -0.01489 |
| 2 | – | 3 | paired | -0.02129 | -0.01335 |
| 4 | – | 3 | paired | -0.15696 | -0.13346 |
| 6 | – | 5 | paired | -0.16192 | -0.13724 |
| 7 | – | 5 | paired | -0.01811 | -0.01052 |
| 9 | – | 8 | paired | -0.15880 | -0.13484 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11400 | -0.09514 |
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06647 | -0.05295 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 34.2578 | 1.9925 | – | 2203648 | – |
| 2 | – | – | 30.6590 | 1.5303 | – | 22908928 | – |
| 3 | – | – | 48.5977 | 1.6839 | – | – | – |
| 4 | – | – | 13.4560 | 0.8233 | – | 5013504 | – |
| 5 | – | – | 50.1857 | 2.3222 | – | – | – |
| 6 | – | – | 14.4190 | 0.7424 | – | 25710592 | – |
| 7 | – | – | 32.6414 | 1.7559 | – | 3457024 | – |
| 8 | – | – | 49.6608 | 1.5018 | – | – | – |
| 9 | – | – | 15.3593 | 0.7680 | – | 25493504 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
