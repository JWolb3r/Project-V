# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38409 | 0.58581 |
| 3 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41145 | 0.61466 |
| 4 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36639 | 0.54089 |
| 5 | otto-group | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33112 | 0.55551 |
| 6 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39895 | 0.56359 |
| 7 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46071 | 0.60892 |
| 8 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43201 | 0.58573 |
| 9 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.40455 | 0.58064 |
| 10 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36098 | 0.55462 |
| 11 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34844 | 0.54202 |
| 12 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41273 | 0.57264 |
| 13 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34535 | 0.54363 |
| 14 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 15 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41186 | 0.59551 |
| 16 | otto-group | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41187 | 0.57272 |
| 17 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38369 | 0.56303 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.31577 | -0.18124 |
| 3 | – | 14 | paired | -0.28826 | -0.15013 |
| 4 | – | 14 | paired | -0.33332 | -0.22390 |
| 5 | – | 18 | paired | -0.36417 | -0.20903 |
| 6 | – | 1 | paired | -0.30091 | -0.20346 |
| 7 | – | 1 | paired | -0.23915 | -0.15813 |
| 8 | – | 18 | paired | -0.26328 | -0.17881 |
| 9 | – | 14 | paired | -0.29516 | -0.18415 |
| 10 | – | 1 | paired | -0.33888 | -0.21243 |
| 11 | – | 1 | paired | -0.35142 | -0.22503 |
| 12 | – | 18 | paired | -0.28256 | -0.19190 |
| 13 | – | 18 | paired | -0.34994 | -0.22091 |
| 15 | – | 18 | paired | -0.28343 | -0.16904 |
| 16 | – | 14 | paired | -0.28784 | -0.19207 |
| 17 | – | 14 | paired | -0.31602 | -0.20176 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.31854 | -0.20179 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26999 | -0.16672 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.32259 | -0.19411 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.29340 | -0.19468 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.33218 | -0.21003 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4437 | 0.1588 | – | – | – |
| 2 | – | – | 1.3850 | 0.0914 | – | 11370496 | – |
| 3 | – | – | 1.3572 | 0.1353 | – | 3821568 | – |
| 4 | – | – | 1.4768 | 0.1072 | – | 2244608 | – |
| 5 | – | – | 1.3456 | 0.0703 | – | 12152832 | – |
| 6 | – | – | 1.7141 | 0.0766 | – | 2736128 | – |
| 7 | – | – | 1.5817 | 0.1078 | – | 3567616 | – |
| 8 | – | – | 1.6844 | 0.0825 | – | 1888256 | – |
| 9 | – | – | 1.4599 | 0.0999 | – | 3346432 | – |
| 10 | – | – | 0.9930 | 0.1087 | – | 2846720 | – |
| 11 | – | – | 1.5082 | 0.1123 | – | 2531328 | – |
| 12 | – | – | 1.4014 | 0.1176 | – | 2211840 | – |
| 13 | – | – | 1.4953 | 0.0681 | – | 2199552 | – |
| 14 | – | – | 5.6764 | 0.1872 | – | – | – |
| 15 | – | – | 1.5614 | 0.0982 | – | 2740224 | – |
| 16 | – | – | 1.7621 | 0.1048 | – | 13422592 | – |
| 17 | – | – | 1.4703 | 0.1057 | – | 3768320 | – |
| 18 | – | – | 6.5825 | 0.1925 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
