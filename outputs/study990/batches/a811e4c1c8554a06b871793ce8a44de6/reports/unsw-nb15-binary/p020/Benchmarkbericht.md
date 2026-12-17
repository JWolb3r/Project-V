# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66105 | 0.69012 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69998 | 0.73092 |
| 4 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86326 | 0.87610 |
| 5 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66062 | 0.67629 |
| 6 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 7 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86236 | 0.87512 |
| 8 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.72109 | 0.75110 |
| 9 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 10 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86311 | 0.87588 |
| 11 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66905 | 0.68856 |
| 12 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68096 | 0.69460 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.20635 | -0.18652 |
| 3 | – | 6 | paired | -0.16780 | -0.14604 |
| 4 | – | 6 | paired | -0.00452 | -0.00086 |
| 5 | – | 2 | paired | -0.20678 | -0.20035 |
| 7 | – | 2 | paired | -0.00504 | -0.00152 |
| 8 | – | 9 | paired | -0.14651 | -0.12568 |
| 10 | – | 9 | paired | -0.00448 | -0.00090 |
| 11 | – | 9 | paired | -0.19854 | -0.18822 |
| 12 | – | 6 | paired | -0.18682 | -0.18236 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.19724 | -0.18570 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.17370 | -0.15736 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00468 | -0.00109 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7936 | 0.6538 | – | 5615616 | – |
| 2 | – | – | 8.9454 | 1.6253 | – | – | – |
| 3 | – | – | 0.5731 | 0.6304 | – | 3928064 | – |
| 4 | – | – | 3.8684 | 1.2788 | – | 23662592 | – |
| 5 | – | – | 0.3107 | 0.4160 | – | 4349952 | – |
| 6 | – | – | 9.2921 | 1.8796 | – | – | – |
| 7 | – | – | 3.0574 | 1.3598 | – | 26394624 | – |
| 8 | – | – | 0.7765 | 0.6476 | – | 2863104 | – |
| 9 | – | – | 13.0721 | 1.5580 | – | – | – |
| 10 | – | – | 5.5639 | 1.5875 | – | 23732224 | – |
| 11 | – | – | 0.2301 | 0.3977 | – | 3878912 | – |
| 12 | – | – | 0.4154 | 0.5484 | – | 3604480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
