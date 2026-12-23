# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64707 | 0.99882 |
| 3 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.78903 | 0.99910 |
| 4 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.51266 | 0.99868 |
| 5 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79979 | 0.99916 |
| 6 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.49964 | 0.99858 |
| 7 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 8 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 9 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.79145 | 0.99912 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.17333 | -0.00035 |
| 3 | – | 7 | paired | -0.03137 | -0.00007 |
| 4 | – | 8 | paired | -0.30775 | -0.00049 |
| 5 | – | 1 | paired | -0.02062 | -0.00002 |
| 6 | – | 7 | paired | -0.32076 | -0.00060 |
| 9 | – | 8 | paired | -0.02896 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02698 | -0.00005 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.26728 | -0.00048 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4666 | 0.2354 | – | – | – |
| 2 | – | – | 0.5007 | 0.2237 | – | 10928128 | – |
| 3 | – | – | 0.5274 | 0.2080 | – | 10313728 | – |
| 4 | – | – | 0.4330 | 0.1797 | – | 8413184 | – |
| 5 | – | – | 0.4274 | 0.2279 | – | 12423168 | – |
| 6 | – | – | 0.5783 | 0.2611 | – | 7892992 | – |
| 7 | – | – | 1.1094 | 0.2286 | – | – | – |
| 8 | – | – | 1.0523 | 0.2100 | – | – | – |
| 9 | – | – | 0.4974 | 0.1893 | – | 11436032 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
