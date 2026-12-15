# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 2 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31025 | 0.54972 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35751 | 0.56767 |
| 4 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32345 | 0.55200 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33950 | 0.55545 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33899 | 0.55975 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33750 | 0.55737 |
| 9 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30237 | 0.54775 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36134 | 0.57210 |
| 11 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36807 | 0.57376 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.08933 | -0.03567 |
| 3 | – | 5 | paired | -0.04207 | -0.01771 |
| 4 | – | 12 | paired | -0.07542 | -0.03360 |
| 6 | – | 1 | paired | -0.06022 | -0.02848 |
| 7 | – | 5 | paired | -0.06060 | -0.02564 |
| 8 | – | 12 | paired | -0.06137 | -0.02823 |
| 9 | – | 1 | paired | -0.09735 | -0.03618 |
| 10 | – | 12 | paired | -0.03752 | -0.01350 |
| 11 | – | 1 | paired | -0.03166 | -0.01017 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07031 | -0.03079 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07779 | -0.03181 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03709 | -0.01379 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 95.9466 | 0.7317 | – | – | – |
| 2 | – | – | 21.7030 | 0.6013 | – | 29593600 | – |
| 3 | – | – | 18.7180 | 0.5856 | – | 99565568 | – |
| 4 | – | – | 16.5032 | 0.5996 | – | 30089216 | – |
| 5 | – | – | 91.7848 | 0.6977 | – | – | – |
| 6 | – | – | 21.0317 | 0.5009 | – | 28782592 | – |
| 7 | – | – | 16.6512 | 0.6252 | – | 28364800 | – |
| 8 | – | – | 22.0738 | 0.5241 | – | 28069888 | – |
| 9 | – | – | 13.6997 | 0.4246 | – | 28790784 | – |
| 10 | – | – | 18.3200 | 0.5605 | – | 94699520 | – |
| 11 | – | – | 25.0397 | 0.5006 | – | 89665536 | – |
| 12 | – | – | 104.8717 | 0.6455 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
