# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55296 | 0.68625 |
| 3 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59629 | 0.71227 |
| 4 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55043 | 0.67025 |
| 5 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54714 | 0.68075 |
| 6 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 7 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58160 | 0.69667 |
| 8 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.48647 | 0.62443 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.14675 | -0.07854 |
| 3 | – | 9 | paired | -0.09900 | -0.05228 |
| 4 | – | 1 | paired | -0.14943 | -0.09680 |
| 5 | – | 1 | paired | -0.15272 | -0.08630 |
| 7 | – | 6 | paired | -0.11812 | -0.06812 |
| 8 | – | 9 | paired | -0.20882 | -0.14011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.12218 | -0.07240 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.16943 | -0.10165 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0017 | 0.1481 | – | – | – |
| 2 | – | – | 2.4580 | 0.0919 | – | 13787136 | – |
| 3 | – | – | 3.8455 | 0.1124 | – | 2404352 | – |
| 4 | – | – | 2.2078 | 0.0936 | – | 3805184 | – |
| 5 | – | – | 3.7601 | 0.0860 | – | 12820480 | – |
| 6 | – | – | 5.4824 | 0.1473 | – | – | – |
| 7 | – | – | 3.1555 | 0.1610 | – | 3710976 | – |
| 8 | – | – | 2.4670 | 0.0820 | – | 11493376 | – |
| 9 | – | – | 6.6041 | 0.1316 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
