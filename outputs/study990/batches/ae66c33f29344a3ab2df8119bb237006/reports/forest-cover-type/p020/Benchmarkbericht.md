# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.29970 | 0.56566 |
| 2 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 3 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.16007 | 0.50950 |
| 4 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46205 | 0.70723 |
| 5 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 6 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.33824 | 0.58143 |
| 7 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46136 | 0.69649 |
| 8 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46795 | 0.70317 |
| 9 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 10 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23771 | 0.54444 |
| 11 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.28010 | 0.56431 |
| 12 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.14113 | 0.48764 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.23032 | -0.16071 |
| 3 | – | 9 | paired | -0.36995 | -0.21686 |
| 4 | – | 5 | paired | -0.07317 | -0.01731 |
| 6 | – | 2 | paired | -0.19839 | -0.14266 |
| 7 | – | 2 | paired | -0.07527 | -0.02760 |
| 8 | – | 9 | paired | -0.06207 | -0.02319 |
| 10 | – | 5 | paired | -0.29750 | -0.18010 |
| 11 | – | 5 | paired | -0.25511 | -0.16024 |
| 12 | – | 2 | paired | -0.39549 | -0.23645 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.22794 | -0.15453 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.07017 | -0.02270 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.35431 | -0.21114 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.3905 | 0.7083 | – | 14323712 | – |
| 2 | – | – | 46.1713 | 0.9555 | – | – | – |
| 3 | – | – | 8.6865 | 0.6664 | – | 12218368 | – |
| 4 | – | – | 27.7521 | 0.6354 | – | 19468288 | – |
| 5 | – | – | 49.1048 | 1.0410 | – | – | – |
| 6 | – | – | 21.3707 | 0.9302 | – | 19644416 | – |
| 7 | – | – | 16.6491 | 0.7358 | – | 25034752 | – |
| 8 | – | – | 20.3639 | 0.6820 | – | 18644992 | – |
| 9 | – | – | 42.1581 | 0.9961 | – | – | – |
| 10 | – | – | 12.2887 | 0.6908 | – | 11657216 | – |
| 11 | – | – | 9.8118 | 0.5437 | – | 12120064 | – |
| 12 | – | – | 7.8141 | 0.9733 | – | 19947520 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
