# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59813 | 0.89185 |
| 3 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 4 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 5 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54573 | 0.88422 |
| 6 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50393 | 0.88157 |
| 7 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50036 | 0.88245 |
| 8 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60237 | 0.89307 |
| 9 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59233 | 0.88975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00655 | +0.00100 |
| 5 | – | 4 | paired | -0.05896 | -0.00663 |
| 6 | – | 1 | paired | -0.10236 | -0.00929 |
| 7 | – | 3 | paired | -0.08984 | -0.00641 |
| 8 | – | 1 | paired | -0.00392 | +0.00221 |
| 9 | – | 3 | paired | +0.00213 | +0.00088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00278 | +0.00136 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08372 | -0.00745 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3729 | 0.0635 | – | – | – |
| 2 | – | – | 0.1485 | 0.0458 | – | 5763072 | – |
| 3 | – | – | 0.4123 | 0.0886 | – | – | – |
| 4 | – | – | 0.3388 | 0.0675 | – | – | – |
| 5 | – | – | 0.1667 | 0.0417 | – | 172032 | – |
| 6 | – | – | 0.0970 | 0.0782 | – | 90112 | – |
| 7 | – | – | 0.1078 | 0.0431 | – | 57344 | – |
| 8 | – | – | 0.0923 | 0.0390 | – | 5222400 | – |
| 9 | – | – | 0.1113 | 0.0433 | – | 5275648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
