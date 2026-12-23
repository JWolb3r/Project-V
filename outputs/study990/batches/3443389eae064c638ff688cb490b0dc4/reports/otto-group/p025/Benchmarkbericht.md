# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43201 | 0.58573 |
| 3 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34844 | 0.54202 |
| 4 | otto-group | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38409 | 0.58581 |
| 5 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40455 | 0.58064 |
| 6 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38369 | 0.56303 |
| 7 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34535 | 0.54363 |
| 8 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 9 | otto-group | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33112 | 0.55551 |
| 10 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36639 | 0.54089 |
| 11 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41273 | 0.57264 |
| 12 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41186 | 0.59551 |
| 13 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46071 | 0.60892 |
| 14 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36098 | 0.55462 |
| 15 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39895 | 0.56359 |
| 16 | otto-group | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41187 | 0.57272 |
| 17 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41145 | 0.61466 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 18 | paired | -0.26328 | -0.17881 |
| 3 | – | 1 | paired | -0.35142 | -0.22503 |
| 4 | – | 1 | paired | -0.31577 | -0.18124 |
| 5 | – | 8 | paired | -0.29516 | -0.18415 |
| 6 | – | 8 | paired | -0.31602 | -0.20176 |
| 7 | – | 18 | paired | -0.34994 | -0.22091 |
| 9 | – | 18 | paired | -0.36417 | -0.20903 |
| 10 | – | 8 | paired | -0.33332 | -0.22390 |
| 11 | – | 18 | paired | -0.28256 | -0.19190 |
| 12 | – | 18 | paired | -0.28343 | -0.16904 |
| 13 | – | 1 | paired | -0.23915 | -0.15813 |
| 14 | – | 1 | paired | -0.33888 | -0.21243 |
| 15 | – | 1 | paired | -0.30091 | -0.20346 |
| 16 | – | 8 | paired | -0.28784 | -0.19207 |
| 17 | – | 8 | paired | -0.28826 | -0.15013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.31854 | -0.20179 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33218 | -0.21003 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29340 | -0.19468 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.32259 | -0.19411 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26999 | -0.16672 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0315 | 0.2301 | – | – | – |
| 2 | – | – | 1.9094 | 0.0743 | – | 1409024 | – |
| 3 | – | – | 1.5000 | 0.1240 | – | 2596864 | – |
| 4 | – | – | 1.6249 | 0.1488 | – | 12685312 | – |
| 5 | – | – | 1.4776 | 0.1248 | – | 3293184 | – |
| 6 | – | – | 1.6890 | 0.1462 | – | 3420160 | – |
| 7 | – | – | 1.5040 | 0.0862 | – | 1232896 | – |
| 8 | – | – | 6.3212 | 0.1551 | – | – | – |
| 9 | – | – | 1.5948 | 0.1018 | – | 11419648 | – |
| 10 | – | – | 1.6121 | 0.0729 | – | 3219456 | – |
| 11 | – | – | 1.4855 | 0.0774 | – | 1191936 | – |
| 12 | – | – | 1.3762 | 0.0877 | – | 2064384 | – |
| 13 | – | – | 1.5772 | 0.0969 | – | 856064 | – |
| 14 | – | – | 1.2535 | 0.0587 | – | 1933312 | – |
| 15 | – | – | 1.8568 | 0.1032 | – | 3059712 | – |
| 16 | – | – | 1.8104 | 0.0590 | – | 13393920 | – |
| 17 | – | – | 1.2828 | 0.0954 | – | 3559424 | – |
| 18 | – | – | 7.1752 | 0.2586 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
