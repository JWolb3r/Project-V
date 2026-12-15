# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 3 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.15336 | 0.53277 |
| 4 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24052 | 0.56077 |
| 5 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41682 | 0.67700 |
| 6 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.14057 | 0.49858 |
| 7 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41644 | 0.68361 |
| 8 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 9 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11592 | 0.49038 |
| 10 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.19541 | 0.53809 |
| 11 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.21777 | 0.56239 |
| 12 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.10700 | 0.49168 |
| 13 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.21803 | 0.55975 |
| 14 | forest-cover-type | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.17505 | 0.55295 |
| 15 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.18161 | 0.49761 |
| 16 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20165 | 0.52446 |
| 17 | forest-cover-type | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.15866 | 0.53752 |
| 18 | forest-cover-type | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39383 | 0.67687 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.38327 | -0.19131 |
| 4 | – | 1 | paired | -0.29611 | -0.16332 |
| 5 | – | 8 | paired | -0.11320 | -0.04936 |
| 6 | – | 1 | paired | -0.39606 | -0.22550 |
| 7 | – | 2 | paired | -0.11877 | -0.04093 |
| 9 | – | 2 | paired | -0.41929 | -0.23416 |
| 10 | – | 8 | paired | -0.33461 | -0.18827 |
| 11 | – | 2 | paired | -0.31744 | -0.16216 |
| 12 | – | 8 | paired | -0.42302 | -0.23468 |
| 13 | – | 8 | paired | -0.31199 | -0.16661 |
| 14 | – | 8 | paired | -0.35497 | -0.17342 |
| 15 | – | 1 | paired | -0.35502 | -0.22647 |
| 16 | – | 2 | paired | -0.33356 | -0.20008 |
| 17 | – | 2 | paired | -0.37655 | -0.18702 |
| 18 | – | 1 | paired | -0.14280 | -0.04722 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.35616 | -0.18703 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.31412 | -0.15631 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.34294 | -0.18600 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.36964 | -0.21630 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17602 | -0.08454 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 46.5567 | 0.8847 | – | – | – |
| 2 | – | – | 47.8575 | 0.7228 | – | – | – |
| 3 | – | – | 12.8397 | 0.7854 | – | 13185024 | – |
| 4 | – | – | 12.7055 | 0.8743 | – | 18280448 | – |
| 5 | – | – | 17.2396 | 0.6851 | – | 11669504 | – |
| 6 | – | – | 4.9851 | 0.7144 | – | 18706432 | – |
| 7 | – | – | 17.7011 | 0.6670 | – | 11206656 | – |
| 8 | – | – | 43.9420 | 1.0407 | – | – | – |
| 9 | – | – | 5.1495 | 0.6873 | – | 15994880 | – |
| 10 | – | – | 11.1163 | 0.7364 | – | 18255872 | – |
| 11 | – | – | 7.4424 | 0.7851 | – | 11206656 | – |
| 12 | – | – | 5.4364 | 0.6841 | – | 11841536 | – |
| 13 | – | – | 13.3764 | 0.6704 | – | 11616256 | – |
| 14 | – | – | 10.0918 | 0.7384 | – | 12779520 | – |
| 15 | – | – | 13.2959 | 0.7811 | – | 24772608 | – |
| 16 | – | – | 14.4823 | 0.7226 | – | 11206656 | – |
| 17 | – | – | 10.6656 | 0.7435 | – | 11206656 | – |
| 18 | – | – | 15.6374 | 0.5686 | – | 14401536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
