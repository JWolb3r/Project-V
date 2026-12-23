# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32866 | 0.68594 |
| 2 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.18634 | 0.56731 |
| 3 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 4 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19500 | 0.56498 |
| 5 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20695 | 0.55199 |
| 6 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 7 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 8 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21615 | 0.60397 |
| 9 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32890 | 0.71210 |
| 10 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.34629 | 0.71488 |
| 11 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20512 | 0.58558 |
| 12 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.22587 | 0.58900 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02078 | -0.03171 |
| 2 | – | 3 | paired | -0.16148 | -0.15003 |
| 4 | – | 7 | paired | -0.15370 | -0.15496 |
| 5 | – | 7 | paired | -0.14176 | -0.16795 |
| 8 | – | 6 | paired | -0.13329 | -0.11368 |
| 9 | – | 7 | paired | -0.01981 | -0.00784 |
| 10 | – | 3 | paired | -0.00153 | -0.00246 |
| 11 | – | 6 | paired | -0.14432 | -0.13207 |
| 12 | – | 3 | paired | -0.12195 | -0.12834 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.13233 | -0.13666 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01404 | -0.01401 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.15317 | -0.14569 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.4596 | 2.3900 | – | 25354240 | – |
| 2 | – | – | 11.1212 | 2.0559 | – | 3538944 | – |
| 3 | – | – | 42.1956 | 2.2284 | – | – | – |
| 4 | – | – | 11.5111 | 1.4930 | – | 5672960 | – |
| 5 | – | – | 12.9182 | 1.1957 | – | 4718592 | – |
| 6 | – | – | 45.8308 | 1.9178 | – | – | – |
| 7 | – | – | 45.4282 | 1.7117 | – | – | – |
| 8 | – | – | 10.2818 | 1.5242 | – | 4059136 | – |
| 9 | – | – | 19.5343 | 1.7235 | – | 24674304 | – |
| 10 | – | – | 17.2780 | 1.5330 | – | 23441408 | – |
| 11 | – | – | 11.3010 | 2.2986 | – | 3379200 | – |
| 12 | – | – | 11.1185 | 1.7277 | – | 3489792 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
