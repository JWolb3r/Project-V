# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47081 | 0.88300 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46893 | 0.88300 |
| 4 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 5 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 6 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59352 | 0.89030 |
| 7 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46987 | 0.88300 |
| 8 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60763 | 0.89108 |
| 9 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47035 | 0.88146 |
| 10 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47071 | 0.88267 |
| 11 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60856 | 0.89141 |
| 12 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47084 | 0.88311 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.13549 | -0.00785 |
| 3 | – | 2 | paired | -0.13736 | -0.00785 |
| 6 | – | 4 | paired | +0.00332 | +0.00144 |
| 7 | – | 4 | paired | -0.12033 | -0.00586 |
| 8 | – | 5 | paired | +0.00294 | +0.00022 |
| 9 | – | 5 | paired | -0.13434 | -0.00940 |
| 10 | – | 5 | paired | -0.13398 | -0.00818 |
| 11 | – | 2 | paired | +0.00226 | +0.00055 |
| 12 | – | 4 | paired | -0.11936 | -0.00575 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12993 | -0.00730 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00284 | +0.00074 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.13036 | -0.00767 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0610 | 0.0375 | – | 1945600 | – |
| 2 | – | – | 0.3571 | 0.0532 | – | – | – |
| 3 | – | – | 0.0894 | 0.0300 | – | 1351680 | – |
| 4 | – | – | 0.3493 | 0.0709 | – | – | – |
| 5 | – | – | 0.3220 | 0.0791 | – | – | – |
| 6 | – | – | 0.1280 | 0.0379 | – | 7032832 | – |
| 7 | – | – | 0.0697 | 0.0272 | – | 581632 | – |
| 8 | – | – | 0.1095 | 0.0376 | – | 6529024 | – |
| 9 | – | – | 0.1112 | 0.0297 | – | 1404928 | – |
| 10 | – | – | 0.0713 | 0.0245 | – | 1024000 | – |
| 11 | – | – | 0.1225 | 0.0289 | – | 6008832 | – |
| 12 | – | – | 0.0645 | 0.0329 | – | 921600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
