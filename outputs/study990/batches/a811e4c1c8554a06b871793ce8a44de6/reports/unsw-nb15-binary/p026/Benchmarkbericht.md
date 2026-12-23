# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66821 | 0.69355 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.75096 | 0.77450 |
| 4 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.73901 | 0.74794 |
| 5 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.71461 | 0.71745 |
| 6 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 7 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.73978 | 0.74510 |
| 8 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 9 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77328 | 0.79568 |
| 10 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80545 | 0.82280 |
| 11 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77415 | 0.79687 |
| 12 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.74651 | 0.75251 |
| 13 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.69453 | 0.70669 |
| 14 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80954 | 0.82833 |
| 15 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82252 | 0.84062 |
| 16 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90131 | 0.91767 |
| 17 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.67783 | 0.69363 |
| 18 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.66711 | 0.68944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.19919 | -0.18309 |
| 3 | – | 8 | paired | -0.11663 | -0.10227 |
| 4 | – | 8 | paired | -0.12859 | -0.12883 |
| 5 | – | 1 | paired | -0.15278 | -0.15919 |
| 7 | – | 8 | paired | -0.12781 | -0.13167 |
| 9 | – | 1 | paired | -0.09412 | -0.08096 |
| 10 | – | 8 | paired | -0.06214 | -0.05398 |
| 11 | – | 6 | paired | -0.09363 | -0.08009 |
| 12 | – | 6 | paired | -0.12127 | -0.12445 |
| 13 | – | 6 | paired | -0.17325 | -0.17027 |
| 14 | – | 6 | paired | -0.05824 | -0.04863 |
| 15 | – | 1 | paired | -0.04488 | -0.03602 |
| 16 | – | 1 | paired | +0.03392 | +0.04103 |
| 17 | – | 6 | paired | -0.18995 | -0.18333 |
| 18 | – | 8 | paired | -0.20049 | -0.18734 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07273 | -0.06543 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08505 | -0.07279 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11294 | -0.11316 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13198 | -0.12669 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17365 | -0.16496 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.1864 | 1.8011 | – | – | – |
| 2 | – | – | 0.2041 | 0.5762 | – | 25518080 | – |
| 3 | – | – | 0.3279 | 0.6079 | – | 3948544 | – |
| 4 | – | – | 3.0992 | 1.3488 | – | 5083136 | – |
| 5 | – | – | 3.3263 | 1.3174 | – | 5058560 | – |
| 6 | – | – | 7.0068 | 1.6448 | – | – | – |
| 7 | – | – | 0.2537 | 0.5039 | – | 3555328 | – |
| 8 | – | – | 11.9706 | 1.6727 | – | – | – |
| 9 | – | – | 0.3197 | 0.6560 | – | 4472832 | – |
| 10 | – | – | 0.2539 | 0.6347 | – | 3796992 | – |
| 11 | – | – | 0.4843 | 0.5325 | – | 3485696 | – |
| 12 | – | – | 0.2939 | 0.5905 | – | 24170496 | – |
| 13 | – | – | 0.2215 | 0.7230 | – | 3055616 | – |
| 14 | – | – | 0.2118 | 0.6674 | – | 3760128 | – |
| 15 | – | – | 0.1764 | 0.4722 | – | 4358144 | – |
| 16 | – | – | 0.2257 | 0.5346 | – | 2756608 | – |
| 17 | – | – | 2.9600 | 1.5586 | – | 3018752 | – |
| 18 | – | – | 0.1696 | 0.5449 | – | 24731648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
