# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41496 | 0.57482 |
| 3 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39928 | 0.55947 |
| 4 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35801 | 0.54226 |
| 5 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36602 | 0.52174 |
| 6 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36715 | 0.53539 |
| 7 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 8 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.53343 | 0.67865 |
| 9 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.53617 | 0.67744 |
| 10 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39343 | 0.55705 |
| 11 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |
| 12 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52598 | 0.67397 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.28490 | -0.19223 |
| 3 | – | 11 | paired | -0.29601 | -0.20507 |
| 4 | – | 11 | paired | -0.33728 | -0.22229 |
| 5 | – | 7 | paired | -0.33369 | -0.24305 |
| 6 | – | 1 | paired | -0.33271 | -0.23166 |
| 8 | – | 7 | paired | -0.16628 | -0.08613 |
| 9 | – | 11 | paired | -0.15912 | -0.08710 |
| 10 | – | 7 | paired | -0.30628 | -0.20774 |
| 12 | – | 1 | paired | -0.17388 | -0.09308 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.32081 | -0.22659 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.16642 | -0.08877 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.30949 | -0.20742 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.3217 | 0.1781 | – | – | – |
| 2 | – | – | 2.0358 | 0.1188 | – | 3526656 | – |
| 3 | – | – | 1.7686 | 0.1214 | – | 2740224 | – |
| 4 | – | – | 1.7030 | 0.1688 | – | 1826816 | – |
| 5 | – | – | 2.0388 | 0.1460 | – | 4186112 | – |
| 6 | – | – | 1.7105 | 0.0924 | – | 2572288 | – |
| 7 | – | – | 5.5408 | 0.2970 | – | – | – |
| 8 | – | – | 3.4636 | 0.1081 | – | 13250560 | – |
| 9 | – | – | 2.6678 | 0.1403 | – | 11243520 | – |
| 10 | – | – | 1.9856 | 0.0902 | – | 3829760 | – |
| 11 | – | – | 6.6858 | 0.3796 | – | – | – |
| 12 | – | – | 2.7068 | 0.1257 | – | 12103680 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
