# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83361 | 0.98687 |
| 2 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82837 | 0.98675 |
| 3 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79581 | 0.98487 |
| 4 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 5 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84935 | 0.98806 |
| 6 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82513 | 0.98644 |
| 7 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81983 | 0.98587 |
| 8 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85038 | 0.98787 |
| 9 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81361 | 0.98581 |
| 10 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 11 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 12 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84864 | 0.98819 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.04493 | -0.00288 |
| 2 | – | 10 | paired | -0.05642 | -0.00350 |
| 3 | – | 4 | paired | -0.08133 | -0.00488 |
| 5 | – | 10 | paired | -0.03544 | -0.00219 |
| 6 | – | 4 | paired | -0.05201 | -0.00331 |
| 7 | – | 11 | paired | -0.05871 | -0.00388 |
| 8 | – | 11 | paired | -0.02816 | -0.00188 |
| 9 | – | 10 | paired | -0.07118 | -0.00444 |
| 12 | – | 4 | paired | -0.02851 | -0.00156 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06090 | -0.00375 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04262 | -0.00263 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04872 | -0.00313 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4569 | 0.1002 | – | 5074944 | – |
| 2 | – | – | 0.4937 | 0.1095 | – | 5636096 | – |
| 3 | – | – | 0.8991 | 0.0874 | – | 5337088 | – |
| 4 | – | – | 4.7016 | 0.2734 | – | – | – |
| 5 | – | – | 0.5915 | 0.1191 | – | 4227072 | – |
| 6 | – | – | 0.8064 | 0.0971 | – | 4661248 | – |
| 7 | – | – | 0.7380 | 0.1069 | – | 5578752 | – |
| 8 | – | – | 0.5693 | 0.1205 | – | 23109632 | – |
| 9 | – | – | 1.0913 | 0.1358 | – | 23760896 | – |
| 10 | – | – | 3.8654 | 0.2064 | – | – | – |
| 11 | – | – | 4.5487 | 0.2258 | – | – | – |
| 12 | – | – | 0.6089 | 0.0851 | – | 24293376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
