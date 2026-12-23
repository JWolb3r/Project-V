# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29678 | 0.55150 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23722 | 0.54351 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24877 | 0.53817 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29216 | 0.55148 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24895 | 0.54346 |
| 7 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.25438 | 0.54380 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33726 | 0.56880 |
| 9 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36373 | 0.55993 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24493 | 0.54141 |
| 12 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38299 | 0.57766 |
| 13 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24411 | 0.54150 |
| 14 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29301 | 0.54978 |
| 15 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 16 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38570 | 0.57865 |
| 17 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23691 | 0.53949 |
| 18 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24091 | 0.53836 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.10295 | -0.03243 |
| 2 | – | 4 | paired | -0.16251 | -0.04042 |
| 3 | – | 9 | paired | -0.15082 | -0.04722 |
| 5 | – | 9 | paired | -0.10742 | -0.03391 |
| 6 | – | 4 | paired | -0.15078 | -0.04047 |
| 7 | – | 4 | paired | -0.14535 | -0.04013 |
| 8 | – | 15 | paired | -0.06161 | -0.01680 |
| 10 | – | 15 | paired | -0.03514 | -0.02567 |
| 11 | – | 15 | paired | -0.15394 | -0.04419 |
| 12 | – | 9 | paired | -0.01659 | -0.00773 |
| 13 | – | 15 | paired | -0.15476 | -0.04409 |
| 14 | – | 15 | paired | -0.10586 | -0.03581 |
| 16 | – | 4 | paired | -0.01403 | -0.00528 |
| 17 | – | 9 | paired | -0.16267 | -0.04590 |
| 18 | – | 9 | paired | -0.15867 | -0.04702 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02192 | -0.01289 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.11051 | -0.03038 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.15004 | -0.04385 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13977 | -0.04073 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13879 | -0.04118 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1593 | 0.2247 | – | 12517376 | – |
| 2 | – | – | 1.5667 | 0.2237 | – | 12226560 | – |
| 3 | – | – | 0.7962 | 0.1498 | – | 12980224 | – |
| 4 | – | – | 86.0127 | 0.6153 | – | – | – |
| 5 | – | – | 1.5384 | 0.1326 | – | 15011840 | – |
| 6 | – | – | 2.3407 | 0.1362 | – | 14340096 | – |
| 7 | – | – | 3.8256 | 0.2100 | – | 12005376 | – |
| 8 | – | – | 0.3952 | 0.2577 | – | 13041664 | – |
| 9 | – | – | 88.3075 | 0.5923 | – | – | – |
| 10 | – | – | 28.5167 | 0.5387 | – | 94478336 | – |
| 11 | – | – | 1.5779 | 0.1780 | – | 15745024 | – |
| 12 | – | – | 19.0536 | 0.3257 | – | 100110336 | – |
| 13 | – | – | 4.6461 | 0.2058 | – | 16855040 | – |
| 14 | – | – | 1.3160 | 0.2259 | – | 12374016 | – |
| 15 | – | – | 90.8946 | 0.6930 | – | – | – |
| 16 | – | – | 26.2645 | 0.5252 | – | 95301632 | – |
| 17 | – | – | 1.5399 | 0.1772 | – | 14868480 | – |
| 18 | – | – | 2.9733 | 0.1962 | – | 14544896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
