# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31250 | 0.69210 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26559 | 0.61332 |
| 3 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 4 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24109 | 0.63353 |
| 5 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 6 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33916 | 0.70749 |
| 7 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 8 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.30242 | 0.66728 |
| 9 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33122 | 0.69571 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.03533 | -0.02525 |
| 2 | – | 5 | paired | -0.08385 | -0.10432 |
| 4 | – | 7 | paired | -0.10761 | -0.08641 |
| 6 | – | 7 | paired | -0.00954 | -0.01245 |
| 8 | – | 3 | paired | -0.04541 | -0.05007 |
| 9 | – | 5 | paired | -0.01822 | -0.02194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.07896 | -0.08027 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02103 | -0.01988 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 25.2808 | 1.6723 | – | 24903680 | – |
| 2 | – | – | 17.7174 | 2.0557 | – | 3563520 | – |
| 3 | – | – | 42.3771 | 2.0677 | – | – | – |
| 4 | – | – | 17.8378 | 2.3780 | – | 3993600 | – |
| 5 | – | – | 51.0839 | 2.0350 | – | – | – |
| 6 | – | – | 20.2543 | 2.1744 | – | 26619904 | – |
| 7 | – | – | 46.9963 | 1.9049 | – | – | – |
| 8 | – | – | 18.3349 | 1.5386 | – | 4829184 | – |
| 9 | – | – | 23.9588 | 2.0408 | – | 25989120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
