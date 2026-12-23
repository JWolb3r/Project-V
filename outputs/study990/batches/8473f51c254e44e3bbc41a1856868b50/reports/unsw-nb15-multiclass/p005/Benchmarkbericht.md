# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34308 | 0.70913 |
| 2 | unsw-nb15-multiclass | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30959 | 0.69669 |
| 3 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34474 | 0.71423 |
| 4 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 5 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30938 | 0.69911 |
| 6 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 7 | unsw-nb15-multiclass | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29803 | 0.65755 |
| 8 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 9 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.33458 | 0.70714 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00474 | -0.00821 |
| 2 | – | 8 | paired | -0.03912 | -0.02325 |
| 3 | – | 8 | paired | -0.00396 | -0.00571 |
| 5 | – | 4 | paired | -0.03844 | -0.01823 |
| 7 | – | 6 | paired | -0.05141 | -0.06009 |
| 9 | – | 6 | paired | -0.01486 | -0.01051 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01909 | -0.01148 |
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03176 | -0.03052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.5902 | 1.4067 | – | 5877760 | – |
| 2 | – | – | 21.0134 | 1.4284 | – | 4698112 | – |
| 3 | – | – | 18.4915 | 1.4982 | – | 26361856 | – |
| 4 | – | – | 44.0652 | 2.1438 | – | – | – |
| 5 | – | – | 19.7256 | 1.6322 | – | 25309184 | – |
| 6 | – | – | 46.2092 | 1.9432 | – | – | – |
| 7 | – | – | 23.2098 | 2.3183 | – | 4366336 | – |
| 8 | – | – | 41.7079 | 1.9057 | – | – | – |
| 9 | – | – | 19.0719 | 1.6185 | – | 25710592 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
