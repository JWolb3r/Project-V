# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36562 | 0.57110 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38231 | 0.58205 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 5 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37098 | 0.57120 |
| 6 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34922 | 0.56091 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36382 | 0.57462 |
| 8 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36186 | 0.56435 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.03411 | -0.01283 |
| 3 | – | 9 | paired | -0.01656 | -0.00355 |
| 5 | – | 2 | paired | -0.02874 | -0.01273 |
| 6 | – | 9 | paired | -0.04965 | -0.02468 |
| 7 | – | 4 | paired | -0.03576 | -0.01077 |
| 8 | – | 4 | paired | -0.03773 | -0.02104 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02702 | -0.00902 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04049 | -0.01952 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 31.9511 | 0.7400 | – | 95625216 | – |
| 2 | – | – | 104.0917 | 0.8157 | – | – | – |
| 3 | – | – | 37.2288 | 0.4917 | – | 25894912 | – |
| 4 | – | – | 132.3659 | 0.4993 | – | – | – |
| 5 | – | – | 27.3271 | 0.5419 | – | 29110272 | – |
| 6 | – | – | 28.6856 | 0.5664 | – | 93048832 | – |
| 7 | – | – | 36.9652 | 0.6101 | – | 28696576 | – |
| 8 | – | – | 36.1079 | 0.5803 | – | 100978688 | – |
| 9 | – | – | 103.5346 | 0.7134 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
