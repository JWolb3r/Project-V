# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25491 | 0.54159 |
| 3 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21437 | 0.52290 |
| 4 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 5 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29712 | 0.57677 |
| 6 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34280 | 0.67790 |
| 7 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 8 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20128 | 0.52321 |
| 9 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33235 | 0.66903 |
| 10 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19988 | 0.53554 |
| 11 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20608 | 0.52871 |
| 12 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37381 | 0.68701 |
| 13 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24882 | 0.51584 |
| 14 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19793 | 0.51533 |
| 15 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.19588 | 0.53463 |
| 16 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22364 | 0.54427 |
| 17 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21750 | 0.54775 |
| 18 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26211 | 0.54783 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.28030 | -0.18296 |
| 3 | – | 4 | paired | -0.32084 | -0.20165 |
| 5 | – | 7 | paired | -0.23291 | -0.14960 |
| 6 | – | 7 | paired | -0.18722 | -0.04847 |
| 8 | – | 7 | paired | -0.32874 | -0.20315 |
| 9 | – | 4 | paired | -0.20287 | -0.05551 |
| 10 | – | 1 | paired | -0.33675 | -0.18855 |
| 11 | – | 4 | paired | -0.32913 | -0.19583 |
| 12 | – | 1 | paired | -0.16282 | -0.03707 |
| 13 | – | 7 | paired | -0.28120 | -0.21053 |
| 14 | – | 1 | paired | -0.33870 | -0.20876 |
| 15 | – | 1 | paired | -0.34074 | -0.18945 |
| 16 | – | 1 | paired | -0.31299 | -0.17981 |
| 17 | – | 4 | paired | -0.31771 | -0.17679 |
| 18 | – | 7 | paired | -0.26792 | -0.17853 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22363 | -0.09573 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.30024 | -0.18473 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.27494 | -0.15183 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29954 | -0.17838 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.31526 | -0.19155 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.0628 | 0.8633 | – | – | – |
| 2 | – | – | 9.2722 | 0.6835 | – | 17121280 | – |
| 3 | – | – | 8.0802 | 0.7517 | – | 11206656 | – |
| 4 | – | – | 49.5582 | 0.9862 | – | – | – |
| 5 | – | – | 6.7798 | 0.5087 | – | 11640832 | – |
| 6 | – | – | 12.8643 | 0.7837 | – | 12779520 | – |
| 7 | – | – | 43.8362 | 0.9957 | – | – | – |
| 8 | – | – | 8.8338 | 0.6568 | – | 18014208 | – |
| 9 | – | – | 9.7603 | 0.6198 | – | 11206656 | – |
| 10 | – | – | 8.9807 | 0.6772 | – | 24924160 | – |
| 11 | – | – | 5.3961 | 0.6862 | – | 11206656 | – |
| 12 | – | – | 16.3696 | 0.7498 | – | 13713408 | – |
| 13 | – | – | 9.1892 | 0.7739 | – | 13144064 | – |
| 14 | – | – | 7.4547 | 0.7343 | – | 13221888 | – |
| 15 | – | – | 11.2103 | 0.8210 | – | 12816384 | – |
| 16 | – | – | 6.7172 | 0.6899 | – | 18604032 | – |
| 17 | – | – | 9.0343 | 0.7962 | – | 11206656 | – |
| 18 | – | – | 6.8858 | 0.7540 | – | 14053376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
