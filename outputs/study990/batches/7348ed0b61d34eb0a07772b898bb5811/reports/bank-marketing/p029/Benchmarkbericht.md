# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48592 | 0.88234 |
| 2 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46890 | 0.88289 |
| 3 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62649 | 0.89163 |
| 4 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 5 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60975 | 0.89152 |
| 6 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51165 | 0.88256 |
| 7 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 9 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 10 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47940 | 0.88146 |
| 11 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46991 | 0.88311 |
| 12 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 13 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47624 | 0.88267 |
| 14 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47078 | 0.88289 |
| 15 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47081 | 0.88300 |
| 16 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60477 | 0.89229 |
| 17 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47084 | 0.88311 |
| 18 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47809 | 0.88278 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.10429 | -0.00652 |
| 2 | – | 9 | paired | -0.13579 | -0.00796 |
| 3 | – | 4 | paired | +0.02019 | +0.00077 |
| 5 | – | 8 | paired | +0.01954 | +0.00265 |
| 6 | – | 9 | paired | -0.09303 | -0.00829 |
| 7 | – | 8 | paired | -0.12127 | -0.00586 |
| 10 | – | 4 | paired | -0.12690 | -0.00940 |
| 11 | – | 9 | paired | -0.13478 | -0.00774 |
| 12 | – | 4 | paired | -0.13736 | -0.00785 |
| 13 | – | 8 | paired | -0.11397 | -0.00619 |
| 14 | – | 4 | paired | -0.13552 | -0.00796 |
| 15 | – | 9 | paired | -0.13388 | -0.00785 |
| 16 | – | 9 | paired | +0.00008 | +0.00144 |
| 17 | – | 8 | paired | -0.11936 | -0.00575 |
| 18 | – | 4 | paired | -0.12820 | -0.00807 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12778 | -0.00726 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01327 | +0.00162 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12809 | -0.00730 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12735 | -0.00770 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11156 | -0.00756 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0884 | 0.0429 | – | 212992 | – |
| 2 | – | – | 0.1088 | 0.0511 | – | 2306048 | – |
| 3 | – | – | 0.1416 | 0.0584 | – | 6574080 | – |
| 4 | – | – | 0.4283 | 0.0804 | – | – | – |
| 5 | – | – | 0.1032 | 0.0597 | – | 5652480 | – |
| 6 | – | – | 0.1224 | 0.0528 | – | 86016 | – |
| 7 | – | – | 0.0716 | 0.0379 | – | 28672 | – |
| 8 | – | – | 0.3697 | 0.0745 | – | – | – |
| 9 | – | – | 0.3832 | 0.0904 | – | – | – |
| 10 | – | – | 0.1143 | 0.0557 | – | 53248 | – |
| 11 | – | – | 0.1121 | 0.0421 | – | 98304 | – |
| 12 | – | – | 0.0920 | 0.0452 | – | 946176 | – |
| 13 | – | – | 0.1074 | 0.0339 | – | 1462272 | – |
| 14 | – | – | 0.1184 | 0.0590 | – | 987136 | – |
| 15 | – | – | 0.1034 | 0.0441 | – | 217088 | – |
| 16 | – | – | 0.1261 | 0.0437 | – | 5746688 | – |
| 17 | – | – | 0.1271 | 0.0557 | – | 778240 | – |
| 18 | – | – | 0.1059 | 0.0616 | – | 311296 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
