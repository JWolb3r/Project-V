# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47370 | 0.88334 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46968 | 0.88234 |
| 4 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47260 | 0.88278 |
| 5 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47274 | 0.88322 |
| 8 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 9 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 10 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61318 | 0.89218 |
| 11 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.61171 | 0.89141 |
| 12 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52384 | 0.88256 |
| 13 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51145 | 0.88223 |
| 14 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49242 | 0.88334 |
| 15 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 16 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.60260 | 0.89185 |
| 17 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 18 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.11650 | -0.00553 |
| 3 | – | 2 | paired | -0.13662 | -0.00851 |
| 4 | – | 9 | paired | -0.13209 | -0.00807 |
| 5 | – | 9 | paired | -0.13575 | -0.00785 |
| 6 | – | 8 | paired | -0.12127 | -0.00586 |
| 7 | – | 2 | paired | -0.13356 | -0.00763 |
| 10 | – | 2 | paired | +0.00688 | +0.00133 |
| 11 | – | 8 | paired | +0.02151 | +0.00254 |
| 12 | – | 9 | paired | -0.08085 | -0.00829 |
| 13 | – | 2 | paired | -0.09485 | -0.00863 |
| 14 | – | 8 | paired | -0.09779 | -0.00553 |
| 15 | – | 2 | paired | -0.13736 | -0.00785 |
| 16 | – | 9 | paired | -0.00209 | +0.00100 |
| 17 | – | 9 | paired | -0.13575 | -0.00785 |
| 18 | – | 8 | paired | -0.12127 | -0.00586 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13019 | -0.00711 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10533 | -0.00722 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12962 | -0.00730 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03456 | -0.00140 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07274 | -0.00450 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1263 | 0.0405 | – | 5910528 | – |
| 2 | – | – | 0.2684 | 0.1087 | – | – | – |
| 3 | – | – | 0.0970 | 0.0469 | – | 6733824 | – |
| 4 | – | – | 0.1307 | 0.0423 | – | 1658880 | – |
| 5 | – | – | 0.0944 | 0.0312 | – | 2129920 | – |
| 6 | – | – | 0.0922 | 0.0438 | – | 2080768 | – |
| 7 | – | – | 0.0878 | 0.0395 | – | 1363968 | – |
| 8 | – | – | 0.2865 | 0.0873 | – | – | – |
| 9 | – | – | 0.3748 | 0.0666 | – | – | – |
| 10 | – | – | 0.0906 | 0.0390 | – | 614400 | – |
| 11 | – | – | 0.1285 | 0.1021 | – | 294912 | – |
| 12 | – | – | 0.1182 | 0.0400 | – | 1576960 | – |
| 13 | – | – | 0.1402 | 0.0497 | – | 622592 | – |
| 14 | – | – | 0.1213 | 0.0437 | – | 172032 | – |
| 15 | – | – | 0.1355 | 0.0452 | – | 1339392 | – |
| 16 | – | – | 0.1014 | 0.0420 | – | 978944 | – |
| 17 | – | – | 0.0951 | 0.0299 | – | 5947392 | – |
| 18 | – | – | 0.0899 | 0.0514 | – | 1351680 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
