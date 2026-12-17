# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18681 | 0.55155 |
| 2 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24325 | 0.60229 |
| 3 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24405 | 0.59424 |
| 4 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20673 | 0.59072 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20402 | 0.58488 |
| 6 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22203 | 0.58408 |
| 7 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18396 | 0.56065 |
| 9 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25725 | 0.62381 |
| 10 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 11 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24574 | 0.61050 |
| 12 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21290 | 0.59018 |
| 13 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 14 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23404 | 0.58208 |
| 15 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22044 | 0.63117 |
| 16 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20998 | 0.58629 |
| 17 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25799 | 0.62692 |
| 18 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21424 | 0.57275 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 13 | paired | -0.16190 | -0.16839 |
| 2 | – | 7 | paired | -0.10458 | -0.11505 |
| 3 | – | 7 | paired | -0.10377 | -0.12311 |
| 4 | – | 7 | paired | -0.14110 | -0.12662 |
| 5 | – | 10 | paired | -0.14542 | -0.13276 |
| 6 | – | 10 | paired | -0.12742 | -0.13356 |
| 8 | – | 13 | paired | -0.16474 | -0.15929 |
| 9 | – | 13 | paired | -0.09145 | -0.09613 |
| 11 | – | 10 | paired | -0.10370 | -0.10715 |
| 12 | – | 10 | paired | -0.13655 | -0.12747 |
| 14 | – | 13 | paired | -0.11467 | -0.13786 |
| 15 | – | 13 | paired | -0.12826 | -0.08877 |
| 16 | – | 7 | paired | -0.13785 | -0.13106 |
| 17 | – | 7 | paired | -0.08984 | -0.09043 |
| 18 | – | 10 | paired | -0.13521 | -0.14490 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11517 | -0.10425 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13825 | -0.13570 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13077 | -0.13065 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12150 | -0.12403 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12312 | -0.13288 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.4911 | 1.4489 | – | 4284416 | – |
| 2 | – | – | 9.6697 | 1.8143 | – | 5398528 | – |
| 3 | – | – | 8.5184 | 1.4068 | – | 5464064 | – |
| 4 | – | – | 9.5740 | 2.0437 | – | 4505600 | – |
| 5 | – | – | 9.4279 | 1.6020 | – | 4935680 | – |
| 6 | – | – | 10.8560 | 1.4712 | – | 4829184 | – |
| 7 | – | – | 42.4761 | 1.8447 | – | – | – |
| 8 | – | – | 9.5337 | 1.4871 | – | 4145152 | – |
| 9 | – | – | 9.4398 | 1.9306 | – | 26517504 | – |
| 10 | – | – | 44.5005 | 2.0443 | – | – | – |
| 11 | – | – | 9.4965 | 1.4346 | – | 4272128 | – |
| 12 | – | – | 8.1021 | 1.4733 | – | 3522560 | – |
| 13 | – | – | 42.8582 | 2.3628 | – | – | – |
| 14 | – | – | 6.7762 | 1.3198 | – | 5091328 | – |
| 15 | – | – | 8.1659 | 1.7766 | – | 3833856 | – |
| 16 | – | – | 9.8249 | 1.7893 | – | 25440256 | – |
| 17 | – | – | 6.4435 | 1.5494 | – | 3842048 | – |
| 18 | – | – | 9.4990 | 1.6759 | – | 24092672 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
