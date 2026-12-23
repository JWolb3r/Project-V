# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23955 | 0.62789 |
| 2 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29982 | 0.65215 |
| 3 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 4 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26463 | 0.64154 |
| 6 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29420 | 0.66630 |
| 7 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26235 | 0.61909 |
| 8 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29664 | 0.66152 |
| 9 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 10 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26630 | 0.65178 |
| 11 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23570 | 0.60029 |
| 12 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.25156 | 0.61513 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.10916 | -0.09205 |
| 2 | – | 4 | paired | -0.04962 | -0.06550 |
| 5 | – | 4 | paired | -0.08481 | -0.07610 |
| 6 | – | 9 | paired | -0.05450 | -0.05364 |
| 7 | – | 9 | paired | -0.08635 | -0.10085 |
| 8 | – | 3 | paired | -0.05118 | -0.05582 |
| 10 | – | 3 | paired | -0.08152 | -0.06556 |
| 11 | – | 4 | paired | -0.11374 | -0.11736 |
| 12 | – | 3 | paired | -0.09627 | -0.10221 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09136 | -0.08841 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08914 | -0.09305 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06188 | -0.06157 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.8606 | 0.7404 | – | 2822144 | – |
| 2 | – | – | 25.2842 | 1.3294 | – | 25141248 | – |
| 3 | – | – | 41.0093 | 1.6983 | – | – | – |
| 4 | – | – | 46.0473 | 2.5460 | – | – | – |
| 5 | – | – | 6.5798 | 0.8206 | – | 3678208 | – |
| 6 | – | – | 26.1015 | 1.6669 | – | 25116672 | – |
| 7 | – | – | 8.1985 | 0.7332 | – | 3489792 | – |
| 8 | – | – | 27.4932 | 1.3285 | – | 3018752 | – |
| 9 | – | – | 42.0422 | 1.6670 | – | – | – |
| 10 | – | – | 9.4751 | 0.7220 | – | 25296896 | – |
| 11 | – | – | 7.9658 | 0.9955 | – | 5521408 | – |
| 12 | – | – | 8.3261 | 0.9439 | – | 4386816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
