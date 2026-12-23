# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81494 | 0.82654 |
| 2 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81480 | 0.82687 |
| 3 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 4 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.77859 | 0.78895 |
| 5 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86373 | 0.87753 |
| 6 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86922 | 0.87985 |
| 7 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87219 | 0.88407 |
| 8 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 9 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.77700 | 0.78625 |
| 10 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 11 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87097 | 0.88444 |
| 12 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.77959 | 0.79750 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.05246 | -0.05010 |
| 2 | – | 3 | paired | -0.05259 | -0.04977 |
| 4 | – | 8 | paired | -0.08919 | -0.08801 |
| 5 | – | 3 | paired | -0.00367 | +0.00089 |
| 6 | – | 8 | paired | +0.00144 | +0.00289 |
| 7 | – | 8 | paired | +0.00441 | +0.00711 |
| 9 | – | 10 | paired | -0.09060 | -0.09053 |
| 11 | – | 10 | paired | +0.00338 | +0.00766 |
| 12 | – | 10 | paired | -0.08800 | -0.07928 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01592 | -0.01308 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06115 | -0.05922 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04535 | -0.04076 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5293 | 1.6328 | – | 25255936 | – |
| 2 | – | – | 2.0422 | 1.8722 | – | 3170304 | – |
| 3 | – | – | 10.0267 | 2.0173 | – | – | – |
| 4 | – | – | 2.9520 | 1.4381 | – | 3358720 | – |
| 5 | – | – | 1.5109 | 1.7305 | – | 3010560 | – |
| 6 | – | – | 1.4380 | 1.4328 | – | 4554752 | – |
| 7 | – | – | 2.0450 | 1.3809 | – | 24813568 | – |
| 8 | – | – | 9.5213 | 1.9545 | – | – | – |
| 9 | – | – | 1.3064 | 1.4849 | – | 4427776 | – |
| 10 | – | – | 12.0803 | 1.8125 | – | – | – |
| 11 | – | – | 2.4113 | 1.6556 | – | 3493888 | – |
| 12 | – | – | 2.1502 | 1.1979 | – | 25014272 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
