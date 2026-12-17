# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42901 | 0.62096 |
| 3 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.28668 | 0.48481 |
| 4 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43965 | 0.61967 |
| 5 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.37033 | 0.53612 |
| 6 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30078 | 0.50436 |
| 7 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46164 | 0.63421 |
| 8 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30850 | 0.48990 |
| 9 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38558 | 0.52295 |
| 10 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 11 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29255 | 0.47390 |
| 12 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31167 | 0.47083 |
| 13 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32131 | 0.51939 |
| 14 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31475 | 0.51382 |
| 15 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30788 | 0.49402 |
| 16 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32813 | 0.51648 |
| 17 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31021 | 0.49144 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 18 | paired | -0.26628 | -0.14358 |
| 3 | – | 18 | paired | -0.40861 | -0.27973 |
| 4 | – | 10 | paired | -0.26007 | -0.14512 |
| 5 | – | 10 | paired | -0.32939 | -0.22867 |
| 6 | – | 10 | paired | -0.39893 | -0.26042 |
| 7 | – | 1 | paired | -0.23822 | -0.13284 |
| 8 | – | 10 | paired | -0.39121 | -0.27489 |
| 9 | – | 18 | paired | -0.30971 | -0.24160 |
| 11 | – | 18 | paired | -0.40274 | -0.29064 |
| 12 | – | 1 | paired | -0.38819 | -0.29622 |
| 13 | – | 1 | paired | -0.37855 | -0.24766 |
| 14 | – | 1 | paired | -0.38511 | -0.25323 |
| 15 | – | 10 | paired | -0.39183 | -0.27077 |
| 16 | – | 18 | paired | -0.36716 | -0.24806 |
| 17 | – | 1 | paired | -0.38965 | -0.27561 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.39621 | -0.28224 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.37241 | -0.25751 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.25486 | -0.14051 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.36353 | -0.26403 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.38154 | -0.25205 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4561 | 0.2447 | – | – | – |
| 2 | – | – | 2.0412 | 0.0916 | – | 11751424 | – |
| 3 | – | – | 1.3479 | 0.0642 | – | 1949696 | – |
| 4 | – | – | 2.3859 | 0.0727 | – | 13115392 | – |
| 5 | – | – | 1.1943 | 0.0601 | – | 2297856 | – |
| 6 | – | – | 1.3271 | 0.0667 | – | 3244032 | – |
| 7 | – | – | 2.1096 | 0.0657 | – | 11632640 | – |
| 8 | – | – | 1.4365 | 0.0599 | – | 4575232 | – |
| 9 | – | – | 1.5748 | 0.1138 | – | 2326528 | – |
| 10 | – | – | 5.5484 | 0.1149 | – | – | – |
| 11 | – | – | 1.4298 | 0.0800 | – | 1556480 | – |
| 12 | – | – | 1.3876 | 0.0608 | – | 2801664 | – |
| 13 | – | – | 1.3373 | 0.0627 | – | 2547712 | – |
| 14 | – | – | 1.5104 | 0.0706 | – | 2453504 | – |
| 15 | – | – | 1.1450 | 0.0590 | – | 4014080 | – |
| 16 | – | – | 1.1536 | 0.0606 | – | 2764800 | – |
| 17 | – | – | 1.4899 | 0.0802 | – | 3854336 | – |
| 18 | – | – | 5.9885 | 0.1440 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
