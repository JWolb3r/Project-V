# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.22278 | 0.60069 |
| 2 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27737 | 0.66425 |
| 3 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28220 | 0.65543 |
| 4 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.25323 | 0.63343 |
| 5 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29110 | 0.63629 |
| 6 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 7 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 8 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29624 | 0.68365 |
| 9 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23923 | 0.61539 |
| 10 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27344 | 0.65005 |
| 11 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23238 | 0.60322 |
| 12 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.12666 | -0.11695 |
| 2 | – | 12 | paired | -0.07134 | -0.05569 |
| 3 | – | 7 | paired | -0.06724 | -0.06222 |
| 4 | – | 6 | paired | -0.09459 | -0.08392 |
| 5 | – | 6 | paired | -0.05672 | -0.08105 |
| 8 | – | 12 | paired | -0.05246 | -0.03629 |
| 9 | – | 7 | paired | -0.11021 | -0.10226 |
| 10 | – | 6 | paired | -0.07439 | -0.06730 |
| 11 | – | 12 | paired | -0.11632 | -0.11672 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09080 | -0.07998 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.10704 | -0.10097 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05881 | -0.05985 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.8765 | 1.5180 | – | 6709248 | – |
| 2 | – | – | 12.9677 | 1.6233 | – | 2482176 | – |
| 3 | – | – | 11.3749 | 1.4828 | – | 23601152 | – |
| 4 | – | – | 12.8395 | 1.3119 | – | 4628480 | – |
| 5 | – | – | 12.1697 | 1.9424 | – | 24305664 | – |
| 6 | – | – | 40.8305 | 2.0838 | – | – | – |
| 7 | – | – | 47.2735 | 2.1792 | – | – | – |
| 8 | – | – | 13.2504 | 1.2259 | – | 25575424 | – |
| 9 | – | – | 14.7088 | 1.3398 | – | 4820992 | – |
| 10 | – | – | 15.0718 | 1.7890 | – | 4718592 | – |
| 11 | – | – | 13.5751 | 1.4289 | – | 3764224 | – |
| 12 | – | – | 43.3965 | 2.5163 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
