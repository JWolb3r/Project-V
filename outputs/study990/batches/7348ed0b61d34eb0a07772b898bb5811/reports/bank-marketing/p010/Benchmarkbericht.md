# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 3 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47651 | 0.88345 |
| 4 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 5 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47459 | 0.88322 |
| 6 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61660 | 0.89285 |
| 7 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59772 | 0.89052 |
| 8 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47084 | 0.88311 |
| 9 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59922 | 0.89085 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.11370 | -0.00542 |
| 5 | – | 1 | paired | -0.13171 | -0.00763 |
| 6 | – | 1 | paired | +0.01030 | +0.00199 |
| 7 | – | 2 | paired | +0.00752 | +0.00166 |
| 8 | – | 4 | paired | -0.13385 | -0.00774 |
| 9 | – | 4 | paired | -0.00547 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00411 | +0.00122 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.12642 | -0.00693 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2999 | 0.0538 | – | – | – |
| 2 | – | – | 0.4095 | 0.0682 | – | – | – |
| 3 | – | – | 0.1179 | 0.0432 | – | 1609728 | – |
| 4 | – | – | 0.3802 | 0.0617 | – | – | – |
| 5 | – | – | 0.1202 | 0.0334 | – | 909312 | – |
| 6 | – | – | 0.2446 | 0.0602 | – | 5734400 | – |
| 7 | – | – | 0.1967 | 0.0477 | – | 5738496 | – |
| 8 | – | – | 0.1950 | 0.0479 | – | 106496 | – |
| 9 | – | – | 0.1604 | 0.0285 | – | 6352896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
