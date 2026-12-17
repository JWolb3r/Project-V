# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81983 | 0.98587 |
| 2 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84935 | 0.98806 |
| 3 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82513 | 0.98644 |
| 4 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81361 | 0.98581 |
| 5 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82837 | 0.98675 |
| 6 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 7 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83361 | 0.98687 |
| 8 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.79581 | 0.98487 |
| 9 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84864 | 0.98819 |
| 10 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 11 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 12 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.85038 | 0.98787 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.05871 | -0.00388 |
| 2 | – | 10 | paired | -0.03544 | -0.00219 |
| 3 | – | 6 | paired | -0.05201 | -0.00331 |
| 4 | – | 10 | paired | -0.07118 | -0.00444 |
| 5 | – | 10 | paired | -0.05642 | -0.00350 |
| 7 | – | 11 | paired | -0.04493 | -0.00288 |
| 8 | – | 6 | paired | -0.08133 | -0.00488 |
| 9 | – | 6 | paired | -0.02851 | -0.00156 |
| 12 | – | 11 | paired | -0.02816 | -0.00188 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06090 | -0.00375 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04872 | -0.00313 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04262 | -0.00263 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8086 | 0.0936 | – | 6123520 | – |
| 2 | – | – | 0.6242 | 0.0828 | – | 2793472 | – |
| 3 | – | – | 0.6633 | 0.1052 | – | 5312512 | – |
| 4 | – | – | 0.6860 | 0.1622 | – | 24174592 | – |
| 5 | – | – | 0.8818 | 0.0930 | – | 4648960 | – |
| 6 | – | – | 4.2259 | 0.2503 | – | – | – |
| 7 | – | – | 0.4768 | 0.2239 | – | 5066752 | – |
| 8 | – | – | 0.7945 | 0.1580 | – | 5058560 | – |
| 9 | – | – | 0.5774 | 0.1287 | – | 24231936 | – |
| 10 | – | – | 4.2326 | 0.2747 | – | – | – |
| 11 | – | – | 3.9169 | 0.4029 | – | – | – |
| 12 | – | – | 0.4489 | 0.0898 | – | 23175168 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
