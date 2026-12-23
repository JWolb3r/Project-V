# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57577 | 0.70023 |
| 3 | otto-group | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.56196 | 0.68067 |
| 4 | otto-group | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57197 | 0.70354 |
| 5 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 6 | otto-group | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54480 | 0.67186 |
| 7 | otto-group | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58182 | 0.68875 |
| 8 | otto-group | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.56783 | 0.69029 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.11952 | -0.06432 |
| 3 | – | 9 | paired | -0.13333 | -0.08387 |
| 4 | – | 1 | paired | -0.12789 | -0.06351 |
| 6 | – | 5 | paired | -0.15491 | -0.09292 |
| 7 | – | 1 | paired | -0.11804 | -0.07830 |
| 8 | – | 5 | paired | -0.13189 | -0.07450 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12775 | -0.07889 |
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13411 | -0.07358 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.7760 | 0.1911 | – | – | – |
| 2 | – | – | 2.7271 | 0.1291 | – | 2916352 | – |
| 3 | – | – | 2.8735 | 0.1516 | – | 11522048 | – |
| 4 | – | – | 3.2388 | 0.2166 | – | 2564096 | – |
| 5 | – | – | 7.2481 | 0.1493 | – | – | – |
| 6 | – | – | 2.9355 | 0.3942 | – | 3780608 | – |
| 7 | – | – | 3.2852 | 0.1268 | – | 12480512 | – |
| 8 | – | – | 3.1276 | 0.1290 | – | 13291520 | – |
| 9 | – | – | 8.0578 | 0.1553 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
