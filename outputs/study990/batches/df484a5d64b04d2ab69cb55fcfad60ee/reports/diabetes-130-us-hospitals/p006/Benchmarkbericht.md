# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35454 | 0.55866 |
| 2 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37982 | 0.57993 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34700 | 0.56122 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36736 | 0.57252 |
| 7 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36926 | 0.57307 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35213 | 0.56476 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.04518 | -0.02527 |
| 2 | – | 7 | paired | -0.01905 | -0.00567 |
| 4 | – | 5 | paired | -0.05258 | -0.02417 |
| 6 | – | 5 | paired | -0.03223 | -0.01287 |
| 8 | – | 3 | paired | -0.03046 | -0.01086 |
| 9 | – | 7 | paired | -0.04674 | -0.02084 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03403 | -0.01357 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04138 | -0.01966 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 24.8200 | 0.3800 | – | 97665024 | – |
| 2 | – | – | 25.1475 | 0.3781 | – | 14544896 | – |
| 3 | – | – | 100.4707 | 0.7110 | – | – | – |
| 4 | – | – | 33.6618 | 0.3653 | – | 13426688 | – |
| 5 | – | – | 134.5944 | 0.5369 | – | – | – |
| 6 | – | – | 37.8082 | 0.4097 | – | 101998592 | – |
| 7 | – | – | 117.4567 | 0.7867 | – | – | – |
| 8 | – | – | 38.1672 | 0.5530 | – | 13455360 | – |
| 9 | – | – | 36.4680 | 0.4224 | – | 96964608 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
