# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.48647 | 0.62443 |
| 3 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55043 | 0.67025 |
| 4 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 5 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55296 | 0.68625 |
| 6 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54714 | 0.68075 |
| 7 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58160 | 0.69667 |
| 8 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59629 | 0.71227 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.20882 | -0.14011 |
| 3 | – | 1 | paired | -0.14943 | -0.09680 |
| 5 | – | 4 | paired | -0.14675 | -0.07854 |
| 6 | – | 1 | paired | -0.15272 | -0.08630 |
| 7 | – | 4 | paired | -0.11812 | -0.06812 |
| 8 | – | 9 | paired | -0.09900 | -0.05228 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.16943 | -0.10165 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.12218 | -0.07240 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0209 | 0.1923 | – | – | – |
| 2 | – | – | 2.5972 | 0.0913 | – | 11825152 | – |
| 3 | – | – | 2.2269 | 0.0792 | – | 3141632 | – |
| 4 | – | – | 6.6401 | 0.1796 | – | – | – |
| 5 | – | – | 2.5031 | 0.1077 | – | 13742080 | – |
| 6 | – | – | 3.6671 | 0.0946 | – | 14086144 | – |
| 7 | – | – | 3.1180 | 0.1730 | – | 3592192 | – |
| 8 | – | – | 3.4571 | 0.0955 | – | 2088960 | – |
| 9 | – | – | 6.8270 | 0.1443 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
