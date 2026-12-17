# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79958 | 0.98525 |
| 2 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78660 | 0.98494 |
| 3 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79535 | 0.98506 |
| 4 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80640 | 0.98613 |
| 5 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78357 | 0.98475 |
| 6 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78765 | 0.98506 |
| 7 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 8 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.75909 | 0.98294 |
| 9 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79366 | 0.98519 |
| 10 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79495 | 0.98469 |
| 11 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76724 | 0.98337 |
| 12 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.75073 | 0.98319 |
| 13 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77058 | 0.98400 |
| 14 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78556 | 0.98481 |
| 15 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.75755 | 0.98306 |
| 16 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 17 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 18 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78660 | 0.98494 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.07757 | -0.00450 |
| 2 | – | 17 | paired | -0.09194 | -0.00481 |
| 3 | – | 17 | paired | -0.08319 | -0.00469 |
| 4 | – | 16 | paired | -0.07839 | -0.00412 |
| 5 | – | 17 | paired | -0.09497 | -0.00500 |
| 6 | – | 16 | paired | -0.09715 | -0.00519 |
| 8 | – | 17 | paired | -0.11945 | -0.00681 |
| 9 | – | 17 | paired | -0.08488 | -0.00456 |
| 10 | – | 16 | paired | -0.08984 | -0.00556 |
| 11 | – | 7 | paired | -0.10990 | -0.00638 |
| 12 | – | 16 | paired | -0.13406 | -0.00706 |
| 13 | – | 7 | paired | -0.10657 | -0.00575 |
| 14 | – | 7 | paired | -0.09159 | -0.00494 |
| 15 | – | 7 | paired | -0.11960 | -0.00669 |
| 18 | – | 16 | paired | -0.09819 | -0.00531 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08597 | -0.00479 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.10640 | -0.00625 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.10586 | -0.00560 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09429 | -0.00513 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09991 | -0.00535 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3179 | 0.0896 | – | 4222976 | – |
| 2 | – | – | 0.3166 | 0.0893 | – | 5910528 | – |
| 3 | – | – | 0.2832 | 0.1338 | – | 6184960 | – |
| 4 | – | – | 0.2698 | 0.0696 | – | 4734976 | – |
| 5 | – | – | 0.3149 | 0.0915 | – | 3751936 | – |
| 6 | – | – | 0.3542 | 0.0855 | – | 3579904 | – |
| 7 | – | – | 4.1087 | 0.2961 | – | – | – |
| 8 | – | – | 0.8238 | 0.0798 | – | 23031808 | – |
| 9 | – | – | 0.3096 | 0.0750 | – | 5140480 | – |
| 10 | – | – | 0.7966 | 0.0891 | – | 20848640 | – |
| 11 | – | – | 0.7904 | 0.0752 | – | 24387584 | – |
| 12 | – | – | 0.2968 | 0.0976 | – | 4538368 | – |
| 13 | – | – | 0.2863 | 0.1209 | – | 4354048 | – |
| 14 | – | – | 0.3351 | 0.0823 | – | 3543040 | – |
| 15 | – | – | 0.3069 | 0.0715 | – | 4272128 | – |
| 16 | – | – | 3.5057 | 0.2592 | – | – | – |
| 17 | – | – | 4.1236 | 0.2673 | – | – | – |
| 18 | – | – | 0.2863 | 0.0667 | – | 4517888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
