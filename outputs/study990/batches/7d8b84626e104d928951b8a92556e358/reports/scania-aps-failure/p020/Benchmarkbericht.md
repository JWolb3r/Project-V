# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82674 | 0.98638 |
| 2 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82994 | 0.98669 |
| 3 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81456 | 0.98606 |
| 4 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.74147 | 0.98256 |
| 5 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80208 | 0.98562 |
| 6 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 7 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82568 | 0.98625 |
| 8 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 9 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 10 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81716 | 0.98650 |
| 11 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81123 | 0.98581 |
| 12 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80779 | 0.98606 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.05041 | -0.00338 |
| 2 | – | 8 | paired | -0.05485 | -0.00356 |
| 3 | – | 9 | paired | -0.06399 | -0.00369 |
| 4 | – | 8 | paired | -0.14333 | -0.00769 |
| 5 | – | 6 | paired | -0.07507 | -0.00413 |
| 7 | – | 9 | paired | -0.05286 | -0.00350 |
| 10 | – | 9 | paired | -0.06138 | -0.00325 |
| 11 | – | 8 | paired | -0.07356 | -0.00444 |
| 12 | – | 6 | paired | -0.06936 | -0.00369 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09326 | -0.00502 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06897 | -0.00394 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05271 | -0.00348 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9645 | 0.1158 | – | 25055232 | – |
| 2 | – | – | 1.1230 | 0.1300 | – | 24211456 | – |
| 3 | – | – | 1.0751 | 0.2016 | – | 4567040 | – |
| 4 | – | – | 0.5340 | 0.1567 | – | 4526080 | – |
| 5 | – | – | 0.4153 | 0.1056 | – | 5099520 | – |
| 6 | – | – | 5.7274 | 0.2479 | – | – | – |
| 7 | – | – | 1.4705 | 0.1451 | – | 24195072 | – |
| 8 | – | – | 4.1690 | 0.2388 | – | – | – |
| 9 | – | – | 3.5673 | 0.3347 | – | – | – |
| 10 | – | – | 0.5603 | 0.1677 | – | 5595136 | – |
| 11 | – | – | 0.7321 | 0.1043 | – | 5398528 | – |
| 12 | – | – | 0.6267 | 0.1401 | – | 4677632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
