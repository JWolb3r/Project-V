# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.16007 | 0.50950 |
| 3 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46795 | 0.70317 |
| 4 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 5 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46205 | 0.70723 |
| 6 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28010 | 0.56431 |
| 7 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.14113 | 0.48764 |
| 8 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33824 | 0.58143 |
| 9 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 10 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29970 | 0.56566 |
| 11 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23771 | 0.54444 |
| 12 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46136 | 0.69649 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.36995 | -0.21686 |
| 3 | – | 9 | paired | -0.06207 | -0.02319 |
| 5 | – | 4 | paired | -0.07317 | -0.01731 |
| 6 | – | 4 | paired | -0.25511 | -0.16024 |
| 7 | – | 1 | paired | -0.39549 | -0.23645 |
| 8 | – | 1 | paired | -0.19839 | -0.14266 |
| 10 | – | 9 | paired | -0.23032 | -0.16071 |
| 11 | – | 4 | paired | -0.29750 | -0.18010 |
| 12 | – | 1 | paired | -0.07527 | -0.02760 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07017 | -0.02270 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.35431 | -0.21114 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.22794 | -0.15453 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 45.7937 | 0.7894 | – | – | – |
| 2 | – | – | 8.2574 | 0.7595 | – | 12181504 | – |
| 3 | – | – | 20.0436 | 0.7730 | – | 20918272 | – |
| 4 | – | – | 49.5543 | 0.9591 | – | – | – |
| 5 | – | – | 28.5358 | 0.6782 | – | 18362368 | – |
| 6 | – | – | 10.5883 | 0.6932 | – | 13332480 | – |
| 7 | – | – | 7.9011 | 0.5826 | – | 13807616 | – |
| 8 | – | – | 20.5867 | 0.7654 | – | 19091456 | – |
| 9 | – | – | 43.2628 | 1.0229 | – | – | – |
| 10 | – | – | 13.3476 | 0.8191 | – | 14700544 | – |
| 11 | – | – | 13.2064 | 0.7804 | – | 13320192 | – |
| 12 | – | – | 16.3556 | 0.6812 | – | 25567232 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
