# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28924 | 0.66874 |
| 2 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 3 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28018 | 0.65402 |
| 4 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 5 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28119 | 0.62916 |
| 6 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28813 | 0.66543 |
| 7 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28471 | 0.63184 |
| 8 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29736 | 0.67502 |
| 9 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 10 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24715 | 0.60488 |
| 11 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27776 | 0.60703 |
| 12 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25113 | 0.62618 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.05859 | -0.04861 |
| 3 | – | 9 | paired | -0.06852 | -0.06592 |
| 5 | – | 9 | paired | -0.06751 | -0.09078 |
| 6 | – | 2 | paired | -0.05969 | -0.05192 |
| 7 | – | 4 | paired | -0.06473 | -0.08581 |
| 8 | – | 4 | paired | -0.05208 | -0.04263 |
| 10 | – | 4 | paired | -0.10229 | -0.11277 |
| 11 | – | 2 | paired | -0.07006 | -0.11031 |
| 12 | – | 9 | paired | -0.09758 | -0.09376 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08615 | -0.08505 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06398 | -0.07617 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06355 | -0.07295 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.3771 | 1.4676 | – | 3289088 | – |
| 2 | – | – | 39.7510 | 1.8280 | – | – | – |
| 3 | – | – | 15.0113 | 1.4707 | – | 25776128 | – |
| 4 | – | – | 47.4511 | 1.7224 | – | – | – |
| 5 | – | – | 13.4479 | 1.6689 | – | 2715648 | – |
| 6 | – | – | 11.1635 | 1.3817 | – | 2674688 | – |
| 7 | – | – | 14.8748 | 1.4305 | – | 6098944 | – |
| 8 | – | – | 16.1654 | 1.6241 | – | 23883776 | – |
| 9 | – | – | 43.4732 | 1.9126 | – | – | – |
| 10 | – | – | 12.2726 | 1.5111 | – | 4460544 | – |
| 11 | – | – | 13.4806 | 1.3423 | – | 22896640 | – |
| 12 | – | – | 12.9202 | 1.5345 | – | 3022848 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
