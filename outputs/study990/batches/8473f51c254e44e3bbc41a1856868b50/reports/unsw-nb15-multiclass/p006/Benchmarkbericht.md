# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32045 | 0.68457 |
| 2 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.29603 | 0.67794 |
| 3 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 4 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.30013 | 0.67903 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.30030 | 0.66824 |
| 6 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 7 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 8 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31938 | 0.68656 |
| 9 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32218 | 0.68627 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.02737 | -0.03278 |
| 2 | – | 3 | paired | -0.05180 | -0.03940 |
| 4 | – | 7 | paired | -0.04858 | -0.04091 |
| 5 | – | 6 | paired | -0.04914 | -0.04941 |
| 8 | – | 6 | paired | -0.03006 | -0.03109 |
| 9 | – | 7 | paired | -0.02652 | -0.03367 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04984 | -0.04324 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02798 | -0.03251 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 33.4926 | 1.5682 | – | 25686016 | – |
| 2 | – | – | 12.0974 | 1.2412 | – | 2736128 | – |
| 3 | – | – | 48.2362 | 1.7344 | – | – | – |
| 4 | – | – | 10.7392 | 0.9360 | – | 4485120 | – |
| 5 | – | – | 11.7249 | 0.9128 | – | 3174400 | – |
| 6 | – | – | 49.4139 | 2.5392 | – | – | – |
| 7 | – | – | 51.2780 | 1.6533 | – | – | – |
| 8 | – | – | 29.1047 | 1.5612 | – | 25690112 | – |
| 9 | – | – | 36.6927 | 1.7094 | – | 25985024 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
